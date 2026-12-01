"""Genera el diagrama de Gantt del proyecto Océano Azul Chile (PNG + XLSX).

Estilo de la Tabla 3 de la Lectura 3: grilla Actividad × mes, rojo = camino
crítico, gris = actividades con holgura, flechas de dependencia y leyenda.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyArrowPatch
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

BASE = Path(__file__).resolve().parent
MESES = ["Sep 26", "Oct 26", "Nov 26", "Dic 26", "Ene 27", "Feb 27",
         "Mar 27", "Abr 27", "May 27", "Jun 27", "Jul 27", "Ago 27"]

# (actividad, mes_inicio, mes_fin, tipo, predecesora)  -- meses 1..12
ROWS = [("Inicio y planificación (acta, EDT, cronograma)", 1, 1, "crit", "—")]
for k, s in enumerate((1, 4, 7, 10), start=1):
    prev = "Inicio y planificación" if k == 1 else f"It. {k-1} · Habilitación y apertura"
    ROWS += [
        (f"It. {k} · Ubicaciones y franquiciados (locales {3*k-2}-{3*k})", s, s, "crit", prev),
        (f"It. {k} · Habilitación y apertura de los locales", s + 1, s + 2, "crit",
         f"It. {k} · Ubicaciones y franquiciados"),
        (f"It. {k} · Capacitación y marketing de lanzamiento", s + 1, s + 2, "slack",
         f"It. {k} · Ubicaciones y franquiciados"),
    ]
ROWS.append(("Cierre y transferencia a procesos", 12, 12, "crit", "It. 4 · Habilitación y apertura"))

NAVY, RED, GREY, CELL, LINE = "#0F4C81", "#C00000", "#BFBFBF", "#F4F5F7", "#FFFFFF"


def png(path: Path):
    n = len(ROWS)
    label_w, col_w, row_h, head_h = 2.55, 0.33, 0.165, 0.22
    legend_h = 0.30
    W = label_w + 12 * col_w
    H = head_h + n * row_h + legend_h
    fig = plt.figure(figsize=(W + 0.06, H + 0.06), dpi=300)
    ax = fig.add_axes([0.005, 0.005, 0.99, 0.99])
    ax.set_xlim(0, W)
    ax.set_ylim(-legend_h, head_h + n * row_h)
    ax.axis("off")
    top = head_h + n * row_h
    # encabezado
    ax.add_patch(Rectangle((0, top - head_h), W, head_h, color=NAVY, lw=0))
    ax.text(0.06, top - head_h / 2, "Actividad", color="white", fontsize=7, fontweight="bold", va="center")
    for j, m in enumerate(MESES):
        x = label_w + j * col_w
        ax.text(x + col_w / 2, top - head_h / 2, m, color="white", fontsize=5.4, fontweight="bold",
                ha="center", va="center")
        ax.plot([x, x], [top - head_h, top], color=LINE, lw=0.8)
    # filas
    centers = []
    for i, (name, s, e, kind, _) in enumerate(ROWS):
        y0 = top - head_h - (i + 1) * row_h
        ax.add_patch(Rectangle((0, y0), W, row_h, color=CELL, lw=0))
        ax.plot([0, W], [y0, y0], color=LINE, lw=0.8)
        for j in range(13):
            x = label_w + j * col_w
            ax.plot([x, x], [y0, y0 + row_h], color=LINE, lw=0.8)
        ax.text(0.06, y0 + row_h / 2, name, fontsize=6.2, va="center", color="#111111")
        color = RED if kind == "crit" else GREY
        ax.add_patch(Rectangle((label_w + (s - 1) * col_w + 0.02, y0 + 0.05),
                               (e - s + 1) * col_w - 0.04, row_h - 0.05, color=color, lw=0))
        centers.append((label_w + (s - 1) * col_w, label_w + e * col_w, y0 + row_h / 2))
    # flechas del camino crítico (fin -> inicio)
    crit_idx = [i for i, r in enumerate(ROWS) if r[3] == "crit"]
    for a, b in zip(crit_idx, crit_idx[1:]):
        xa_end, ya = centers[a][1], centers[a][2]
        xb_start, yb = centers[b][0], centers[b][2]
        if xb_start >= xa_end:  # sucesora empieza al terminar la anterior
            ax.add_patch(FancyArrowPatch((xa_end - 0.06, ya), (xb_start + 0.06, yb),
                                         connectionstyle="angle,angleA=0,angleB=90,rad=0",
                                         arrowstyle="-|>", mutation_scale=5, lw=0.7, color="#111111"))
    # leyenda
    ly = -0.10
    ax.add_patch(Rectangle((0.06, ly - 0.045), 0.42, 0.09, color=RED, lw=0))
    ax.text(0.56, ly, "Actividades que forman parte del camino crítico", fontsize=6.2, va="center")
    ly2 = -0.225
    ax.add_patch(Rectangle((0.06, ly2 - 0.045), 0.42, 0.09, color=GREY, lw=0))
    ax.text(0.56, ly2, "Actividades con holgura, fuera del camino crítico", fontsize=6.2, va="center")
    ax.text(W - 0.06, ly2, "Unidad de tiempo: mes · Línea base aprobada el 01/09/2026", fontsize=5.8,
            va="center", ha="right", color="#333333")
    fig.savefig(path, dpi=300, facecolor="white")
    plt.close(fig)


def xlsx(path: Path):
    wb = Workbook()
    ws = wb.active
    ws.title = "Gantt"
    thin = Side(style="thin", color="D9D9D9")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)
    head_fill = PatternFill("solid", fgColor=NAVY.lstrip("#"))
    red_fill = PatternFill("solid", fgColor=RED.lstrip("#"))
    grey_fill = PatternFill("solid", fgColor=GREY.lstrip("#"))
    cell_fill = PatternFill("solid", fgColor=CELL.lstrip("#"))

    ws["A1"] = "Diagrama de Gantt – Desembarco de Océano Azul en Chile (12 sucursales, 01/09/2026 – 31/08/2027)"
    ws["A1"].font = Font(bold=True, size=12)
    ws["A2"] = "Unidad de tiempo: mes. Línea base aprobada con el acta de constitución el 01/09/2026."
    ws["A2"].font = Font(italic=True, size=9)

    headers = ["Actividad", "Inicio", "Fin", "Duración (meses)", "Predecesora", "Camino crítico"] + MESES
    ws.append([])
    ws.append(headers)
    hr = ws.max_row
    for j, h in enumerate(headers, start=1):
        c = ws.cell(row=hr, column=j)
        c.fill, c.font, c.border = head_fill, Font(bold=True, color="FFFFFF", size=10), border
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    for name, s, e, kind, pred in ROWS:
        ws.append([name, MESES[s - 1], MESES[e - 1], e - s + 1, pred, "Sí" if kind == "crit" else "No"] + [""] * 12)
        r = ws.max_row
        for j in range(1, 7 + 12):
            c = ws.cell(row=r, column=j)
            c.border = border
            c.font = Font(size=9)
            c.alignment = Alignment(vertical="center", horizontal="left" if j == 1 or j == 5 else "center")
            if j > 6:
                c.fill = cell_fill
        for m in range(s, e + 1):
            ws.cell(row=r, column=6 + m).fill = red_fill if kind == "crit" else grey_fill
    r = ws.max_row + 2
    ws.cell(row=r, column=1, value="Referencias").font = Font(bold=True, size=10)
    ws.cell(row=r + 1, column=1).fill = red_fill
    ws.cell(row=r + 1, column=2, value="Actividades que forman parte del camino crítico").font = Font(size=9)
    ws.cell(row=r + 2, column=1).fill = grey_fill
    ws.cell(row=r + 2, column=2, value="Actividades con holgura, fuera del camino crítico").font = Font(size=9)

    widths = [62, 9, 9, 10, 40, 10] + [8] * 12
    for j, w in enumerate(widths, start=1):
        ws.column_dimensions[get_column_letter(j)].width = w
    ws.row_dimensions[hr].height = 30
    ws.freeze_panes = ws.cell(row=hr + 1, column=7)
    wb.save(path)


if __name__ == "__main__":
    png(BASE / "gantt_oceano_azul.png")
    xlsx(BASE / "Gantt – Océano Azul Chile – Aránguiz_Christian.xlsx")
    print("OK: gantt_oceano_azul.png + xlsx generados")
