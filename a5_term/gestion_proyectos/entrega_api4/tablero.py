"""Tablero de control del proyecto Océano Azul Chile al mes 6 (XLSX con fórmulas + PNG).

Estilo de la Figura 8 de la Lectura 4: Indicador · Frecuencia de medición · Planificado ·
Real · Desvío, con semáforo (verde >= 0 %, amarillo 0,1 % a -15 %, rojo < -15,1 %) y Referencias.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from openpyxl import Workbook
from openpyxl.formatting.rule import CellIsRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

BASE = Path(__file__).resolve().parent
NAVY, GREEN, YELLOW, RED, GREY = "0F4C81", "92D050", "FFFF00", "FF0000", "F2F2F2"

# (indicador, frecuencia, planificado, real, tipo)  tipo: "mas" = mas es mejor, "menos" = costo
ROWS = [
    ("Avance en días de proyecto", "Semanal", 0.50, 0.44, "pct"),
    ("Sucursales abiertas (entregables)", "Mensual", 6, 4, "mas"),
    ("Ubicaciones aprobadas", "Mensual", 6, 5, "mas"),
    ("Costos ejecutados (€)", "Mensual", 1_000_000, 1_080_000, "menos"),
    ("Reuniones de proyecto realizadas", "Semanal", 24, 24, "mas"),
]


def desvio(plan, real, tipo):
    return (plan - real) / plan if tipo == "menos" else (real - plan) / plan


def fmt(v, tipo):
    if tipo == "pct":
        return f"{v:.0%}".replace("%", " %")
    if tipo == "menos":
        return f"{v:,.0f} €".replace(",", " ")
    return f"{v:d}"


def xlsx(path: Path):
    wb = Workbook()
    ws = wb.active
    ws.title = "Tablero de control"
    thin = Side(style="thin", color="7F7F7F")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)
    head_fill = PatternFill("solid", fgColor=NAVY)

    ws["A1"] = "Tablero de Control de Proyecto"
    ws["A1"].font = Font(bold=True, size=14)
    ws["A2"] = "Proyecto:"
    ws["A2"].font = Font(bold=True)
    ws["B2"] = "Desembarco de Océano Azul en Chile – 12 sucursales franquiciadas en Santiago"
    ws["A3"] = "Corte:"
    ws["A3"].font = Font(bold=True)
    ws["B3"] = "Mes 6 (28/02/2027) – línea base aprobada el 01/09/2026"

    headers = ["Indicador", "Frecuencia de medición", "Planificado", "Real", "Desvío"]
    ws.append([])
    ws.append(headers)
    hr = ws.max_row
    for j, h in enumerate(headers, start=1):
        c = ws.cell(row=hr, column=j)
        c.fill, c.font, c.border = head_fill, Font(bold=True, color="FFFFFF", size=11), border
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    first = hr + 1
    for name, freq, plan, real, tipo in ROWS:
        ws.append([name, freq, plan, real])
        r = ws.max_row
        # formula del desvio: (Real - Plan)/Plan; para costos (Plan - Real)/Plan
        ws.cell(row=r, column=5, value=(f"=(C{r}-D{r})/C{r}" if tipo == "menos" else f"=(D{r}-C{r})/C{r}"))
        for j in range(1, 6):
            c = ws.cell(row=r, column=j)
            c.border = border
            c.font = Font(size=11)
            c.alignment = Alignment(vertical="center", horizontal="left" if j == 1 else "center")
        numfmt = {"pct": "0%", "menos": '#,##0 "€"'}.get(tipo, "0")
        ws.cell(row=r, column=3).number_format = numfmt
        ws.cell(row=r, column=4).number_format = numfmt
        ws.cell(row=r, column=5).number_format = "0%"
        ws.cell(row=r, column=5).font = Font(size=11, bold=True)
    last = ws.max_row
    rng = f"E{first}:E{last}"
    ws.conditional_formatting.add(rng, CellIsRule(operator="greaterThanOrEqual", formula=["0"], fill=PatternFill("solid", fgColor=GREEN)))
    ws.conditional_formatting.add(rng, CellIsRule(operator="between", formula=["-0.15", "-0.0001"], fill=PatternFill("solid", fgColor=YELLOW)))
    ws.conditional_formatting.add(rng, CellIsRule(operator="lessThan", formula=["-0.15"], fill=PatternFill("solid", fgColor=RED)))

    r = last + 2
    ws.cell(row=r, column=1, value="Referencias").font = Font(bold=True, color="FFFFFF")
    ws.cell(row=r, column=1).fill = head_fill
    ws.cell(row=r, column=2).fill = head_fill
    for i, (lab, txt, col) in enumerate([("Sin desvíos", "0 % o mayor", GREEN),
                                          ("Desvío aceptado", "de −0,1 % a −15 %", YELLOW),
                                          ("Desvío no aceptado", "menor a −15,1 %", RED)], start=1):
        ws.cell(row=r + i, column=1, value=lab).border = border
        c = ws.cell(row=r + i, column=2, value=txt)
        c.fill, c.border = PatternFill("solid", fgColor=col), border
    r2 = r + 5
    ws.cell(row=r2, column=1, value="Fórmulas").font = Font(bold=True)
    ws.cell(row=r2 + 1, column=1, value="Desvío = (Real − Planificado) / Planificado; en costos, (Planificado − Real) / Planificado, para que un sobrecosto sea negativo.")
    ws.cell(row=r2 + 2, column=1, value="Avance en días: proporción del plazo transcurrido (181 de 365 días) frente al avance real ponderado de las actividades del cronograma.")

    for j, w in enumerate([36, 22, 16, 16, 12], start=1):
        ws.column_dimensions[get_column_letter(j)].width = w
    ws.row_dimensions[hr].height = 30
    wb.save(path)


def png(path: Path):
    cols = ["Indicador", "Frecuencia de medición", "Planificado", "Real", "Desvío"]
    widths = [2.55, 1.35, 1.05, 1.05, 0.75]
    W = sum(widths)
    row_h, head_h = 0.24, 0.28
    n = len(ROWS)
    ref_h = 0.21 * 4 + 0.04
    H = 0.34 + head_h + n * row_h + 0.10 + ref_h
    fig = plt.figure(figsize=(W + 0.06, H + 0.06), dpi=300)
    ax = fig.add_axes([0.005, 0.005, 0.99, 0.99])
    ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis("off")
    y = H - 0.02
    ax.text(W / 2, y - 0.12, "Tablero de Control de Proyecto", ha="center", va="center", fontsize=8.5, fontweight="bold")
    ax.text(0.04, y - 0.28, "Proyecto: Desembarco de Océano Azul en Chile · Corte: mes 6 (28/02/2027)", fontsize=6.2, va="center")
    y -= 0.34
    x = 0
    for c, w in zip(cols, widths):
        ax.add_patch(Rectangle((x, y - head_h), w, head_h, facecolor="#" + NAVY, edgecolor="white", lw=0.6))
        ax.text(x + 0.05 if c == "Indicador" else x + w / 2, y - head_h / 2, c, color="white", fontsize=6.4,
                fontweight="bold", ha="left" if c == "Indicador" else "center", va="center")
        x += w
    y -= head_h
    for name, freq, plan, real, tipo in ROWS:
        d = desvio(plan, real, tipo)
        col = "#" + (GREEN if d >= 0 else YELLOW if d >= -0.15 else RED)
        vals = [name, freq, fmt(plan, tipo), fmt(real, tipo), f"{d:+.0%}".replace("%", " %").replace("+0 %", "0 %").replace("-", "\u2212")]
        x = 0
        for i, (v, w) in enumerate(zip(vals, widths)):
            face = col if i == 4 else ("#" + GREY if i == 0 else "white")
            ax.add_patch(Rectangle((x, y - row_h), w, row_h, facecolor=face, edgecolor="#7F7F7F", lw=0.5))
            ax.text(x + 0.05 if i == 0 else x + w / 2, y - row_h / 2, v, fontsize=6.2,
                    ha="left" if i == 0 else "center", va="center", fontweight="bold" if i == 4 else "normal")
            x += w
        y -= row_h
    y -= 0.10
    ax.add_patch(Rectangle((0, y - 0.21), 2.2, 0.21, facecolor="#" + NAVY, edgecolor="white", lw=0.6))
    ax.text(0.05, y - 0.105, "Referencias", color="white", fontsize=6.0, fontweight="bold", va="center")
    y -= 0.21
    for lab, txt, c in [("Sin desvíos", "0 % o mayor", GREEN), ("Desvío aceptado", "de −0,1 % a −15 %", YELLOW),
                        ("Desvío no aceptado", "menor a −15,1 %", RED)]:
        ax.add_patch(Rectangle((0, y - 0.21), 1.1, 0.21, facecolor="white", edgecolor="#7F7F7F", lw=0.5))
        ax.add_patch(Rectangle((1.1, y - 0.21), 1.1, 0.21, facecolor="#" + c, edgecolor="#7F7F7F", lw=0.5))
        ax.text(0.05, y - 0.105, lab, fontsize=5.8, va="center")
        ax.text(1.15, y - 0.105, txt, fontsize=5.8, va="center")
        y -= 0.21
    fig.savefig(path, dpi=300, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    xlsx(BASE / "Tablero de control – Océano Azul Chile – Aránguiz_Christian.xlsx")
    png(BASE / "tablero_control.png")
    for name, freq, plan, real, tipo in ROWS:
        print(f"{name:36s} {fmt(plan, tipo):>12s} {fmt(real, tipo):>12s} {desvio(plan, real, tipo):+.0%}")
    print("OK: xlsx + png")
