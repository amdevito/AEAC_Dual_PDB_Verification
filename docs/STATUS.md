# AEAC 2027 Dual PDB — Rev 1.3 Verification Status
Date: 2026-12-26
Repo: https://github.com/amdevito/AEAC_Dual_PDB_Verification (Private)
Latest pushed netlist: `baseline/AEAC_Dual_PDB_1.3.net` ← source `AEAC_Dual_PDB_1.2.11.net`
Latest commits: `c0b9f4b` (sync), `86f7cb8` (tracker update)

## Current Baseline
- Dual 6S4P packs (2× 24 Ah / 518.4 Wh), ~95×80 mm per PDB, 4 ESCs per board
- Hover: 59.2 A free-air (29.6 A/side); ~71 A coaxial (~35.5 A/side)
- Max theoretical: 160 A/side (4×40 A); pack capability 240 A cont
- Architecture Option B: no ideal diodes/MOSFETs; direct parallel bus; off-board 200 A slow-blow fuse per pack; 10 AWG Left–Right bridge
- PCB target: 4-layer, 4 oz copper, thermal vias

## Verified in Rev 1.3 Schematic (pushed)
1. `J_BAT_L1/R1` XT90PW-M battery inputs
2. Shunts: Bourns CSS4C-2726T-L200F, 0.2 mΩ, 12 W @100°C, 4-terminal Kelvin; footprint `AEAC_PDB:R_Shunt_Bourns_CSS4C-2726_4Term`
   - Force 1/2, Sense 3/4; Kelvin nets isolated to INA226 Vin+/Vin−
3. Split buses `VBAT_BUS_L` / `VBAT_BUS_R`; `J_BRIDGE1` only bridge
4. Raw taps `J11/J12` XT30PW-M + 5 A slow-blow fuses `J_TAP_FUSE_L1/R1`
5. INA226 addresses: U2 Left 0x40 (A1/A0 GND), U4 Right 0x44 (A1 +3.3V, A0 GND)
6. Dividers R1/R3 = 100 kΩ, R2/R4 = 10 kΩ → 25.2 V max = 2.29 V; C_ADC_L1/R1 = 100 nF
7. NTC Option B: NTC to GND; R_TEMP_L1/R1 = 10 kΩ pull-up to +3.3V; nets ADC_TEMP_L/R
8. `J_TELEM1` 8-pin: 1=+3.3V, 2=GND, 3=SCL, 4=SDA, 5=ADC_VOLTAGE_L, 6=ADC_VOLTAGE_R, 7=ADC_TEMP_L, 8=ADC_TEMP_R
9. I²C pull-ups R_I2C_SCL1/SDA1 = 4.7 kΩ to +3.3V
10. `J_3V3_IN1` 2-pin external 3.3V input added as interim source for +3.3V rail
    - Pin 1 = +3.3V, Pin 2 = GND (confirmed in netlist)
11. ERC: 0 errors / 0 warnings with project footprint library fixed

## Open Decisions / Blockers (team input)
1. **3.3 V source (interim resolved):** Keep `J_3V3_IN1` as external 2-pin 3.3 V input until avionics confirms:
   - Does the Pixhawk 6C I²C connector output 3.3 V power? Current limit?
   - If yes → harness connects that 3.3 V + GND to `J_3V3_IN1`. No regulator needed.
   - If no → feed `J_3V3_IN1` from a tiny external 5 V→3.3 V LDO module off PM02 5 V.
   - Do NOT wire `J_TELEM1.1` to a Pixhawk ADC/power pin.
2. **I²C pull-ups:** Confirm if Pixhawk 6C has internal pull-ups. If yes mark R_I2C_SCL1/SDA1 DNP; if no keep 4.7 kΩ.
3. **ESC outputs J1–J4, J7–J10:** currently 2.54 mm headers → replace with 40–70 A rated connector/solder pads (e.g. XT60PW-M or heavy pads; SQESC 2670 70 A cont).
4. **ESC branch fuses F3–F10:** decide include optional 60 A slow-blow branch fuses or remove/DNP. Cannot use 1206.
5. **TVS D1:** replace SMA with high-surge package (SMC/SMDJ/P600M/DO-218AB), standoff >26–33 V.
6. **J_BRIDGE1:** replace 2.54 mm header with custom 10 AWG pad/stud footprint.
7. **F_BAT_L1/R1:** off-board inline 200 A slow-blow; replace 1206 placeholder with 2-pad high-current lug/off-board marker (do NOT set Exclude from board — KiCad drops it from netlist).
8. **Cap ratings:** C3–C14 = 10 µF ≥50 V X7R; verify C15 = 470 µF ≥35–50 V low ESR/ripple.

## Next Steps (planned tonight / tomorrow)
1. **Replace remaining placeholder footprints in KiCad:**
   - `J1–J4`, `J7–J10` → XT60PW-M (or heavy solder pads)
   - `D1` → SMC high-surge TVS (or DO-218AB/P600M)
   - `J_BRIDGE1` → custom 10 AWG bridge pad footprint
   - `F_BAT_L1/R1` → 2-pad high-current lug / off-board placeholder
   - `C3–C14` value = 10 µF, ≥50 V X7R; verify C15
2. **Final ERC lock:** enable single_global_label + four_way_junction → 0 errors / 0 warnings → export netlist → sync to repo.
3. **Update tracker** (PDB_Verification_Tracker.xlsx): reflect resolved NTC/divider/shunt/telemetry items and remaining placeholder footprints.
4. **Phase 3 linear algebra / thermal (G v = i)** with R_shunt = 0.0002 Ω:
   - Hover 29.6 A/side free-air, 35.5 A/side coaxial
   - Mismatch 0.3 V / 1.0 V cross-current
   - Failover 71 A on one pack/bridge
   - Max 160 A/side, 240 A pack burst
   - Checks: drop ≤0.5 V cont / ≤1.0 V peak; shunt 32 mV @160 A, 48 mV @240 A vs ±81.92 mV (clips 409.6 A); shunt 5.12 W @160 A (43%), 11.52 W @240 A (96% burst, terminal ≈102.8 °C max on derating curve); 10 AWG bridge
5. **PCB layout prep:** 4-layer 4 oz Cu; thermal via arrays under shunts/bridge/XT90/XT60; Kelvin differential pair; heavy VBAT pours; isolate I²C/ADC/NTC; 95×80 mm; update PCB from schematic + DRC/courtyard.

## Pending Team Answers
- Pixhawk 6C I²C connector: any 3.3 V output pin? Current limit?
- Pixhawk 6C I²C bus: internal pull-ups populated?
- ESC branch fuse include/omit (60 A slow-blow)?
- ESC output connector choice: XT60PW-M vs heavy solder pads?
