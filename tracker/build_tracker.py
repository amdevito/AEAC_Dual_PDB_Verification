import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

wb = openpyxl.Workbook()
wb.remove(wb.active)

title_font = Font(name="Calibri", size=14, bold=True, color="FFFFFF")
title_fill = PatternFill(start_color="1F4E78", end_color="1F4E78", fill_type="solid")
hdr_font = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
hdr_fill = PatternFill(start_color="2F5597", end_color="2F5597", fill_type="solid")
tbd_fill = PatternFill(start_color="FFF2CC", end_color="FFF2CC", fill_type="solid")
fail_fill = PatternFill(start_color="FCE4D6", end_color="FCE4D6", fill_type="solid")
ok_fill = PatternFill(start_color="E2EFDA", end_color="E2EFDA", fill_type="solid")
wrap = Alignment(wrap_text=True, vertical="top")
thin = Side(style="thin", color="BFBFBF")
border = Border(left=thin, right=thin, top=thin, bottom=thin)

def setup_sheet(ws, title, headers, widths):
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=len(headers))
    c = ws.cell(row=1, column=1, value=title)
    c.font = title_font; c.fill = title_fill
    c.alignment = Alignment(horizontal="left", vertical="center")
    ws.row_dimensions[1].height = 24
    for idx, h in enumerate(headers, 1):
        cell = ws.cell(row=2, column=idx, value=h)
        cell.font = hdr_font; cell.fill = hdr_fill
        cell.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")
        cell.border = border
        ws.column_dimensions[get_column_letter(idx)].width = widths[idx-1]
    ws.row_dimensions[2].height = 28
    ws.freeze_panes = "A3"

def style_rows(ws, start_row, end_row, num_cols):
    for r in range(start_row, end_row + 1):
        for col in range(1, num_cols + 1):
            cell = ws.cell(row=r, column=col)
            cell.alignment = wrap
            cell.border = border

# 0_Requirements
ws0 = wb.create_sheet("0_Requirements")
headers0 = ["Parameter", "Symbol", "Value", "Unit", "Source / Owner", "Status", "Notes"]
setup_sheet(ws0, "PHASE 0 — REQUIREMENTS & OPERATING CASES (Rev 1.2 Baseline)", headers0, [32, 16, 20, 10, 22, 14, 40])
reqs = [
    ["Battery chemistry / cells", "—", "6S LiPo", "—", "Deck", "Known", "22.2V nominal / 25.2V max"],
    ["Nominal voltage", "V_nom", "22.2", "V", "Deck", "Known", ""],
    ["Max charge voltage", "V_max", "25.2", "V", "6S standard", "Known", ""],
    ["Peak transient / spike voltage", "V_spike", "TBD", "V", "ASK TEAM", "MISSING", "e.g. 30–35 V; needed for TVS/cap rating"],
    ["Total peak current", "I_peak_tot", "160", "A", "Deck", "Known", ""],
    ["Total continuous current", "I_cont_tot", "TBD", "A", "ASK TEAM", "MISSING", "Needed for wire/fuse/shunt sizing"],
    ["Nominal continuous per battery", "I_L, I_R", "TBD", "A", "ASK TEAM", "MISSING", "e.g. 80 A each?"],
    ["Failover requirement", "—", "TBD", "—", "ASK TEAM", "CRITICAL", "Must 1 battery carry all 8 ESCs continuously or transiently?"],
    ["ESC branch continuous current", "I_ESC_cont", "TBD", "A", "ASK TEAM / ESC DS", "MISSING", "Per ESC output"],
    ["ESC branch peak current", "I_ESC_peak", "TBD", "A", "ASK TEAM / ESC DS", "MISSING", "Per ESC output"],
    ["Raw tap loads (Pi BEC + Pixhawk PM02)", "I_tap_L, I_tap_R", "TBD", "A", "ASK TEAM / BEC", "MISSING", "Needed for J11/J12 fuse"],
    ["Allowed bus voltage drop to ESC", "dV_allow", "TBD", "V", "ASK TEAM", "MISSING", "e.g. <2–3% = 0.44–0.66 V"],
    ["Pixhawk ADC full-scale", "V_ADC_max", "3.3", "V", "Pixhawk docs", "Verify", ""],
    ["INA226 shunt input range", "V_shunt_max", "81.92", "mV", "TI INA226 DS", "Known", "±81.92 mV full scale"],
    ["Max allowable shunt/fuse temp rise", "T_max", "TBD", "°C", "ASK TEAM", "MISSING", "e.g. <85–100 °C"],
    ["PCB stackup target", "—", "4-layer, 4 oz Cu", "—", "Deck", "Known", ""],
]
for i, row in enumerate(reqs, 3):
    for j, val in enumerate(row, 1):
        ws0.cell(row=i, column=j, value=val)
style_rows(ws0, 3, 2 + len(reqs), 7)
for r in range(3, 3 + len(reqs)):
    if ws0.cell(row=r, column=6).value in ("MISSING", "CRITICAL"):
        for c in range(1, 8): ws0.cell(row=r, column=c).fill = tbd_fill

start_cases = 3 + len(reqs) + 2
ws0.merge_cells(start_row=start_cases, start_column=1, end_row=start_cases, end_column=7)
c = ws0.cell(row=start_cases, column=1, value="OPERATING CASES TO SOLVE (Phase 3)")
c.font = hdr_font; c.fill = hdr_fill
for j, h in enumerate(["Case", "V_L (V)", "V_R (V)", "Load L (A)", "Load R (A)", "Purpose", "Status"], 1):
    cell = ws0.cell(row=start_cases + 1, column=j, value=h)
    cell.font = hdr_font; cell.fill = hdr_fill; cell.border = border
cases = [
    ["C1 Nominal", 22.2, 22.2, 80, 80, "Balanced sharing, voltage drop", "Pending Phase 2/3"],
    ["C2 Mismatch 0.1 V", 22.2, 22.1, 0, 0, "Cross-current through bridge/shunts", "Pending Phase 2/3"],
    ["C3 Mismatch 1.0 V", 22.2, 21.2, 0, 0, "Worst-case circulating current (no ORing)", "Pending Phase 2/3"],
    ["C4 Failover (1 dead)", "Open/dead", 22.2, 80, "80 via bridge", "160 A through single shunt/fuse/bridge", "Pending Phase 2/3"],
    ["C5 Peak throttle punch", 22.2, 22.2, 80, 80, "Peak drop, shunt voltage margin", "Pending Phase 2/3"],
]
for i, row in enumerate(cases, start_cases + 2):
    for j, val in enumerate(row, 1): ws0.cell(row=i, column=j, value=val)
style_rows(ws0, start_cases + 2, start_cases + 1 + len(cases), 7)

# 1_Component_Audit
ws1 = wb.create_sheet("1_Component_Audit")
headers1 = ["Ref", "Value / Part", "Footprint", "Datasheet Rating / Key Fact", "I_cont (A)", "I_peak (A)", "R_eq (Ohm)", "P_cont (W)", "P_peak (W)", "V_shunt_peak (mV)", "Pass/Fail", "Required Action / Notes"]
setup_sheet(ws1, "PHASE 1A — COMPONENT DATASHEET TRUTH & WORST-CASE RATINGS", headers1, [16, 24, 26, 36, 10, 10, 12, 11, 11, 14, 16, 42])
comps = [
    ["R_Shunt_L1/R1", "0.5 mΩ Vishay WSK2512", "4-term WSK2512", "P70°C = 1.0 W; TCR ±350 ppm/°C", 80, 160, 0.0005, None, None, None, "FAIL", "1.0 W vs 3.2/12.8 W; 80 mV near ±81.92 mV. See 1B."],
    ["U2, U4", "INA226", "TSSOP-10 3x3mm P0.5mm", "Vbus 0–36 V; Vsense ±81.92 mV; 16-bit; 2.5 µV LSB", "", "", "", "", "", "", "OK IC", "25.2 V < 36 V OK; recheck Vsense after shunt change"],
    ["F1, F2", "Main battery fuse", "Fuse_1206 (placeholder)", "1206 ~1–3 A — INVALID", "", "", "", "", "", "", "FAIL", "Needs >=6S, slow-blow, high current; custom footprint"],
    ["F3–F10", "ESC branch fuses", "Fuse_1206 (placeholder)", "1206 INVALID", "", "", "", "", "", "", "FAIL", "Replace once ESC branch current known; slow-blow"],
    ["J5, J6", "Battery connectors", "PinHeader_2.54 (placeholder)", "~3 A max — INVALID", "", "", "", "", "", "", "FAIL", "Replace with XT90 / AS150 / stud / solder pads"],
    ["J1–J4, J7–J10", "ESC connectors", "PinHeader_2.54 (placeholder)", "~3 A max — INVALID", "", "", "", "", "", "", "FAIL", "Replace with XT60/XT30/solder pads rated for ESC current"],
    ["J11, J12", "Raw taps", "PinHeader_2.54", "Unfused; ~3 A", "", "", "", "", "", "", "WARN", "Replace + add branch fuses for Pi BEC/Pixhawk"],
    ["C15", "470 µF", "Radial D10 H12.5 P5", "Voltage/ESR/ripple TBD", "", "", "", "", "", "", "TBD", "Choose >=35–50 V, low ESR, ripple rated"],
    ["D1", "D_TVS", "D_SMA", "SMA too small for 160 A / 6S transients", "", "", "", "", "", "", "FAIL", "High-surge TVS (SMC/SMDJ/P600M/etc.), standoff >26–35 V"],
    ["C3–C14", "C (10x)", "0805", "Value TBD", "", "", "", "", "", "", "TBD", "Set 10 µF >=50 V X7R"],
    ["R1–R4", "R (2 dividers)", "0805", "Value TBD", "", "", "", "", "", "", "TBD", "25.2 V -> <=3.3 V: e.g. 68 kΩ top / 10 kΩ bottom"],
    ["J_TEMP_L/R1", "Thermistor headers", "2-pin header", "Signal + GND only", "", "", "", "", "", "", "TBD", "Verify Pixhawk pull-up or add 10 kΩ to 3.3 V"],
]
for i, row in enumerate(comps, 3):
    for j, val in enumerate(row, 1): ws1.cell(row=i, column=j, value=val)
    if row[0] == "R_Shunt_L1/R1":
        ws1.cell(row=i, column=8, value=f'=IF(AND(ISNUMBER(E{i}),ISNUMBER(G{i})),E{i}^2*G{i},"")')
        ws1.cell(row=i, column=9, value=f'=IF(AND(ISNUMBER(F{i}),ISNUMBER(G{i})),F{i}^2*G{i},"")')
        ws1.cell(row=i, column=10, value=f'=IF(AND(ISNUMBER(F{i}),ISNUMBER(G{i})),F{i}*G{i}*1000,"")')
style_rows(ws1, 3, 2 + len(comps), 12)
for r in range(3, 3 + len(comps)):
    st = ws1.cell(row=r, column=11).value
    fill = fail_fill if st == "FAIL" else (tbd_fill if st in ("TBD", "WARN") else (ok_fill if st in ("OK", "OK IC") else None))
    if fill:
        for c in range(1, 13): ws1.cell(row=r, column=c).fill = fill

# 1B_Shunt_Decision
ws1b = wb.create_sheet("1B_Shunt_Decision")
headers1b = ["Option", "R_eq (Ohm)", "V_shunt @80A (mV)", "V_shunt @160A (mV)", "P @80A (W)", "P @160A (W)", "Rated Power Needed (W)", "INA226 Margin", "Decision"]
setup_sheet(ws1b, "PHASE 1B — SHUNT DESIGN DECISION (P = I^2R, V = IR)", headers1b, [30, 12, 16, 16, 12, 12, 18, 22, 30])
opts = [
    ["1x WSK2512 (current)", 0.0005, "Reject (1W part)"],
    ["6x 3mΩ WSK2512 parallel", 0.0005, "Reject (1W each vs 2.13W)"],
    ["Lower R (0.25 mΩ) + big/parallel", 0.00025, "Candidate (needs >6.4W rating)"],
    ["Bolt-down 50/75mV @200A", "", "Standard PDB option (per DS)"],
    ["CHOSEN OPTION (team decision)", "", "TBD WITH TEAM"],
]
for i, (name, rval, dec) in enumerate(opts, 3):
    ws1b.cell(row=i, column=1, value=name)
    ws1b.cell(row=i, column=2, value=rval)
    ws1b.cell(row=i, column=3, value=f'=IF(ISNUMBER(B{i}),B{i}*80*1000,"")')
    ws1b.cell(row=i, column=4, value=f'=IF(ISNUMBER(B{i}),B{i}*160*1000,"")')
    ws1b.cell(row=i, column=5, value=f'=IF(ISNUMBER(B{i}),80^2*B{i},"")')
    ws1b.cell(row=i, column=6, value=f'=IF(ISNUMBER(B{i}),160^2*B{i},"")')
    ws1b.cell(row=i, column=7, value=f'=IF(ISNUMBER(F{i}),F{i}*1.25,"")')
    ws1b.cell(row=i, column=8, value=f'=IF(ISNUMBER(D{i}),IF(D{i}>81.92,"EXCEEDS LIMIT","OK"),"")')
    ws1b.cell(row=i, column=9, value=dec)
style_rows(ws1b, 3, 2 + len(opts), 9)
for r in range(3, 3 + len(opts)):
    if "Reject" in str(ws1b.cell(row=r, column=9).value):
        for c in range(1, 10): ws1b.cell(row=r, column=c).fill = fail_fill
    elif "CHOSEN" in str(ws1b.cell(row=r, column=1).value):
        for c in range(1, 10): ws1b.cell(row=r, column=c).fill = tbd_fill

# 2_Netlist_Audit
ws2 = wb.create_sheet("2_Netlist_Audit")
headers2 = ["Section / Function", "From / Expected", "Component / Connection", "Net Name in KiCad", "Status", "Action Needed"]
setup_sheet(ws2, "PHASE 2 — NETLIST TOPOLOGY AUDIT (Dec 23 Baseline)", headers2, [26, 24, 28, 24, 12, 44])
net_rows = [
    ["2A Power Path L", "J5.1", "-> F2.1", "Net-(J5-Pin_1)", "OK", "Battery input L"],
    ["2A Power Path L", "F2.2", "-> R_Shunt_L1.1 (Force)", "Net-(F2-Pad2)", "OK", "Series fixed Dec 23"],
    ["2A Power Path L", "R_Shunt_L1.2 (Force)", "-> Left Bus", "/VBAT_BUS", "WARN", "Split to VBAT_BUS_L + explicit bridge"],
    ["2A Kelvin Sense L", "R_Shunt_L1.3", "-> U2.10 (Vin+)", "Net-(U2-Vin+) only", "OK", "Isolated"],
    ["2A Kelvin Sense L", "R_Shunt_L1.4", "-> U2.9 (Vin-)", "Net-(U2-Vin-) only", "OK", "Isolated"],
    ["2A Power Path R", "J6.1", "-> F1.1", "Net-(J6-Pin_1)", "OK", "Battery input R"],
    ["2A Power Path R", "F1.2", "-> R_Shunt_R1.1 (Force)", "Net-(F1-Pad2)", "OK", "Series fixed Dec 23"],
    ["2A Power Path R", "R_Shunt_R1.2", "-> Right Bus", "/VBAT_BUS", "WARN", "Split to VBAT_BUS_R + explicit bridge"],
    ["2A Kelvin Sense R", "R_Shunt_R1.3", "-> U4.10 (Vin+)", "Net-(U4-Vin+) only", "OK", "Isolated"],
    ["2A Kelvin Sense R", "R_Shunt_R1.4", "-> U4.9 (Vin-)", "Net-(U4-Vin-) only", "OK", "Isolated"],
    ["2B I2C Address L", "U2 A1/A0 = GND/GND", "0x40", "GND/+3.3V", "OK", "Correct"],
    ["2B I2C Address R", "U4 A1/A0 = +3.3V/GND", "0x44", "+3.3V/GND", "OK", "Correct"],
    ["2B INA226 Vbus", "U2.8 / U4.8", "-> post-shunt bus", "/VBAT_BUS", "OK", "Tie to split L/R bus"],
    ["2B SCL/SDA", "U2.5/.4, U4.5/.4", "No connector, no pull-ups", "/SCL, /SDA", "FAIL", "Add patch header + 4.7k pull-ups if needed"],
    ["2B ADC Dividers", "R1/R2, R3/R4", "Values = R (generic)", "ADC_VOLTAGE_L/R", "WARN", "Set 68k/10k + 100nF cap; route to patch bay"],
    ["2B Thermistors", "J_TEMP_L1/R1", "Signal + GND only", "J_TEMP_L/R", "WARN", "Verify Pixhawk pull-up or add 10k to 3.3V"],
    ["2B Dual-Bus Bridge", "10 AWG wire", "L/R merged into one net", "/VBAT_BUS", "FAIL", "Split VBAT_BUS_L/R + bridge pads/net-tie"],
    ["2B Raw Taps J11/J12", "Pi BEC / Pixhawk PM02", "Direct on VBAT_BUS, unfused", "/VBAT_BUS", "FAIL", "Add branch fuses + rated connector"],
    ["2C ERC Sign-off", "Library links", "0 warnings", "ERC.json", "OK", "Fixed"],
    ["2C ERC Sign-off", "single_global_label/four_way", "Enable + run", "ERC.json", "TODO", "Enable both; 0 unresolved errors"],
    ["2C Shunt Pin Mapping", "R_Shunt pins 3/4 vs WSK2512 pads", "Verify in editors", "—", "TODO", "Pin 3 near Force 1, Pin 4 near Force 2"],
    ["2C Fresh Netlist", "After Rev 1.3 fixes", "Export + timestamp", "—", "TODO", "Record timestamp"],
]
for i, row in enumerate(net_rows, 3):
    for j, val in enumerate(row, 1): ws2.cell(row=i, column=j, value=val)
style_rows(ws2, 3, 2 + len(net_rows), 6)
for r in range(3, 3 + len(net_rows)):
    st = ws2.cell(row=r, column=5).value
    fill = fail_fill if st == "FAIL" else (tbd_fill if st in ("WARN", "TODO") else (ok_fill if st == "OK" else None))
    if fill:
        for c in range(1, 7): ws2.cell(row=r, column=c).fill = fill

# 3_Network_Model
ws3 = wb.create_sheet("3_Network_Model")
headers3 = ["Section", "Item / Branch / Case", "Symbol / Formula", "Value / Result", "Unit", "Source / Status"]
setup_sheet(ws3, "PHASE 3 — LINEAR ALGEBRA NETWORK MODEL (G v = i)", headers3, [18, 30, 20, 18, 12, 34])
model_rows = [
    ["3A Inputs", "Battery internal resistance L", "R_int_L", "TBD", "Ohm", "Pack C-rating / datasheet"],
    ["3A Inputs", "Battery internal resistance R", "R_int_R", "TBD", "Ohm", "Pack C-rating / datasheet"],
    ["3A Inputs", "Main fuse + connector L", "R_fuse_L", "TBD", "Ohm", "Chosen fuse/connector DS"],
    ["3A Inputs", "Main fuse + connector R", "R_fuse_R", "TBD", "Ohm", "Chosen fuse/connector DS"],
    ["3A Inputs", "Shunt L", "R_shunt_L", "0.0005", "Ohm", "Update per Phase 1B"],
    ["3A Inputs", "Shunt R", "R_shunt_R", "0.0005", "Ohm", "Update per Phase 1B"],
    ["3A Inputs", "10 AWG bridge wire", "R_bridge", "~0.0008", "Ohm", "Length x wire Ω/m"],
    ["3A Inputs", "ESC branch trace/connector", "R_branch", "TBD", "Ohm", "PCB/IPC estimate"],
    ["3A Inputs", "Raw tap branch", "R_tap", "TBD", "Ohm", "Connector/wire estimate"],
    ["3B Outputs", "C1 Nominal — V_BUS_L", "V_BUS_L", "", "V", "Run Python solver"],
    ["3B Outputs", "C1 Nominal — I_bat_L / I_bat_R", "I_bat_L/R", "", "A", ""],
    ["3B Outputs", "C1 Nominal — I_bridge", "I_bridge", "", "A", ""],
    ["3B Outputs", "C1 Nominal — Shunt P / V_shunt", "P_shunt, V_shunt", "", "W, mV", ""],
    ["3B Outputs", "C2 Mismatch 0.1V — I_bridge", "I_bridge", "", "A", ""],
    ["3B Outputs", "C3 Mismatch 1.0V — I_bridge", "I_bridge", "", "A", ""],
    ["3B Outputs", "C4 Failover 160A — P / V shunt", "P_shunt, V_shunt", "", "W, mV", "Check vs ±81.92 mV"],
    ["3B Outputs", "C5 Peak throttle — max dV drop", "dV_drop", "", "V", "Compare vs dV_allow"],
]
for i, row in enumerate(model_rows, 3):
    for j, val in enumerate(row, 1): ws3.cell(row=i, column=j, value=val)
style_rows(ws3, 3, 2 + len(model_rows), 6)
for r in range(3, 3 + len(model_rows)):
    if ws3.cell(row=r, column=4).value in ("TBD", ""):
        for c in range(1, 7): ws3.cell(row=r, column=c).fill = tbd_fill

# 4_Issue_Log
ws4 = wb.create_sheet("4_Issue_Log")
headers4 = ["ID", "Phase", "Finding", "Evidence", "Severity", "Required Fix", "Owner", "Status"]
setup_sheet(ws4, "PHASE 4 — MASTER DESIGN REVIEW ISSUE LOG", headers4, [6, 8, 34, 22, 12, 38, 14, 18])
issues = [
    [1, "2", "Shunts originally bypassed / sense shorted to force", "Dec 22 netlist", "Critical", "Rewired in series, Kelvin isolated", "Alana", "FIXED (Dec 23)"],
    [2, "1", "WSK2512 1.0 W vs 3.2 W @80A / 12.8 W @160A", "WSK2512 DS + I^2R", "Critical", "Choose high-current bolt-down, parallel bank, or lower R (1B)", "Alana + Team", "OPEN"],
    [3, "1", "1206 fuses, 2.54mm headers, SMA TVS placeholders", "BOM", "Critical", "Replace with rated parts + custom footprints", "Alana + Team", "OPEN"],
    [4, "2", "L/R buses merged; no physical 10 AWG bridge pads", "Net 4 /VBAT_BUS", "High", "Split VBAT_BUS_L/R + bridge pads/net-tie", "Alana", "OPEN"],
    [5, "2", "I2C SCL/SDA no connector to Pixhawk, no pull-ups", "Nets 2,3", "High", "Add patch header + 4.7k pull-ups to 3.3V if needed", "Alana", "OPEN"],
    [6, "2", "R1–R4, C3–C14 values generic R / C", "Netlist/BOM", "High", "Set divider 68k/10k + 10uF 50V X7R decoupling", "Alana", "OPEN"],
    [7, "2", "Raw taps J11/J12 unfused; thermistor pull-up?", "Nets 4,7–9", "Medium", "Add branch fuse (e.g. 5A slow-blow); verify/add 10k pull-up", "Alana", "OPEN"],
    [8, "1/3", "160 A x 0.5 mOhm = 80 mV near ±81.92 mV", "INA226 DS", "Medium", "Recheck margin after shunt decision", "Alana", "OPEN"],
    [9, "2", "Verify R_Shunt pin 3/4 polarity vs Force 1/2", "Symbol/Fp editors", "Medium", "Verify discharge current reads positive", "Alana", "VERIFY"],
]
for i, row in enumerate(issues, 3):
    for j, val in enumerate(row, 1): ws4.cell(row=i, column=j, value=val)
style_rows(ws4, 3, 2 + len(issues), 8)
for r in range(3, 3 + len(issues)):
    st = ws4.cell(row=r, column=8).value
    fill = ok_fill if "FIXED" in str(st) else (fail_fill if "OPEN" in str(st) else (tbd_fill if "VERIFY" in str(st) else None))
    if fill:
        for c in range(1, 9): ws4.cell(row=r, column=c).fill = fill

lr_start = 3 + len(issues) + 2
ws4.merge_cells(start_row=lr_start, start_column=1, end_row=lr_start, end_column=8)
c = ws4.cell(row=lr_start, column=1, value="LAYOUT RULES TO LOCK BEFORE PCB")
c.font = hdr_font; c.fill = hdr_fill
layout_rules = [
    "4-layer stackup, 4 oz copper",
    "Kelvin sense differential traces from inner shunt pads to INA226 Vin+/Vin-, isolated from high-current copper",
    "High-current copper pours/busbars sized via IPC-2221 for Phase 3 currents & temp rise",
    "Thermal via arrays at shunt, fuse, and connector pads",
    "Minimize high-current loop areas (battery -> fuse -> shunt -> bus -> ESC caps)",
    "Keep I2C, PWM, ADC, thermistor traces away from switching loops; clear ground return bridge between L/R boards",
]
for i, rule in enumerate(layout_rules, lr_start + 1):
    ws4.cell(row=i, column=1, value="[ ]")
    ws4.cell(row=i, column=2, value=rule)
    ws4.merge_cells(start_row=i, start_column=2, end_row=i, end_column=8)
    ws4.cell(row=i, column=1).border = border
    ws4.cell(row=i, column=2).border = border
    ws4.cell(row=i, column=2).alignment = wrap

out_path = "tracker/PDB_Verification_Tracker.xlsx"
wb.save(out_path)
print("Saved:", out_path)
