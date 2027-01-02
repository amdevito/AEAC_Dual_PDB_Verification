# PDB Verification Status — AEAC 2027 Dual PDB

> **Rev 1.3 superseded by Shoh review 28 Dec 2026; Rev 1.4 changes in tracker.**
> Updated baseline: 2 × 6S4P Tenpower 60XG, 24 Ah/pack, 22.2 V nominal → **533 Wh/pack, 1,066 Wh total** (convention changed from 21.6 V / 518.4 Wh to align with proposal).
> Open issues & Shoh review items: `tracker/PDB_Verification_Tracker.xlsx` → `4_Issue_Log` (IDs 13–28) and `1_Component_Audit` (RE-VERIFY/OPEN rows).
> Next: apply Rev 1.4 schematic fixes (polarity, GND bridge, TVS, caps, fuses, ESC pads, Pixhawk 3.3V/I2C ADC), strict ERC 0/0, fresh netlist, then nodal solver.

# AEAC 2027 Dual PDB — Rev 1.3 Verification Status
Date: 2026-12-27
Repo: https://github.com/amdevito/AEAC_Dual_PDB_Verification (Private)
Latest netlist: baseline/AEAC_Dual_PDB_1.3.net (source AEAC_Dual_PDB_1.2.13.net)
Latest commit: 997a106

## Baseline
- Dual 6S4P packs (2× 24 Ah / 518.4 Wh); ~95×80 mm per PDB; 4 ESCs/board
- Hover 59.2 A free-air (29.6 A/side); ~71 A coaxial (~35.5 A/side)
- Max theoretical 160 A/side (4×40 A); pack capability 240 A cont
- Option B: no ideal diodes; off-board 200 A slow-blow per pack; 10 AWG L–R bridge
- PCB target: 4-layer, 4 oz Cu, thermal vias

## Locked in Rev 1.3 Schematic
1. J_BAT_L1/R1: Value QS8-S Anti-Spark (PTK5070), Great Hobbies datasheet; footprint placeholder XT90PW-M pending custom 8 AWG pad
2. F_BAT_L1/R1: 200 A slow-blow off-board; 1206 placeholder pending custom lug/off-board footprint
3. Shunts: Bourns CSS4C-2726T-L200F 0.2 mΩ 12 W 4-term Kelvin; AEAC_PDB:R_Shunt_Bourns_CSS4C-2726_4Term; Force 1/2, Sense 3/4; Kelvin isolated
4. Split buses VBAT_BUS_L / VBAT_BUS_R; J_BRIDGE1 only bridge (2.54 header placeholder pending custom 10 AWG pad)
5. Raw taps J11/J12: XT30PW-M + 5 A slow-blow series fuses
6. ESC outputs J1–J4, J7–J10: XT60PW-M (AMASS_XT60PW-M_1x02_P7.20mm_Horizontal)
7. INA226: U2 Left 0x40 (A1/A0 GND), U4 Right 0x44 (A1 +3.3V, A0 GND)
8. Dividers R1/R3 = 100 kΩ, R2/R4 = 10 kΩ → 2.29 V @ 25.2 V; C_ADC_L1/R1 = 100 nF
9. NTC Option B: NTC to GND; R_TEMP_L1/R1 = 10 kΩ pull-up to +3.3V; nets ADC_TEMP_L/R
10. J_TELEM1 8-pin: 1=+3.3V 2=GND 3=SCL 4=SDA 5=ADC_VOLTAGE_L 6=ADC_VOLTAGE_R 7=ADC_TEMP_L 8=ADC_TEMP_R
11. I²C pull-ups R_I2C_SCL1/SDA1 = 4.7 kΩ to +3.3V
12. 3.3 V rail: J_3V3_IN1 2-pin external 3.3 V input (pin1 +3.3V, pin2 GND) — interim
13. D1 = D_TVS_Bidirectional_28V, Diode_SMD:D_SMC
14. C3–C14 = 10 µF 0805 2012Metric; C15 = 470 µF radial, verified ≥35–50 V low ESR
15. ERC: 0 errors / 0 warnings

## Open Decisions / Blockers
1. 3.3 V source: does Pixhawk 6C I²C port output 3.3 V power (current limit)? If yes → harness feeds J_3V3_IN1.1. If no → external 5 V→3.3 V LDO/BEC off PM02 5 V feeds J_3V3_IN1.1. Do NOT wire J_TELEM1.1 to a Pixhawk ADC/power pin.
2. I²C pull-ups: if Pixhawk 6C has internal pull-ups, mark R_I2C_SCL1/SDA1 DNP; else keep 4.7 kΩ
3. ESC branch fuses F3–F10: include optional 60 A slow-blow branch fuses or remove/DNP. Cannot leave 1206
4. Custom footprints in AEAC_PDB.pretty: PAD_BAT_8AWG (J_BAT_L/R), PAD_FUSE_LUG (F_BAT_L/R), PAD_BRIDGE_10AWG (J_BRIDGE1)
5. BOM PNs pending: D1 TVS (SMC 28–33 V bidir), 10 µF 50 V X7R 0805, C15 470 µF ≥35–50 V low ESR, 5 A slow-blow 1206, 200 A inline fuse, NTC, headers

## Phase 3 Calculations (in progress)
- G v = i nodal solver, R_shunt = 0.0002 Ω; battery R_int, fuse/connector/wire, 10 AWG bridge ~0.8 mΩ
- Cases: 29.6 A/side free-air; 35.5 A/side coaxial; mismatch 0.3 V / 1.0 V; failover 71 A; 160 A/side max; 240 A pack burst
- Checks: drop ≤0.5 V cont / ≤1.0 V peak; shunt 32 mV@160A / 48 mV@240A vs ±81.92 mV (clip 409.6 A); shunt P 5.12 W@160A (43%), 11.52 W@240A (96% burst only; terminal ≈102.8 °C max on 1% derating, ≈140 °C allowed at 160A); 10 AWG bridge drop/ampacity

## PCB Layout Prep
- 4-layer 4 oz Cu; thermal via arrays (4×4 or 5×5, 0.3 mm) under shunts/bridge/connectors; Kelvin differential pair; heavy VBAT pours; isolate I²C/ADC/NTC; 95×80 mm; update PCB from schematic + DRC

## Team Inputs Needed
- Pixhawk 6C I²C 3.3 V output? current limit?
- Pixhawk 6C internal I²C pull-ups?
- Include 60 A ESC branch fuses (yes/no)?
- BOM sourcing assignments

## Rev 2.0 checkpoint (2027-01-02)
- Added J_BRIDGE_GND1 (PGND_L/PGND_R split, AEAC_PDB:PAD_BRIDGE_10AWG).
- Added J_BRIDGE_3V3 (+3V3_L/+3V3_R split, 2.54 mm header).
- Assigned PAD_BRIDGE_10AWG to J_BRIDGE1 and J_BRIDGE_GND1.
- ERC: 0 errors, 0 warnings; netlist: AEAC_Dual_PDB_2.0.net.
