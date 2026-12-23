import openpyxl
from openpyxl.styles import PatternFill, Alignment, Border, Side

path = "tracker/PDB_Verification_Tracker.xlsx"
wb = openpyxl.load_workbook(path)

ok_fill = PatternFill(start_color="E2EFDA", end_color="E2EFDA", fill_type="solid")
fail_fill = PatternFill(start_color="FCE4D6", end_color="FCE4D6", fill_type="solid")
wrap = Alignment(wrap_text=True, vertical="top")
thin = Side(style="thin", color="BFBFBF")
border = Border(left=thin, right=thin, top=thin, bottom=thin)

# ---------------------------------------------------------
# 1. 0_Requirements — Current sensing row
# ---------------------------------------------------------
ws0 = wb["0_Requirements"]
for r in range(3, ws0.max_row + 1):
    param = str(ws0.cell(row=r, column=2).value or "")
    if "Current sensing" in param:
        ws0.cell(row=r, column=4, value="0.2 mΩ 4-terminal Kelvin shunt (Bourns CSS4C-2726T-L200F, 12 W @100°C) + INA226 each side; 32 mV@160A; 48 mV@240A; clips 409.6 A")
        ws0.cell(row=r, column=6, value="Confirmed / Shunt Locked")
        ws0.cell(row=r, column=7, value="32 mV@160A; 48 mV@240A (96% of 12W); clips at 409.6 A at ±81.92 mV")
        for c in range(1, 8):
            ws0.cell(row=r, column=c).fill = ok_fill

# ---------------------------------------------------------
# 2. 1_Component_Audit — R_Shunt_L1/R1 row
# ---------------------------------------------------------
ws1 = wb["1_Component_Audit"]
for r in range(3, ws1.max_row + 1):
    ref = str(ws1.cell(row=r, column=1).value or "")
    if ref == "R_Shunt_L1/R1":
        ws1.cell(row=r, column=2, value="0.2 mΩ Bourns CSS4C-2726T-L200F")
        ws1.cell(row=r, column=3, value="Custom Bourns 2726 4-term (TBD from DS)")
        ws1.cell(row=r, column=4, value="12 W @100°C; ±1%; ±25 ppm/°C; <3 nH; 4-term Kelvin; AEC-Q200")
        ws1.cell(row=r, column=5, value=35.5)
        ws1.cell(row=r, column=6, value=160)
        ws1.cell(row=r, column=7, value=0.0002)
        ws1.cell(row=r, column=8, value=f'=IF(AND(ISNUMBER(E{r}),ISNUMBER(G{r})),E{r}^2*G{r},"")')
        ws1.cell(row=r, column=9, value=f'=IF(AND(ISNUMBER(F{r}),ISNUMBER(G{r})),F{r}^2*G{r},"")')
        ws1.cell(row=r, column=10, value=f'=IF(AND(ISNUMBER(F{r}),ISNUMBER(G{r})),F{r}*G{r}*1000,"")')
        ws1.cell(row=r, column=11, value="OK (thermal check at 240A)")
        ws1.cell(row=r, column=12, value="240A pack max = 48 mV / 11.52 W (96% of 12W @100°C). Create custom footprint; verify pad mapping; verify <=100°C terminal temp at 240A burst with 4oz Cu + thermal vias")
        for c in range(1, 13):
            ws1.cell(row=r, column=c).fill = ok_fill

# ---------------------------------------------------------
# 3. 1B_Shunt_Decision — CHOSEN OPTION row
# ---------------------------------------------------------
ws1b = wb["1B_Shunt_Decision"]
for r in range(3, ws1b.max_row + 1):
    opt = str(ws1b.cell(row=r, column=1).value or "")
    if "CHOSEN OPTION" in opt:
        ws1b.cell(row=r, column=1, value="Bourns CSS4C-2726T-L200F (0.2 mΩ, 12 W, 4-term)")
        ws1b.cell(row=r, column=2, value=0.0002)
        ws1b.cell(row=r, column=3, value=f'=IF(ISNUMBER(B{r}),B{r}*35.5*1000,"")')
        ws1b.cell(row=r, column=4, value=f'=IF(ISNUMBER(B{r}),B{r}*71*1000,"")')
        ws1b.cell(row=r, column=5, value=f'=IF(ISNUMBER(B{r}),B{r}*160*1000,"")')
        ws1b.cell(row=r, column=6, value=f'=IF(ISNUMBER(B{r}),35.5^2*B{r},"")')
        ws1b.cell(row=r, column=7, value=f'=IF(ISNUMBER(B{r}),71^2*B{r},"")')
        ws1b.cell(row=r, column=8, value=f'=IF(ISNUMBER(B{r}),160^2*B{r},"")')
        ws1b.cell(row=r, column=9, value=f'=IF(ISNUMBER(H{r}),H{r}*1.25,"")')
        ws1b.cell(row=r, column=10, value=f'=IF(ISNUMBER(B{r}),81.92/(B{r}*1000),"")')
        ws1b.cell(row=r, column=11, value="CHOSEN FOR REV 1.3 — test 240A thermal margin in Phase 3/layout (160A=5.12W/32mV; 240A=11.52W/48mV)")
        for c in range(1, 12):
            ws1b.cell(row=r, column=c).fill = ok_fill

# ---------------------------------------------------------
# 4. 3_Network_Model — R_shunt_L and R_shunt_R
# ---------------------------------------------------------
ws3 = wb["3_Network_Model"]
for r in range(3, ws3.max_row + 1):
    sym = str(ws3.cell(row=r, column=3).value or "")
    item = str(ws3.cell(row=r, column=2).value or "")
    if sym in ("R_shunt_L", "R_shunt_R") or item in ("Shunt L", "Shunt R"):
        ws3.cell(row=r, column=4, value=0.0002)
        ws3.cell(row=r, column=6, value="Bourns CSS4C-2726T-L200F (0.2 mΩ, 12 W, locked)")
        for c in range(1, 7):
            ws3.cell(row=r, column=c).fill = ok_fill

# ---------------------------------------------------------
# 5. 4_Issue_Log — ID 2, ID 8, and new OPEN item
# ---------------------------------------------------------
ws4 = wb["4_Issue_Log"]
lr_row = None
for r in range(3, ws4.max_row + 1):
    val_a = str(ws4.cell(row=r, column=1).value or "")
    if "LAYOUT RULES TO LOCK BEFORE PCB" in val_a:
        lr_row = r
        break
    if val_a == "2":
        ws4.cell(row=r, column=6, value="Switched to Bourns CSS4C-2726T-L200F 0.2 mΩ 12 W 4-terminal; WSK2512 0.5 mΩ rejected.")
        ws4.cell(row=r, column=8, value="RESOLVED / CHOSEN")
        for c in range(1, 9):
            ws4.cell(row=r, column=c).fill = ok_fill
    elif val_a == "8":
        ws4.cell(row=r, column=6, value="Resolved: 32 mV @160A, 48 mV @240A; clips 409.6A (0.2 mΩ)")
        ws4.cell(row=r, column=8, value="RESOLVED")
        for c in range(1, 9):
            ws4.cell(row=r, column=c).fill = ok_fill

# Insert new OPEN issue in the blank row right above LAYOUT RULES
if lr_row and lr_row > 3:
    target = lr_row - 1
    new_issue = [
        13,
        "1/3",
        "CSS4C-2726 thermal verification at 240A burst (11.52W = 96% of 12W @100°C) and custom KiCad footprint/pad mapping",
        "Bourns CSS4C-2726 DS + I^2R calc",
        "High",
        "Create custom Bourns 2726 4-term footprint; verify Kelvin pad mapping; verify <=100°C terminal temp at 240A burst with 4oz Cu + thermal vias",
        "Alana",
        "OPEN",
    ]
    for j, val in enumerate(new_issue, 1):
        cell = ws4.cell(row=target, column=j, value=val)
        cell.border = border
        cell.alignment = wrap
        cell.fill = fail_fill

wb.save(path)
print("Updated:", path)
