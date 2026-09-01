"""Informe de cierre en PowerPoint (6 filminas) + miniaturas PNG del mismo contenido.

Uso:  uv run --with python-pptx --with matplotlib --with pillow python presentacion.py
"""
import textwrap
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Inches, Pt

BASE = Path(__file__).resolve().parent
NAVY, RED, GREEN, YELLOW, GREY, DARK = "0F4C81", "C00000", "92D050", "FFD700", "F2F2F2", "1A1A1A"
FOOT = "Informe de cierre · Desembarco de Océano Azul en Chile · Gerencia de Franquicias · septiembre de 2027"

# ---------------------------------------------------------------- contenido
SLIDES = [
    {"kind": "cover",
     "title": "Informe de cierre de proyecto",
     "subtitle": "Desembarco de Océano Azul en Chile: doce sucursales franquiciadas en Santiago",
     "claim": "Objetivo cumplido: 12 sucursales abiertas y operativas al 31 de agosto de 2027",
     "meta": ["Sponsor: Director de Operaciones", "Cliente: máster franquiciado de Chile",
              "Líder de proyectos: Christian Aránguiz, Gerencia de Franquicias",
              "Reunión de cierre con la junta directiva · sede central · septiembre de 2027"],
     "notes": "Saludo y propósito de la reunión: cerrar formalmente el proyecto con la firma del informe. Anunciar los cinco bloques: entregables, tiempos y costos, equipo e indicadores, puesta operativa, lecciones aprendidas."},
    {"kind": "bullets", "title": "Entregables gestionados",
     "bullets": ["12 ubicaciones aprobadas entre las 24 zonas preseleccionadas",
                 "12 franquiciados seleccionados y contratados según el manual de personal",
                 "12 locales habilitados según el manual de infraestructura, con permisos municipales, CRM y sistema de gestión",
                 "12 franquiciados capacitados en administración y comercialización",
                 "12 sucursales abiertas: 3 · 1 · 4 · 4 por iteración (línea base: 3 · 3 · 3 · 3)",
                 "Operación transferida al máster franquiciado bajo los procesos de casa central"],
     "kpi": ("12/12", "sucursales abiertas"),
     "note": "Todos los hitos del acta de constitución cumplidos",
     "notes": "Recorrer los seis hitos del acta. Destacar que las aperturas se recuperaron en las iteraciones 3 y 4 y que la operación ya está transferida al máster franquiciado."},
    {"kind": "table", "title": "Ejecución de tiempos y costos",
     "head": ["Concepto", "Línea base", "Ejecución real", "Desvío"],
     "rows": [["Plazo", "12 meses (01/09/2026 – 31/08/2027)", "12 meses, cierre el 31/08/2027", "0 %"],
              ["Aperturas por iteración", "3 · 3 · 3 · 3", "3 · 1 · 4 · 4", "Replanificado (solicitud de cambio n.º 1, marzo de 2027)"],
              ["Hito crítico: ubicaciones", "6 al mes 6", "5 al mes 6 · 12 al mes 10", "Recuperado"],
              ["Costos", "2 000 000 €", "2 060 000 €", "−3 % (aceptado)"]],
     "note": "El retraso del mes 6 se absorbió ampliando las iteraciones 3 y 4 a cuatro locales, con aprobación formal del sponsor y del cliente",
     "notes": "Explicar el desvío del mes 6 (cuatro locales frente a seis), sus causas (curva de aprendizaje, ubicaciones, obras) y la solicitud de cambio que replanificó las iteraciones 3 y 4. El sobrecosto del 3 % quedó dentro del desvío aceptado."},
    {"kind": "split", "title": "Recursos humanos e indicadores finales",
     "left_title": "Equipo del proyecto",
     "left": ["Sponsor: Director de Operaciones", "Líder de proyectos (project manager y scrum master)",
              "Supervisor y dos colaboradores de Franquicias", "Referentes de Obras, Compras y Finanzas",
              "Máster franquiciado de Chile (product owner)", "12 franquiciados, constructoras y proveedores"],
     "tiles": [("Entregables", "100 %", GREEN), ("Plazo", "0 % de desvío", GREEN),
               ("Costos", "−3 %", YELLOW), ("Reuniones", "100 %", GREEN)],
     "notes": "Agradecer al equipo y a los referentes de las áreas. Leer el tablero final: tres indicadores en verde y costos en amarillo, dentro del desvío aceptado."},
    {"kind": "bullets", "title": "Puesta operativa: del proyecto a los procesos",
     "bullets": ["Operación diaria de cada sucursal bajo los manuales de casa central, a cargo del máster franquiciado",
                 "Mantenimiento de locales e infraestructura incorporado a los procesos de Obras",
                 "CRM y sistema de gestión: soporte, actualización y capacitación continua",
                 "Marketing regional y ventas de paquetes turísticos: gerencias de Marketing, Ventas y Viajes",
                 "Cierre de contratos con constructoras y proveedores; garantías vigentes",
                 "Archivo del proyecto y lecciones aprendidas disponibles para próximos desembarcos"],
     "note": "El proyecto termina; el resultado se sostiene de forma sistemática a través de procesos",
     "notes": "Señalar qué proceso y qué área queda a cargo de cada aspecto del resultado; las gerencias de Marketing, Ventas y Viajes reciben la operación comercial."},
    {"kind": "lessons", "title": "Lecciones aprendidas y cierre formal",
     "head": ["Entregable", "Error, inconveniente u omisión", "Lección aprendida"],
     "rows": [["Sucursales abiertas", "Planificar la apertura como lineal (un local por mes) sin prever la curva de aprendizaje ni la complejidad de ubicaciones y obras",
               "Planificar una rampa progresiva por iteraciones, con holgura para ubicaciones y contingencia para obras"],
              ["Tablero de control", "Demorar la formalización de los indicadores; la Dirección no tenía una medida objetiva del avance",
               "Definir el tablero en el acta de constitución y reportarlo al sponsor con frecuencia fija desde el primer mes"]],
     "signatures": ["Director de Operaciones (sponsor)", "Máster franquiciado de Chile (cliente)", "Líder de proyectos"],
     "place": "Sede central, 15 de septiembre de 2027",
     "notes": "Presentar las dos lecciones aprendidas y su aplicación en próximos desembarcos. Solicitar la firma del sponsor y del cliente para dar por cerrado el proyecto."},
]


# ---------------------------------------------------------------- pptx
def rgb(h):
    return RGBColor.from_string(h)


def add_text(slide, x, y, w, h, text, size=18, bold=False, color=DARK, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    lines = text if isinstance(text, list) else [text]
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        r = p.add_run()
        r.text = line
        r.font.size, r.font.bold, r.font.name = Pt(size), bold, "Calibri"
        r.font.color.rgb = rgb(color)
    return tb


def add_bullets(slide, x, y, w, h, items, size=18):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    for i, it in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(8)
        r = p.add_run()
        r.text = "•  " + it
        r.font.size, r.font.name = Pt(size), "Calibri"
        r.font.color.rgb = rgb(DARK)
    return tb


def add_rect(slide, x, y, w, h, fill, line=None):
    from pptx.enum.shapes import MSO_SHAPE
    s = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    s.fill.solid()
    s.fill.fore_color.rgb = rgb(fill)
    if line:
        s.line.color.rgb = rgb(line)
    else:
        s.line.fill.background()
    s.shadow.inherit = False
    return s


def frame(slide, n, title):
    add_rect(slide, 0, 0, 13.333, 1.0, NAVY)
    add_text(slide, 0.5, 0.15, 12.3, 0.7, title, size=28, bold=True, color="FFFFFF", anchor=MSO_ANCHOR.MIDDLE)
    add_rect(slide, 0, 7.05, 13.333, 0.45, GREY)
    add_text(slide, 0.5, 7.08, 11.5, 0.4, FOOT, size=10, color="555555", anchor=MSO_ANCHOR.MIDDLE)
    add_text(slide, 12.3, 7.08, 0.6, 0.4, f"{n}/6", size=10, color="555555", align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE)


def add_table(slide, x, y, w, head, rows, col_w, size=13):
    shape = slide.shapes.add_table(len(rows) + 1, len(head), Inches(x), Inches(y), Inches(w), Inches(0.4 * (len(rows) + 1)))
    t = shape.table
    for j, cw in enumerate(col_w):
        t.columns[j].width = Inches(cw)
    for j, h in enumerate(head):
        c = t.cell(0, j)
        c.text = h
        c.fill.solid(); c.fill.fore_color.rgb = rgb(NAVY)
        for p in c.text_frame.paragraphs:
            for r in p.runs:
                r.font.size, r.font.bold, r.font.name = Pt(size), True, "Calibri"
                r.font.color.rgb = rgb("FFFFFF")
    for i, row in enumerate(rows, start=1):
        for j, v in enumerate(row):
            c = t.cell(i, j)
            c.text = v
            c.fill.solid(); c.fill.fore_color.rgb = rgb("FFFFFF" if i % 2 else GREY)
            for p in c.text_frame.paragraphs:
                for r in p.runs:
                    r.font.size, r.font.name = Pt(size), "Calibri"
                    r.font.color.rgb = rgb(DARK)
                    r.font.bold = (j == 0)
    return shape


def build_pptx(path: Path):
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
    blank = prs.slide_layouts[6]
    for n, s in enumerate(SLIDES, start=1):
        sl = prs.slides.add_slide(blank)
        k = s["kind"]
        if k == "cover":
            add_rect(sl, 0, 0, 13.333, 7.5, NAVY)
            add_text(sl, 0.8, 1.2, 11.5, 1.0, s["title"], size=40, bold=True, color="FFFFFF")
            add_rect(sl, 0.85, 2.3, 1.4, 0.08, RED)
            add_text(sl, 0.8, 2.55, 11.5, 0.8, s["subtitle"], size=22, color="DCE6F2")
            add_text(sl, 0.8, 3.45, 11.5, 0.7, s["claim"], size=20, bold=True, color="FFFFFF")
            add_text(sl, 0.8, 4.7, 11.5, 2.0, s["meta"], size=14, color="DCE6F2")
            add_text(sl, 12.3, 7.08, 0.6, 0.4, "1/6", size=10, color="DCE6F2", align=PP_ALIGN.RIGHT)
            if s.get("notes"):
                sl.notes_slide.notes_text_frame.text = s["notes"]
            continue
        frame(sl, n, s["title"])
        if k == "bullets":
            if "kpi" in s:
                from pptx.enum.shapes import MSO_SHAPE
                c = sl.shapes.add_shape(MSO_SHAPE.OVAL, Inches(10.3), Inches(1.7), Inches(2.4), Inches(2.4))
                c.fill.solid(); c.fill.fore_color.rgb = rgb(NAVY); c.line.fill.background(); c.shadow.inherit = False
                add_text(sl, 10.3, 2.3, 2.4, 0.8, s["kpi"][0], size=34, bold=True, color="FFFFFF", align=PP_ALIGN.CENTER)
                add_text(sl, 10.1, 4.2, 2.8, 0.5, s["kpi"][1], size=14, bold=True, color=NAVY, align=PP_ALIGN.CENTER)
                add_bullets(sl, 0.7, 1.3, 9.2, 4.8, s["bullets"], size=18)
            else:
                add_bullets(sl, 0.7, 1.3, 12.0, 4.8, s["bullets"], size=19)
            add_rect(sl, 0.7, 6.2, 12.0, 0.6, "E8EEF6")
            add_text(sl, 0.9, 6.25, 11.6, 0.5, s["note"], size=14, bold=True, color=NAVY, anchor=MSO_ANCHOR.MIDDLE)
        elif k == "table":
            add_table(sl, 0.7, 1.4, 12.0, s["head"], s["rows"], [2.6, 3.2, 3.2, 3.0], size=14)
            add_rect(sl, 0.7, 6.2, 12.0, 0.6, "E8EEF6")
            add_text(sl, 0.9, 6.25, 11.6, 0.5, s["note"], size=13, bold=True, color=NAVY, anchor=MSO_ANCHOR.MIDDLE)
        elif k == "split":
            add_text(sl, 0.7, 1.25, 6.0, 0.5, s["left_title"], size=18, bold=True, color=NAVY)
            add_bullets(sl, 0.7, 1.8, 6.2, 4.8, s["left"], size=16)
            add_text(sl, 7.4, 1.25, 5.5, 0.5, "Indicadores finales de gestión", size=18, bold=True, color=NAVY)
            for i, (lab, val, col) in enumerate(s["tiles"]):
                x = 7.4 + (i % 2) * 2.85
                y = 1.9 + (i // 2) * 2.2
                add_rect(sl, x, y, 2.6, 1.9, col)
                add_text(sl, x, y + 0.25, 2.6, 0.5, lab, size=15, bold=True, color=DARK, align=PP_ALIGN.CENTER)
                add_text(sl, x, y + 0.85, 2.6, 0.7, val, size=24, bold=True, color=DARK, align=PP_ALIGN.CENTER)
        elif k == "lessons":
            add_table(sl, 0.7, 1.3, 12.0, s["head"], s["rows"], [2.4, 4.8, 4.8], size=13)
            add_text(sl, 0.7, 5.0, 12.0, 0.4, "Cierre formal del proyecto: firma del informe y de la presentación", size=15, bold=True, color=NAVY)
            add_text(sl, 0.7, 5.35, 12.0, 0.4, s["place"], size=12, color="555555")
            for i, who in enumerate(s["signatures"]):
                x = 0.9 + i * 4.1
                add_rect(sl, x, 6.3, 3.5, 0.02, DARK)
                add_text(sl, x, 6.35, 3.5, 0.5, who, size=12, color=DARK, align=PP_ALIGN.CENTER)
        if s.get("notes"):
            sl.notes_slide.notes_text_frame.text = s["notes"]
    prs.save(path)


# ---------------------------------------------------------------- miniaturas
def wrap(s, n):
    return "\n".join(textwrap.wrap(s, n))


def render_png(idx: int, s: dict, path: Path):
    W, H = 13.333, 7.5
    fig = plt.figure(figsize=(W, H), dpi=110)
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis("off")
    k = s["kind"]
    Y = lambda y: H - y  # coordenadas desde arriba, como en pptx
    if k == "cover":
        ax.add_patch(Rectangle((0, 0), W, H, color="#" + NAVY))
        ax.text(0.8, Y(1.7), s["title"], color="white", fontsize=34, fontweight="bold", va="center")
        ax.add_patch(Rectangle((0.85, Y(2.38)), 1.4, 0.08, color="#" + RED))
        ax.text(0.8, Y(2.9), wrap(s["subtitle"], 80), color="#DCE6F2", fontsize=18, va="center")
        ax.text(0.8, Y(3.8), wrap(s["claim"], 80), color="white", fontsize=17, fontweight="bold", va="center")
        for i, m in enumerate(s["meta"]):
            ax.text(0.8, Y(4.9 + i * 0.4), m, color="#DCE6F2", fontsize=12, va="center")
        ax.text(W - 0.4, Y(7.28), "1/6", color="#DCE6F2", fontsize=9, ha="right", va="center")
    else:
        ax.add_patch(Rectangle((0, Y(1.0)), W, 1.0, color="#" + NAVY))
        ax.text(0.5, Y(0.5), s["title"], color="white", fontsize=24, fontweight="bold", va="center")
        ax.add_patch(Rectangle((0, 0), W, 0.45, color="#" + GREY))
        ax.text(0.5, 0.22, FOOT, color="#555555", fontsize=8.5, va="center")
        ax.text(W - 0.4, 0.22, f"{idx}/6", color="#555555", fontsize=8.5, ha="right", va="center")
        if k == "bullets":
            if "kpi" in s:
                from matplotlib.patches import Circle
                ax.add_patch(Circle((11.5, Y(2.9)), 1.2, color="#" + NAVY))
                ax.text(11.5, Y(2.9), s["kpi"][0], color="white", fontsize=30, fontweight="bold", ha="center", va="center")
                ax.text(11.5, Y(4.45), s["kpi"][1], color="#" + NAVY, fontsize=12.5, fontweight="bold", ha="center", va="center")
            y = 1.55
            for b in s["bullets"]:
                txt = wrap("•  " + b, 80 if "kpi" in s else 105)
                ax.text(0.7, Y(y), txt, fontsize=15.5, va="top", color="#" + DARK, linespacing=1.15)
                y += 0.62 + 0.3 * (txt.count("\n"))
            ax.add_patch(Rectangle((0.7, Y(6.8)), 12.0, 0.6, color="#E8EEF6"))
            ax.text(0.9, Y(6.5), s["note"], fontsize=12.5, fontweight="bold", color="#" + NAVY, va="center")
        elif k in ("table", "lessons"):
            head, rows = s["head"], s["rows"]
            col_w = [2.6, 3.2, 3.2, 3.0] if k == "table" else [2.4, 4.8, 4.8]
            x0, y = 0.7, 1.4
            rh = 0.45
            x = x0
            for hcell, cw in zip(head, col_w):
                ax.add_patch(Rectangle((x, Y(y + rh)), cw, rh, facecolor="#" + NAVY, edgecolor="white"))
                ax.text(x + 0.1, Y(y + rh / 2), hcell, color="white", fontsize=12, fontweight="bold", va="center")
                x += cw
            y += rh
            for i, row in enumerate(rows):
                wrapped = [wrap(v, int(cw * 7.5)) for v, cw in zip(row, col_w)]
                nl = max(w_.count("\n") for w_ in wrapped) + 1
                h = 0.22 * nl + 0.3
                x = x0
                for j, (v, cw) in enumerate(zip(wrapped, col_w)):
                    ax.add_patch(Rectangle((x, Y(y + h)), cw, h, facecolor="white" if i % 2 == 0 else "#" + GREY, edgecolor="#BFBFBF", lw=0.6))
                    ax.text(x + 0.1, Y(y + h / 2), v, fontsize=11.5, va="center", color="#" + DARK, fontweight="bold" if j == 0 else "normal", linespacing=1.1)
                    x += cw
                y += h
            if k == "table":
                ax.add_patch(Rectangle((0.7, Y(6.8)), 12.0, 0.6, color="#E8EEF6"))
                ax.text(0.9, Y(6.5), wrap(s["note"], 120), fontsize=11.5, fontweight="bold", color="#" + NAVY, va="center")
            else:
                ax.text(0.7, Y(5.25), "Cierre formal del proyecto: firma del informe y de la presentación", fontsize=13, fontweight="bold", color="#" + NAVY, va="center")
                ax.text(0.7, Y(5.55), s["place"], fontsize=10.5, color="#555555", va="center")
                for i, who in enumerate(s["signatures"]):
                    x = 0.9 + i * 4.1
                    ax.plot([x, x + 3.5], [Y(6.3), Y(6.3)], color="#" + DARK, lw=1)
                    ax.text(x + 1.75, Y(6.6), who, fontsize=10.5, ha="center", va="center")
        elif k == "split":
            ax.text(0.7, Y(1.5), s["left_title"], fontsize=15, fontweight="bold", color="#" + NAVY, va="center")
            y = 2.0
            for b in s["left"]:
                txt = wrap("•  " + b, 52)
                ax.text(0.7, Y(y), txt, fontsize=13, va="top", color="#" + DARK)
                y += 0.55 + 0.28 * txt.count("\n")
            ax.text(7.4, Y(1.5), "Indicadores finales de gestión", fontsize=15, fontweight="bold", color="#" + NAVY, va="center")
            for i, (lab, val, col) in enumerate(s["tiles"]):
                x = 7.4 + (i % 2) * 2.85
                yy = 1.9 + (i // 2) * 2.2
                ax.add_patch(Rectangle((x, Y(yy + 1.9)), 2.6, 1.9, color="#" + col))
                ax.text(x + 1.3, Y(yy + 0.5), lab, fontsize=13, fontweight="bold", ha="center", va="center")
                ax.text(x + 1.3, Y(yy + 1.2), val, fontsize=20, fontweight="bold", ha="center", va="center")
    fig.savefig(path, dpi=110, facecolor="white")
    plt.close(fig)


def contact_sheet(paths, out: Path, cols=3, gap=14):
    ims = [Image.open(p) for p in paths]
    w, h = ims[0].size
    rows = (len(ims) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * w + (cols + 1) * gap, rows * h + (rows + 1) * gap), "white")
    for i, im in enumerate(ims):
        x = gap + (i % cols) * (w + gap)
        y = gap + (i // cols) * (h + gap)
        sheet.paste(im, (x, y))
    sheet.save(out)


if __name__ == "__main__":
    out_dir = BASE / "filminas"
    out_dir.mkdir(exist_ok=True)
    build_pptx(BASE / "Informe de cierre – Océano Azul Chile – Aránguiz_Christian.pptx")
    paths = []
    for i, s in enumerate(SLIDES, start=1):
        p = out_dir / f"filmina_{i}.png"
        render_png(i, s, p)
        paths.append(p)
    contact_sheet(paths, BASE / "filminas_cierre.png")
    print("OK: pptx + 6 miniaturas + filminas_cierre.png")
