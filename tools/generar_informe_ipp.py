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
  - imagenes referenciadas como  ![pie de imagen](ruta/relativa/al/md.png)
  - items de lista con  "- texto"  (util para la bibliografia).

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
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

IMG_RE = re.compile(r"^!\[(.*?)\]\((.*?)\)\s*$")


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
            current[1].append(("img", mimg.group(1), mimg.group(2)))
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


def add_image(doc, img_path: Path, pie: str):
    """Inserta imagen centrada, escalando segun orientacion para no desbordar."""
    try:
        from PIL import Image
        with Image.open(img_path) as im:
            w, h = im.size
    except Exception:
        w, h = 1, 1
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run()
    if h > w:  # vertical (p. ej. captura del emulador)
        run.add_picture(str(img_path), height=Cm(11))
    else:      # horizontal (p. ej. captura de codigo)
        run.add_picture(str(img_path), width=Cm(15))
    add_caption(doc, pie)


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
    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(11)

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
            elif blk[0] == "img":
                _, pie, ruta = blk
                img_path = (base_dir / ruta).resolve()
                if img_path.exists():
                    add_image(doc, img_path, pie)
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
