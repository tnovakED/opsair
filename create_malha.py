"""
OPSAIR — Gerador de malha aérea fictícia (teste)
Uso: python create_malha.py
Saída: malha_bsb_teste.xlsx
"""
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

wb = Workbook()
ws = wb.active
ws.title = "Malha BSB"

thin   = Side(style="thin", color="243550")
border = Border(left=thin, right=thin, top=thin, bottom=thin)
center = Alignment(horizontal="center", vertical="center")

# ── Grupo de cabeçalhos (linha 1) ──────────────────────────────────────────
groups = [
    (1, 1,  "#",        None),
    (2, 4,  "CHEGADA",  "00C2FF"),
    (5, 8,  "SAÍDA",    "00E676"),
    (9, 14, "OPERAÇÃO", "FFD600"),
    (15,15, "ITENS",    "A78BFA"),
    (16,16, "STATUS",   "3D5A78"),
]
ws.row_dimensions[1].height = 18
for start, end, label, color in groups:
    if label == "#":
        c = ws.cell(1, 1, "#")
        c.font = Font(bold=True, color="3D5A78", size=9)
        c.fill = PatternFill("solid", fgColor="080C14")
        c.alignment = center
        continue
    ws.merge_cells(start_row=1, start_column=start, end_row=1, end_column=end)
    c = ws.cell(1, start, label)
    c.font = Font(bold=True, color=color or "FFFFFF", size=10)
    c.fill = PatternFill("solid", fgColor="0D1420")
    c.alignment = center

# ── Cabeçalho de colunas (linha 2) ────────────────────────────────────────
cols = ["#","VOO ARR","ARR","STA","VOO DEP","REG","TO","STD","BOX","PAX","TRIP","ORANGE","PORÃO","DEP","ITENS","STATUS"]
ws.row_dimensions[2].height = 20
for i, col in enumerate(cols, 1):
    c = ws.cell(2, i, col)
    c.font = Font(bold=True, color="7A9AB8", size=9)
    c.fill = PatternFill("solid", fgColor="0F1825")
    c.alignment = center
    c.border = border

widths = [4, 9, 6, 7, 9, 10, 6, 7, 6, 6, 12, 12, 8, 9, 8, 12]
for i, w in enumerate(widths, 1):
    ws.column_dimensions[get_column_letter(i)].width = w

# ── Dados fictícios (VOO ARR ≠ VOO DEP = voos de conexão reais) ───────────
flights = [
    # #  VOO_ARR ARR   STA    VOO_DEP  REG       TO    STD    BOX  PAX  TRIP         ORANGE     PORÃO  DEP    ITENS STATUS
    [1, "1463","GRU","05:40","1464","PR-XME","SSA","06:05","16","117","L2 // L4","INDILIANO","05:49","1464","","EM OPERAÇÃO"],
    [2, "1401","CGH","05:45","1402","PR-GEA","GIG","06:10","7", "66", "L2 // L3","DANIEL",   "05:56","1402","","EM OPERAÇÃO"],
    [3, "1830","SDU","05:50","1831","PR-GGQ","VCP","06:15","13","100","L2 // L4","INDILIANO","05:57","1831","","EM OPERAÇÃO"],
    [4, "1763","MAB","05:30","1800","PR-GEJ","SDU","07:00","14","56", "L2 // L3","DANIEL",   "06:34","1800","","EM OPERAÇÃO"],
    [5, "1791","PMW","06:05","1403","PR-XMM","CGH","07:15","8", "118","T2 // T4","JUANIE",   "",     "1403","","AGUARDANDO"],
    [6, "",    "",   "",     "1540","PR-YRF","GRU","08:00","3", "142","Local",   "MARCOS",   "",     "1540","","AGUARDANDO"],
    [7, "1205","GYN","07:30","1206","PR-GXD","CGH","08:30","5", "89", "L2 // L3","INDILIANO","",    "1206","","AGUARDANDO"],
    [8, "",    "",   "",     "1910","PR-YSA","GIG","09:15","11","76", "Local",   "DANIEL",   "",     "1910","","AGUARDANDO"],
    [9, "2210","FOR","09:00","2211","PR-YTB","VCP","10:00","6", "134","L3 // L5","JUANIE",   "",     "2211","","AGUARDANDO"],
    [10,"",    "",   "",     "1750","PR-GTZ","BSB","10:30","2", "95", "Local",   "MARCOS",   "",     "1750","","AGUARDANDO"],
]

row_fills = [
    PatternFill("solid", fgColor="080C14"),
    PatternFill("solid", fgColor="0D1420"),
]
status_colors = {
    "EM OPERAÇÃO": "FFD600",
    "AGUARDANDO":  "3D5A78",
    "CONCLUÍDO":   "00E676",
    "ATRASADO":    "FF3D3D",
}

for idx, row in enumerate(flights, 3):
    ws.row_dimensions[idx].height = 18
    for col, val in enumerate(row, 1):
        c = ws.cell(idx, col, val)
        c.alignment = center
        c.border = border
        if   col == 2:  c.font = Font(color="00C2FF", bold=True, size=10)
        elif col == 5:  c.font = Font(color="00E676", bold=True, size=10)
        elif col == 6:  c.font = Font(color="A78BFA", bold=True, size=10)
        elif col == 9:  c.font = Font(color="FFD600", bold=True, size=12)
        elif col == 16:
            color = status_colors.get(str(val), "3D5A78")
            c.font = Font(color=color, bold=True, size=9)
        else:
            c.font = Font(color="B0C8E0", size=10)
        c.fill = row_fills[idx % 2]

ws.freeze_panes = "B3"

out = "malha_bsb_teste.xlsx"
wb.save(out)
print(f"Excel salvo: {out}")
print(f"Linhas de dados: {len(flights)}")
print("Colunas:", ", ".join(cols))
