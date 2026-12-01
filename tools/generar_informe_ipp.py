# /// script
# requires-python = ">=3.10"
# dependencies = ["python-docx>=1.1", "pyyaml>=6", "pillow>=10"]
# ///
"""
Generador de informes IPP a partir de un archivo Markdown con frontmatter.

Uso:
    uv run tools/generar_informe_ipp.py <ruta_informe.md>

El .md tiene:
  - frontmatter YAML con los metadatos de identificacion (trabajo, modulo,
    asignatura, ra, docente, fecha, estudiante, carrera, salida).
  - cuerpo con secciones encabezadas por "## Titulo".
  - imagenes referenciadas como  ![pie de imagen](ruta/relativa/al/md.png)  con ancho opcional {width=13cm}
  - items de lista con  "- texto"  (util para la bibliografia).
  - tablas Markdown; dentro de una celda, <br> produce un salto de linea.

Genera un .docx (nombre del campo `salida`) en la misma carpeta del .md,
replicando el formato de la plantilla IPP (portada + secciones + imagenes
centradas con pie en cursiva). Si falta una imagen, deja un placeholder rojo
para no abortar la generacion.
"""
import re
import sys
from pathlib import Path

import yaml
from docx import Document
from docx.shared import Pt, Cm, Emu, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

IMG_RE = re.compile(r"^!\[(.*?)\]\((.*?)\)(?:\{width=(\d+(?:[.,]\d+)?)cm\})?\s*$")  # ancho opcional: {width=13cm}
TABLE_SEP_RE = re.compile(r"^:?-{2,}:?$")


def parse_md(path: Path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.DOTALL)
    if not m:
        sys.exit("ERROR: el .md no tiene frontmatter YAML (--- ... ---).")
    meta = yaml.safe_load(m.group(1)) or {}
    return meta, m.group(2)


def parse_sections(body: str):
    """Lista de (titulo, bloques); bloque = ('p',txt)|('img',pie,ruta)|('li',txt)."""
    sections, current = [], None
    for raw in body.splitlines():
        line = raw.strip()
        if line.startswith("## "):
            current = (line[3:].strip(), [])
            sections.append(current)
            continue
        if current is None or not line:
            continue
        mimg = IMG_RE.match(line)
        if mimg:
            current[1].append(("img", mimg.group(1), mimg.group(2), mimg.group(3)))
        elif line.startswith("|"):
            cells = [c.strip() for c in line.strip("|").split("|")]
            if all(TABLE_SEP_RE.match(c) for c in cells):
                continue  # fila separadora de encabezado (|---|---|)
            if current[1] and current[1][-1][0] == "table":
                current[1][-1][1].append(cells)
            else:
                current[1].append(("table", [cells]))
        elif line.startswith("- "):
            current[1].append(("li", line[2:].strip()))
        else:
            current[1].append(("p", line))
    return sections


def add_caption(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(text)
    run.italic = True
    run.font.size = Pt(9)


def add_image(doc, img_path: Path, pie: str, width_cm=None):
    """Inserta imagen centrada, escalando segun orientacion para no desbordar; width_cm fuerza el ancho."""
    try:
        from PIL import Image
        with Image.open(img_path) as im:
            w, h = im.size
    except Exception:
        w, h = 1, 1
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run()
    if width_cm:
        run.add_picture(str(img_path), width=Cm(float(str(width_cm).replace(",", "."))))
    elif h > w:  # vertical (p. ej. captura del emulador)
        run.add_picture(str(img_path), height=Cm(11))
    elif h / w * 15 > 8:  # horizontal pero alta (p. ej. tablero Kanban): tope de altura
        run.add_picture(str(img_path), height=Cm(8))
    else:      # horizontal (p. ej. captura de codigo)
        run.add_picture(str(img_path), width=Cm(15))
    add_caption(doc, pie)


def add_table(doc, rows):
    """Tabla compacta (Table Grid, 8 pt, encabezado en negrita) a partir de filas Markdown."""
    ncols = max(len(r) for r in rows)
    table = doc.add_table(rows=len(rows), cols=ncols)
    table.style = "Table Grid"
    table.autofit = False
    # margenes verticales de celda en 0 (compacta ~1 mm por fila sin perder legibilidad)
    tblPr = table._tbl.tblPr
    mar = OxmlElement("w:tblCellMar")
    for side, val in (("top", 0), ("bottom", 0), ("left", 80), ("right", 80)):
        el = OxmlElement(f"w:{side}")
        el.set(qn("w:w"), str(val))
        el.set(qn("w:type"), "dxa")
        mar.append(el)
    tblPr.append(mar)
    # anchos proporcionales al largo PROMEDIO del texto de cada columna (acotado 8-60), sobre 15,5 cm utiles;
    # el promedio evita que una etiqueta larga aislada ensanche una columna de rotulos (p. ej. un acta Campo|Contenido)
    lens = []
    for j in range(ncols):
        vals = [len(r[j]) for r in rows[1:] if j < len(r)] or [len(rows[0][j]) if j < len(rows[0]) else 0]
        lens.append(min(max(sum(vals) / len(vals), 8), 60))
    if ncols == 2 and lens[0] < 35 <= lens[1]:  # tabla rotulo|contenido (p. ej. un acta): rotulos al 22 %
        lens = [22, 78]
    widths = [Emu(int(Cm(15.5) * l / sum(lens))) for l in lens]
    for j, w in enumerate(widths):
        table.columns[j].width = w  # w:gridCol (Pages/Word); w:tcW se fija por celda abajo
    for i, row in enumerate(rows):
        for j in range(ncols):
            cell = table.cell(i, j)
            cell.width = widths[j]
            par = cell.paragraphs[0]
            par.paragraph_format.space_after = Pt(0)
            texto = (row[j] if j < len(row) else "").replace("<br>", "\n")  # <br> = salto de linea en celda
            run = par.add_run(texto)
            run.font.size = Pt(8)
            if i == 0:
                run.bold = True


def add_placeholder(doc, ruta: str, pie: str):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(f"[FALTA IMAGEN: {ruta}]")
    r.bold = True
    r.font.color.rgb = RGBColor(0xC0, 0x00, 0x00)
    add_caption(doc, pie)


def bullet(doc, label, value):
    p = doc.add_paragraph(style="List Bullet")
    rb = p.add_run(f"{label}: ")
    rb.bold = True
    p.add_run("" if value is None else str(value))


def build(meta, sections, base_dir: Path):
    doc = Document()
    for section in doc.sections:  # margenes de la plantilla IPP (Formato_TG-TI.docx)
        section.left_margin = section.right_margin = Cm(3)
        section.top_margin = section.bottom_margin = Cm(2.5)
    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(11)
    normal.paragraph_format.line_spacing = 1.0   # python-docx trae 1.15; plantilla IPP usa 1.08
    normal.paragraph_format.space_after = Pt(4)  # python-docx trae 10 pt; plantilla IPP usa 8 pt (4 pt para respetar el tope de planas)
    h2 = doc.styles["Heading 2"].paragraph_format
    h2.space_before, h2.space_after = Pt(6), Pt(2)

    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = title.add_run(f"Trabajo {meta.get('trabajo', 'Individual')}")
    r.bold = True
    r.font.size = Pt(16)
    doc.add_paragraph()

    doc.add_heading("Identificacion del trabajo", level=2)
    for label, key in [("Modulo", "modulo"), ("Asignatura", "asignatura"),
                        ("RA", "ra"), ("Docente Online", "docente"),
                        ("Fecha de entrega", "fecha")]:
        bullet(doc, label, meta.get(key))

    doc.add_heading("Identificacion del/los estudiante/s", level=2)
    bullet(doc, "Nombre y apellido", meta.get("estudiante"))
    bullet(doc, "Carrera", meta.get("carrera"))

    doc.add_page_break()

    missing = []
    for titulo, bloques in sections:
        doc.add_heading(titulo, level=2)
        for blk in bloques:
            if blk[0] == "p":
                par = doc.add_paragraph(blk[1])
                par.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            elif blk[0] == "li":
                doc.add_paragraph(blk[1], style="List Bullet")
            elif blk[0] == "table":
                add_table(doc, blk[1])
            elif blk[0] == "img":
                _, pie, ruta, width_cm = blk
                img_path = (base_dir / ruta).resolve()
                if img_path.exists():
                    add_image(doc, img_path, pie, width_cm)
                else:
                    missing.append(ruta)
                    add_placeholder(doc, ruta, pie)
    return doc, missing


def main():
    if len(sys.argv) < 2:
        sys.exit("Uso: uv run tools/generar_informe_ipp.py <informe.md>")
    md_path = Path(sys.argv[1]).resolve()
    if not md_path.exists():
        sys.exit(f"No existe el archivo: {md_path}")
    meta, body = parse_md(md_path)
    sections = parse_sections(body)
    doc, missing = build(meta, sections, md_path.parent)
    salida = meta.get("salida") or f"Informe_Modulo_{meta.get('modulo', 'X')}.docx"
    out_path = md_path.parent / salida
    doc.save(str(out_path))
    print(f"OK: generado -> {out_path}")
    if missing:
        print("ADVERTENCIA: faltan imagenes (se dejo placeholder rojo):")
        for m in missing:
            print(f"  - {m}")
    else:
        print("Todas las imagenes fueron insertadas.")


if __name__ == "__main__":
    main()
