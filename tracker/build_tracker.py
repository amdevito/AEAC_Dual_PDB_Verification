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

# =========================================================
# TAB 0: 0_Requirements (Consolidated Confirmed Spec)
# =========================================================
ws0 = wb.create_sheet("0_Requirements")
headers0 = ["Category", "Parameter", "Symbol", "Value", "Unit", "Source / Status", "Notes"]
setup_sheet(ws0, "PHASE 0 — CONFIRMED REQUIREMENTS (AEAC 2027 Dual PDB Rev 1.2)", headers0, [16, 34, 18, 34, 10, 22, 42])
reqs = [
    ["Mission", "Competition / Team", "—", "AEAC 2027 Medicine Hat / SpaceZ Aerospace (York)", "—", "Confirmed", "Airframe: 15 kg MTOW heavy-lift X8 coaxial (8 motors/props)"],
    ["Architecture", "Board architecture", "—", "2x identical PDBs (Left/Right), ~95x80 mm each, 4 ESCs/PDB; NO Main PCB; NO onboard regulators or FTS ICs", "—", "Confirmed", "External modules/BECs handle regulation; off-board wiring/comms"],
    ["Propulsion", "Motors", "—", "8x LIGPOWER/T-Motor MN501-S KV300 (~170 g each)", "—", "Confirmed", "Bare motors, external arm-mounted ESCs"],
    ["Propulsion", "Propellers", "—", "8x 22x6.6\" carbon fiber", "—", "Confirmed", "P/D 0.30; rejected 20x6 / 18\""],
    ["Propulsion", "Hover thrust per motor", "—", "1,875 g (50–51% throttle gives 1,824–1,980 g)", "g", "Confirmed", "15,000 g / 8"],
    ["Propulsion", "Motor operating point (test)", "—", "7.40 A/motor, 24.33 V, 180 W/motor, 10.14 g/W, 2859 RPM", "—", "Confirmed", "Free-air test data at 50–51% throttle"],
    ["Propulsion", "Total hover (free-air)", "I_hover_free", "59.2 A total (29.6 A/side)", "A", "Confirmed", "1,440 W total; 14,592 g thrust"],
    ["Propulsion", "Total hover (coaxial est.)", "I_hover_coax", "~71 A total (~35.5 A/side)", "A", "Confirmed", "Assumes ~20% coaxial thrust/interference loss"],
    ["Propulsion", "Max motor current", "I_motor_max", "40 A/motor -> 320 A theoretical system peak", "A", "Confirmed", "Max continuous per motor"],
    ["Propulsion", "ESCs", "—", "8x SEQURE SQESC 2670 (70 A cont, AM32, OPTO/no BEC)", "—", "Confirmed", "Alternatives eval: Hobbywing XRotor 40A OPTO, T-Motor ALPHA 60A 6S"],
    ["Battery", "Cell", "—", "Tenpower INR21700-60XG (6.0 Ah typ/5.9 min, 3.6 V nom, 21.6 Wh, 72 g, 300 Wh/kg, 40 A cont to 2.5V / 60 A w/75°C cutoff)", "—", "Confirmed", ""],
    ["Battery", "Pack configuration", "—", "Two 6S4P packs (Left & Right): 24 cells/pack, 48 total", "—", "Confirmed", "Baseline updated from 6S6P"],
    ["Battery", "Nominal voltage", "V_nom", "22.2 (~21.6 loaded)", "V", "Confirmed", "3.6 V x 6"],
    ["Battery", "Max charge voltage", "V_max", "25.2", "V", "Confirmed", "4.2 V x 6"],
    ["Battery", "Capacity / Energy per pack", "—", "24 Ah, 518.4 Wh (~1.9 kg assembled)", "Ah, Wh", "Confirmed", "Total 48 Ah, 1,036.8 Wh (~3.5–3.8 kg)"],
    ["Battery", "Flight target", "—", "40 min (0.667 h) at 50% throttle; 95% usable; 2.5 V/cell cutoff", "—", "Confirmed", ""],
    ["Battery", "Max pack discharge capability", "I_pack_max", "240 A continuous per pack (4P x 60 A); 160 A (4P x 40 A to 2.5 V)", "A", "Confirmed", "Well above ~35 A/pack hover or ~71 A single-pack carry"],
    ["Protection", "Main pack protection (Option B)", "—", "Remove LM74700 + MOSFETs; direct parallel bus; 150–200 A slow-blow fuses per pack lead; match packs within ~0.05 V/cell", "—", "Recommended / Lock with team", "Allows regen + 50/50 sharing; optional LM74500-Q1 reverse-polarity"],
    ["Protection", "Dual-pack bridge", "—", "10 AWG Left–Right bridge (if retained)", "—", "Confirmed", ""],
    ["Protection", "Per-ESC fuse (optional)", "—", "60 A branch fuse footprint per ESC", "A", "Open decision", "Protection vs weight"],
    ["Connectors", "Battery inputs", "—", "XT90-S anti-spark; 8 AWG pads J_BAT_L, J_BAT_R", "—", "Confirmed / Missing in Rev1.2", "14 AWG to ESCs"],
    ["Distribution", "ESC outputs", "—", "8 pads (4L J1–J4, 4R J7–J10), 10 uF local ceramic + 680 uF bulk at arm ends", "—", "Confirmed", ""],
    ["Distribution", "Raw power taps", "—", "One XT30 tap per PDB (raw 22.2 V) -> Pixhawk PM02 + external 5V/5A BEC for Pi 5/AI HAT (~27 W) + servo BEC if arm", "—", "Confirmed", "Ref designator conflict: spec says J5/J6, Rev1.2 has J5/J6 as battery, J11/J12 as taps"],
    ["Sensing", "Current sensing", "—", "0.5 mOhm 4-terminal Kelvin shunt (WSK2512 per spec) + INA226 each side", "—", "CONFLICT on power rating", "Spec says WSK2512 >=5W, but Vishay datasheet max is 1.0 W @70C! Clips ~164 A at 0.5 mOhm"],
    ["Sensing", "I2C addresses", "—", "Left U2 = 0x40 (A0=GND, A1=GND); Right U4 = 0x44 (A0=GND, A1=3.3V)", "—", "Confirmed", "Verified in Dec 23 netlist"],
    ["Sensing", "Voltage sensing", "—", "100 kOhm / 10 kOhm divider per side -> ADC_VOLTAGE_L/R (25.2V -> 2.29V max)", "—", "Confirmed", "Add 100 nF filter cap"],
    ["Sensing", "Temperature sensing", "—", "J_TEMP_L/R 2-pin NTC headers + 10 kOhm pull-down -> ADC_TEMP_L/R", "—", "Confirmed / Check pull-up vs down", "Rev1.2 netlist had GND on pin1 and no 10k resistor"],
    ["Avionics", "Flight controller / companion", "—", "Pixhawk 6C (ArduPilot; 5V via PM02 POWER1/POWER2); Pi 5 + AI HAT+", "—", "Confirmed", "FTS handled natively by Pixhawk; no SN74LVC244A on PDB"],
    ["PCB/Thermal", "Stackup & copper", "—", "4-layer PCB; 4 oz copper high-current layers (2 oz min if 4oz infeasible)", "—", "Confirmed", ""],
    ["PCB/Thermal", "Thermal management", "—", "4x4 or 5x5 arrays of 0.3 mm thermal vias; heavy VBAT pours; silicone thermal pads + conformal coating; no potting", "—", "Confirmed", "Tier 1 prototype repairability"],
    ["Limits", "Spike / transient voltage", "V_spike", "30–35 V design target", "V", "Lead target", "Caps >=35 V (spec §8), TVS standoff >26–33 V"],
    ["Limits", "Allowed bus voltage drop", "dV_allow", "<= 0.5 V cont / <= 1.0 V peak", "V", "Lead target", "~2–4% of 22.2 V"],
    ["Limits", "Max shunt/fuse temp rise", "T_max", "<= 85 °C surface (dT <= 50–60 °C)", "°C", "Lead target", ""],
    ["Limits", "Pixhawk ADC full-scale", "V_ADC_max", "3.3", "V", "Pixhawk spec", ""],
    ["Limits", "INA226 shunt input range", "V_shunt_max", "81.92", "mV", "TI INA226 DS", "Design target <= 60–70 mV"],
]
for i, row in enumerate(reqs, 3):
    for j, val in enumerate(row, 1): ws0.cell(row=i, column=j, value=val)
style_rows(ws0, 3, 2 + len(reqs), 7)
for r in range(3, 3 + len(reqs)):
    src = str(ws0.cell(row=r, column=6).value)
    if "CONFLICT" in src or "Open" in src or "Missing" in src or "Check" in src:
        for c in range(1, 8): ws0.cell(row=r, column=c).fill = fail_fill
    elif "Lead" in src or "Recommended" in src:
        for c in range(1, 8): ws0.cell(row=r, column=c).fill = tbd_fill
    else:
        for c in range(1, 8): ws0.cell(row=r, column=c).fill = ok_fill

start_cases = 3 + len(reqs) + 2
ws0.merge_cells(start_row=start_cases, start_column=1, end_row=start_cases, end_column=7)
c = ws0.cell(row=start_cases, column=1, value="OPERATING CASES TO SOLVE (Phase 3) — UPDATED FOR 6S4P")
c.font = hdr_font; c.fill = hdr_fill
for j, h in enumerate(["Case", "V_L (V)", "V_R (V)", "Load L (A)", "Load R (A)", "Purpose", "Status"], 1):
    cell = ws0.cell(row=start_cases + 1, column=j, value=h)
    cell.font = hdr_font; cell.fill = hdr_fill; cell.border = border
cases = [
    ["C1a Free-air hover", 22.2, 22.2, 29.6, 29.6, "Balanced sharing, voltage drop (59.2 A total)", "Pending Phase 3"],
    ["C1b Coaxial hover", 22.2, 22.2, 35.5, 35.5, "20% coaxial loss estimate (~71 A total)", "Pending Phase 3"],
    ["C2 Mismatch 0.05V/cell", 22.2, 21.9, 0, 0, "Pack mismatch 0.3 V (spec matching limit)", "Pending Phase 3"],
    ["C3 Mismatch 1.0V pack", 22.2, 21.2, 0, 0, "Worst-case circulating current (no ORing)", "Pending Phase 3"],
    ["C4 Failover (1 dead)", "Open/dead", 22.2, 35.5, "35.5 via bridge", "Single 6S4P carries all 8 ESCs (~71 A coaxial); check bridge/shunt/fuse", "Pending Phase 3"],
    ["C5 Max cont per side", 22.2, 22.2, 160, 160, "4x40 A/motor theoretical max (320 A total); check 150–200 A fuses & shunt clip", "Pending Phase 3"],
]
for i, row in enumerate(cases, start_cases + 2):
    for j, val in enumerate(row, 1): ws0.cell(row=i, column=j, value=val)
style_rows(ws0, start_cases + 2, start_cases + 1 + len(cases), 7)

# =========================================================
# TAB 1: 1_Component_Audit
# =========================================================
ws1 = wb.create_sheet("1_Component_Audit")
headers1 = ["Ref", "Value / Part", "Footprint", "Datasheet Rating / Key Fact", "I_hover_side (A)", "I_peak (A)", "R_eq (Ohm)", "P_hover (W)", "P_peak (W)", "V_shunt_peak (mV)", "Pass/Fail", "Required Action / Notes"]
setup_sheet(ws1, "PHASE 1A — COMPONENT DATASHEET TRUTH & WORST-CASE RATINGS (6S4P Baseline)", headers1, [16, 24, 26, 38, 13, 11, 11, 11, 11, 14, 16, 44])
comps = [
    ["R_Shunt_L1/R1", "0.5 mOhm Vishay WSK2512", "4-term WSK2512", "Datasheet: P70°C = 1.0 W MAX; TCR ±350 ppm/°C. (Spec claimed >=5W — FALSE)", 35.5, 160, 0.0005, None, None, None, "FAIL", "Hover coaxial 35.5A=0.63W; failover 71A=2.52W; 160A=12.8W; 240A=28.8W. INA226 clips at 163.84A. Use high-power shunt or parallel bank (>=15–30W)."],
    ["U2, U4", "INA226", "TSSOP-10 3x3mm P0.5mm", "Vbus 0–36 V; Vsense ±81.92 mV; 16-bit; 2.5 uV LSB", "", "", "", "", "", "", "OK IC", "25.2 V < 36 V OK; 0.5 mOhm clips at 163.84 A. Lower R to 0.25 mOhm if 240A needed."],
    ["F1, F2 (main)", "Main pack slow-blow fuse", "Placeholder 1206", "1206 ~1–3 A INVALID", "", 160, "", "", "", "", "FAIL", "Option B: 150–200 A slow-blow per pack (>=32–58V). Must survive 71A failover cont, coordinate with 10 AWG."],
    ["F3–F10 (ESC)", "Optional 60 A branch fuse", "TBD / custom", "Optional per spec §5", "", 60, "", "", "", "", "OPEN", "Decide include 60A branch fuse (SQESC 2670 70A cont, motor 40A max) vs weight"],
    ["J_BAT_L/R", "Battery input XT90-S + 8 AWG pads", "Missing in Rev1.2!", "XT90-S anti-spark; 8 AWG pads", "", 160, "", "", "", "", "FAIL", "Add J_BAT_L/R footprints to schematic; spec §8 item 2"],
    ["J1–J4, J7–J10", "ESC output pads / 14 AWG", "PinHeader_2.54 (placeholder)", "~3 A max INVALID", "", 40, "", "", "", "", "FAIL", "Replace with XT60/solder pads/studs rated >=40–70A (SQESC 70A cont)"],
    ["J11, J12", "Raw XT30 taps", "PinHeader_2.54", "Raw 22.2V -> PM02 + 5V/5A BEC (~27W) + servo BEC", "", 2, "", "", "", "", "WARN", "Replace with XT30; add 5A slow-blow branch fuse. Ref collision: spec calls taps J5/J6"],
    ["C15", "470 uF bulk", "Radial D10 H12.5 P5", "Voltage/ESR/ripple TBD", "", "", "", "", "", "", "TBD", "Choose >=35 V (spec §8 item 6), low ESR, ripple rated; + 680uF at arm ends"],
    ["D1", "D_TVS", "D_SMA", "SMA TOO SMALL for 160–240A / 6S transients (spec still lists SMA)", "—", "", "", "", "", "", "FAIL", "Replace with high-surge TVS (SMC/SMDJ/P600M/DO-218AB), standoff >26–33 V"],
    ["C3–C14", "10 uF local ceramics", "0805", "Value TBD", "", "", "", "", "", "", "TBD", "Set 10 uF >=35–50 V X7R"],
    ["R1–R4", "100k/10k voltage dividers", "0805", "Spec confirmed 100k / 10k -> 25.2V x 10/110 = 2.29V max", "", "", "", "", "", "", "OK", "Update values from generic R; add 100 nF filter cap"],
    ["J_TEMP_L/R1", "NTC 2-pin + 10k pull-down", "2-pin header", "Spec: 10k pull-down -> ADC_TEMP_L/R", "", "", "", "", "", "", "WARN", "Rev1.2 has GND on pin1, signal pin2 to TP, no 10k resistor; fix schematic"],
    ["LM74700 + MOSFETs", "Rev1.0 ideal diodes (IPT007N06N)", "HSOF-8-1", "Option B recommended: REMOVE (blocks regen, 25.6W loss, uneven pack sharing)", "—", "", "", "", "", "", "REMOVE", "Lock Option B with team; direct parallel bus + 150–200A fuses; optional LM74500-Q1"],
]
for i, row in enumerate(comps, 3):
    for j, val in enumerate(row, 1): ws1.cell(row=i, column=j, value=val)
    if row[0] == "R_Shunt_L1/R1":
        ws1.cell(row=i, column=8, value=f'=IF(AND(ISNUMBER(E{i}),ISNUMBER(G{i})),E{i}^2*G{i},"")')
        ws1.cell(row=i, column=9, value=f'=IF(AND(ISNUMBER(F{i}),ISNUMBER(G{i})),F{i}^2*G{i},"")')
        ws1.cell(row=i, column=10, value=f'=IF(AND(ISNUMBER(F{i}),ISNUMBER(G{i})),F{i}*G{i}*1000,"")')
style_rows(ws1, 3, 2 + len(comps), 12)
for r in range(3, 3 + len(comps)):
    st = str(ws1.cell(row=r, column=11).value)
    fill = fail_fill if ("FAIL" in st or "REMOVE" in st) else (tbd_fill if any(x in st for x in ("TBD","WARN","OPEN")) else (ok_fill if "OK" in st else None))
    if fill:
        for c in range(1, 13): ws1.cell(row=r, column=c).fill = fill

# =========================================================
# TAB 2: 1B_Shunt_Decision (Updated for 6S4P currents)
# =========================================================
ws1b = wb.create_sheet("1B_Shunt_Decision")
headers1b = ["Option", "R_eq (Ohm)", "V_shunt @35.5A coax (mV)", "V_shunt @71A failover (mV)", "V_shunt @160A max (mV)", "P @35.5A (W)", "P @71A (W)", "P @160A (W)", "Rated Power Needed (W)", "INA226 Clip (A)", "Decision"]
setup_sheet(ws1b, "PHASE 1B — SHUNT DECISION FOR 6S4P (Free-air 29.6A/side, Coax 35.5A, Failover 71A, Max 160A)", headers1b, [30, 11, 16, 16, 15, 11, 11, 11, 16, 12, 34])
opts = [
    ["1x WSK2512 0.5 mOhm (spec/current)", 0.0005, "REJECT: 1.0W datasheet max vs 12.8W@160A (spec's >=5W claim is wrong)"],
    ["Parallel 0.5 mOhm bank (e.g. 8–12 shunts)", 0.0005, "Candidate if pad space allows: needs >=16W cont / >=30W pulse total"],
    ["Lower R 0.25 mOhm high-power/bolt-down", 0.00025, "Candidate: 40mV@160A (safe under 81.92mV), 6.4W@160A, clips at 327A"],
    ["Bolt-down 50/75 mV @ 200–300 A (4-term)", "", "Standard PDB option: check INA226 range/divider if output >81.92 mV"],
    ["CHOSEN OPTION (lock with team)", "", "TBD — do not layout until locked"],
]
for i, (name, rval, dec) in enumerate(opts, 3):
    ws1b.cell(row=i, column=1, value=name)
    ws1b.cell(row=i, column=2, value=rval)
    for col, curr in [(3,35.5),(4,71),(5,160)]:
        ws1b.cell(row=i, column=col, value=f'=IF(ISNUMBER(B{i}),B{i}*{curr}*1000,"")')
    for col, curr in [(6,35.5),(7,71),(8,160)]:
        ws1b.cell(row=i, column=col, value=f'=IF(ISNUMBER(B{i}),{curr}^2*B{i},"")')
    ws1b.cell(row=i, column=9, value=f'=IF(ISNUMBER(H{i}),H{i}*1.25,"")')
    ws1b.cell(row=i, column=10, value=f'=IF(ISNUMBER(B{i}),81.92/(B{i}*1000),"")')
    ws1b.cell(row=i, column=11, value=dec)
style_rows(ws1b, 3, 2 + len(opts), 11)
for r in range(3, 3 + len(opts)):
    if "REJECT" in str(ws1b.cell(row=r, column=11).value):
        for c in range(1, 12): ws1b.cell(row=r, column=c).fill = fail_fill
    elif "CHOSEN" in str(ws1b.cell(row=r, column=1).value):
        for c in range(1, 12): ws1b.cell(row=r, column=c).fill = tbd_fill
    else:
        for c in range(1, 12): ws1b.cell(row=r, column=c).fill = ok_fill

# =========================================================
# TAB 3: 2_Netlist_Audit
# =========================================================
ws2 = wb.create_sheet("2_Netlist_Audit")
headers2 = ["Section / Function", "From / Expected", "Component / Connection", "Net Name in KiCad", "Status", "Action Needed"]
setup_sheet(ws2, "PHASE 2 — NETLIST TOPOLOGY AUDIT (Dec 23 Baseline vs Consolidated Spec)", headers2, [24, 26, 30, 24, 12, 46])
net_rows = [
    ["2A Power Path L", "J5.1", "-> F2.1", "Net-(J5-Pin_1)", "OK", "Rewire to J_BAT_L 8AWG pad; rename"],
    ["2A Power Path L", "F2.2", "-> R_Shunt_L1.1 (Force)", "Net-(F2-Pad2)", "OK", "Series fixed Dec 23; replace 1206 fuse with 150–200A fuse"],
    ["2A Power Path L", "R_Shunt_L1.2", "-> Left Bus", "/VBAT_BUS", "WARN", "Split to VBAT_BUS_L + explicit 10 AWG bridge pads"],
    ["2A Kelvin Sense L", "R_Shunt_L1.3", "-> U2.10 (Vin+)", "Net-(U2-Vin+) only", "OK", "Isolated"],
    ["2A Kelvin Sense L", "R_Shunt_L1.4", "-> U2.9 (Vin-)", "Net-(U2-Vin-) only", "OK", "Isolated"],
    ["2A Power Path R", "J6.1", "-> F1.1", "Net-(J6-Pin_1)", "OK", "Rewire to J_BAT_R 8AWG pad; rename"],
    ["2A Power Path R", "F1.2", "-> R_Shunt_R1.1 (Force)", "Net-(F1-Pad2)", "OK", "Replace 1206 fuse with 150–200A fuse"],
    ["2A Power Path R", "R_Shunt_R1.2", "-> Right Bus", "/VBAT_BUS", "WARN", "Split to VBAT_BUS_R + explicit bridge"],
    ["2A Kelvin Sense R", "R_Shunt_R1.3", "-> U4.10 (Vin+)", "Net-(U4-Vin+) only", "OK", "Isolated"],
    ["2A Kelvin Sense R", "R_Shunt_R1.4", "-> U4.9 (Vin-)", "Net-(U4-Vin-) only", "OK", "Isolated"],
    ["2B I2C Address L", "U2 A1/A0 = GND/GND", "0x40", "GND/+3.3V", "OK", "Correct"],
    ["2B I2C Address R", "U4 A1/A0 = +3.3V/GND", "0x44", "+3.3V/GND", "OK", "Correct"],
    ["2B INA226 Vbus", "U2.8 / U4.8", "-> post-shunt bus", "/VBAT_BUS", "OK", "Tie to split L/R bus"],
    ["2B SCL/SDA + 3.3V", "U2.5/.4, U4.5/.4", "No connector, no pull-ups, +3.3V no source", "/SCL, /SDA", "FAIL", "Add patch-bay connector (+3.3V from PM02/BEC, GND, SCL, SDA, ADC_L/R, TEMP_L/R) + 4.7k I2C pull-ups if needed"],
    ["2B ADC Dividers", "R1/R2, R3/R4", "Spec: 100k/10k -> 2.29V max", "ADC_VOLTAGE_L/R", "WARN", "Set values 100k/10k + 100nF filter cap; route to patch bay"],
    ["2B Thermistors", "J_TEMP_L1/R1", "Rev1.2: pin1 GND, pin2 to TP; no 10k pull-down", "J_TEMP_L/R", "FAIL", "Match spec: 10k pull-down + rename nets ADC_TEMP_L/R; route to patch bay"],
    ["2B Dual-Bus Bridge", "10 AWG wire", "L/R buses merged into one /VBAT_BUS", "/VBAT_BUS", "FAIL", "Split VBAT_BUS_L/R + explicit bridge pads/net-tie"],
    ["2B Raw Taps (XT30)", "J11/J12 (spec: J5/J6)", "Direct on VBAT_BUS, unfused; PM02 + 5V/5A BEC", "/VBAT_BUS", "FAIL", "Resolve ref collision; replace with XT30 + 5A slow-blow fuse"],
    ["2B Option B Ideal Diodes", "LM74700/MOSFETs removed", "Spec confirms remove for regen + sharing", "—", "TODO", "Lock Option B; update schematic if any remnants exist"],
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

# =========================================================
# TAB 4: 3_Network_Model
# =========================================================
ws3 = wb.create_sheet("3_Network_Model")
headers3 = ["Section", "Item / Branch / Case", "Symbol / Formula", "Value / Result", "Unit", "Source / Status"]
setup_sheet(ws3, "PHASE 3 — LINEAR ALGEBRA NETWORK MODEL (G v = i) — 6S4P", headers3, [18, 32, 20, 18, 12, 34])
model_rows = [
    ["3A Inputs", "Battery internal resistance L", "R_int_L", "TBD", "Ohm", "Tenpower 60XG 6S4P pack resistance (4P parallel)"],
    ["3A Inputs", "Battery internal resistance R", "R_int_R", "TBD", "Ohm", "Tenpower 60XG 6S4P pack resistance"],
    ["3A Inputs", "Main fuse (150–200A) + connector L", "R_fuse_L", "TBD", "Ohm", "Chosen fuse/XT90-S DS"],
    ["3A Inputs", "Main fuse (150–200A) + connector R", "R_fuse_R", "TBD", "Ohm", "Chosen fuse/XT90-S DS"],
    ["3A Inputs", "Shunt L", "R_shunt_L", "0.0005", "Ohm", "Update per Phase 1B decision"],
    ["3A Inputs", "Shunt R", "R_shunt_R", "0.0005", "Ohm", "Update per Phase 1B decision"],
    ["3A Inputs", "10 AWG bridge wire", "R_bridge", "~0.0008", "Ohm", "Length x 10 AWG resistance"],
    ["3A Inputs", "ESC branch 14 AWG + pad", "R_branch", "TBD", "Ohm", "Estimate per branch"],
    ["3A Inputs", "Raw tap XT30 branch", "R_tap", "TBD", "Ohm", "PM02 + 5V/5A BEC ~2A"],
    ["3B Outputs", "C1a Free-air hover (29.6A/side)", "V_BUS, I_bat, I_bridge", "", "V, A", "Run Python solver"],
    ["3B Outputs", "C1b Coaxial hover (35.5A/side)", "V_BUS, dV_drop", "", "V", "Run Python solver"],
    ["3B Outputs", "C2 Mismatch 0.3V (0.05V/cell)", "I_bridge cross-current", "", "A", "Matching limit per spec"],
    ["3B Outputs", "C3 Mismatch 1.0V pack", "I_bridge cross-current", "", "A", "Worst case without ideal diodes"],
    ["3B Outputs", "C4 Failover (71A on 1 pack)", "I_bridge, P_shunt, V_shunt", "", "A, W, mV", "Check 10 AWG drop & shunt"],
    ["3B Outputs", "C5 Max cont 160A/side", "P_shunt, V_shunt, dV", "", "W, mV, V", "INA226 clip 163.84A at 0.5 mOhm"],
]
for i, row in enumerate(model_rows, 3):
    for j, val in enumerate(row, 1): ws3.cell(row=i, column=j, value=val)
style_rows(ws3, 3, 2 + len(model_rows), 6)
for r in range(3, 3 + len(model_rows)):
    if ws3.cell(row=r, column=4).value in ("TBD", ""):
        for c in range(1, 7): ws3.cell(row=r, column=c).fill = tbd_fill

# =========================================================
# TAB 5: 4_Issue_Log
# =========================================================
ws4 = wb.create_sheet("4_Issue_Log")
headers4 = ["ID", "Phase", "Finding", "Evidence", "Severity", "Required Fix", "Owner", "Status"]
setup_sheet(ws4, "PHASE 4 — MASTER DESIGN REVIEW ISSUE LOG (Consolidated Spec Alignment)", headers4, [6, 8, 38, 24, 12, 42, 14, 18])
issues = [
    [1, "2", "Shunts originally bypassed / sense shorted to force", "Dec 22 netlist", "Critical", "Rewired in series, Kelvin isolated (verified Dec 23 netlist)", "Alana", "FIXED"],
    [2, "1", "Spec claims WSK2512 >=5W, but Vishay datasheet max is 1.0W @70C; 160A=12.8W, 240A=28.8W", "Vishay DS p.1 + consolidated spec §5/§7", "Critical", "Parallel WSK2512 bank or larger bolt-down/high-power shunt; 0.5 mOhm clips INA226 at 163.84A", "Alana + Team", "OPEN"],
    [3, "1", "Placeholders: 1206 fuses, 2.54mm headers, SMA TVS still in Rev1.2 (spec §7 still lists SMA)", "BOM + spec §7", "Critical", "150–200A slow-blow pack fuses; XT90-S + 8AWG pads; XT60/solder ESC pads; high-surge TVS (SMC/SMDJ/etc.)", "Alana", "OPEN"],
    [4, "2", "L/R buses merged into /VBAT_BUS; no explicit 10 AWG bridge pads", "Net 4", "High", "Split VBAT_BUS_L/R + bridge pads/net-tie", "Alana", "OPEN"],
    [5, "2", "No patch connector for SCL/SDA/ADC_VOLTAGE/ADC_TEMP; +3.3V has no physical source (no onboard regs)", "Nets 1,2,3,5,6,8,9", "High", "Add patch bay with +3.3V from PM02/BEC, GND, I2C (+4.7k pull-ups if needed), ADC_VOLTAGE_L/R, ADC_TEMP_L/R", "Alana", "OPEN"],
    [6, "2", "Voltage dividers R1–R4 generic R; spec confirms 100k/10k (2.29V max)", "BOM + spec §5", "High", "Set 100k top / 10k bottom + 100nF filter cap", "Alana", "OPEN"],
    [7, "2", "NTC thermistor wiring mismatch: Rev1.2 pin1 GND/no resistor vs spec 10k pull-down -> ADC_TEMP_L/R", "Nets 7–9 + spec §5", "Medium", "Wire 10k pull-down per NTC divider topology; rename nets ADC_TEMP_L/R", "Alana", "OPEN"],
    [8, "2", "Ref designator collision: spec calls raw XT30 taps J5/J6; Rev1.2 has J5/J6 as batteries, J11/J12 as taps", "Spec §5 vs netlist", "Medium", "Rename battery inputs J_BAT_L/R and taps J_TAP_L/R (or J11/J12); add 8AWG pad footprints", "Alana", "OPEN"],
    [9, "2", "Option B decision (remove LM74700/MOSFETs, direct parallel + 150–200A fuses) listed as open item §8", "Consolidated spec §5/§8", "High", "Formally lock Option B with team; update schematic/spec", "Alana + Team", "OPEN"],
    [10, "2", "Optional 60A per-ESC branch fuse decision open", "Spec §5/§8", "Medium", "Decide include 60A fuse footprint per ESC branch vs weight", "Alana + Team", "OPEN"],
    [11, "2", "Verify R_Shunt pin 3/4 polarity vs Force 1/2 in KiCad editors", "Symbol/Fp editors", "Medium", "Verify discharge current reads positive", "Alana", "VERIFY"],
    [12, "2", "ERC checks single_global_label / four_way_junction disabled", "ERC.json", "Medium", "Enable both; 0 unresolved; export fresh Rev1.3 netlist", "Alana", "OPEN"],
]
for i, row in enumerate(issues, 3):
    for j, val in enumerate(row, 1): ws4.cell(row=i, column=j, value=val)
style_rows(ws4, 3, 2 + len(issues), 8)
for r in range(3, 3 + len(issues)):
    st = ws4.cell(row=r, column=8).value
    fill = ok_fill if "FIXED" in str(st) else (fail_fill if "OPEN" in str(st) else (tbd_fill if "VERIFY" in str(st) else None))
    if fill:
        for c in range(1, 9): ws4.cell(row=r, column=c).fill = fill

out_path = "tracker/PDB_Verification_Tracker.xlsx"
wb.save(out_path)
print("Saved updated tracker:", out_path)
