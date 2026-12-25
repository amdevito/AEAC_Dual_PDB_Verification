# AEAC 2027 Dual PDB — Rev 1.3 Verification Status
Date: 2026-12-25
Repo: https://github.com/amdevito/AEAC_Dual_PDB_Verification (Private)
Latest netlist: baseline/AEAC_Dual_PDB_1.3.net (source: AEAC_Dual_PDB_1.2.10.net)

## Current Baseline
- Dual 6S4P packs (2× 24 Ah / 518.4 Wh), ~95×80 mm per PDB, 4 ESCs per board
- Hover: 59.2 A free-air (29.6 A/side); ~71 A coaxial (~35.5 A/side)
- Max theoretical: 160 A/side (4×40 A); pack capability 240 A cont
- Architecture Option B: no ideal diodes/MOSFETs; direct parallel bus; off-board 200 A slow-blow fuse per pack; 10 AWG Left–Right bridge
- PCB target: 4-layer, 4 oz copper, thermal vias

## Verified in Rev 1.3 Schematic
1. `J_BAT_L1/R1` XT90PW-M battery inputs
2. Shunts: Bourns CSS4C-2726T-L200F, 0.2 mΩ, 12 W @100°C, 4-terminal Kelvin; footprint `AEAC_PDB:R_Shunt_Bourns_CSS4C-2726_4Term`
   - Force 1/2, Sense 3/4; Kelvin nets isolated to INA226 Vin+/Vin−
3. Split buses `VBAT_BUS_L` / `VBAT_BUS_R`; `J_BRIDGE1` only bridge
4. Raw taps `J11/J12` XT30PW-M + 5 A slow-blow fuses `J_TAP_FUSE_L1/R1`
5. INA226 addresses: U2 Left 0x40 (A1/A0 GND), U4 Right 0x44 (A1 +3.3V, A0 GND)
6. Dividers R1/R3 = 100 kΩ, R2/R4 = 10 kΩ → 25.2 V max = 2.29 V; C_ADC_L1/R1 = 100 nF
7. NTC Option B: NTC to GND; R_TEMP_L1/R1 = 10 kΩ pull-up to +3.3V; nets ADC_TEMP_L/R
8. `J_TELEM1` 8-pin: 1=+3.3V, 2=GND, 3=SCL, 4=SDA, 5=ADC_VOLTAGE_L, 6=ADC_VOLTAGE_R, 7=ADC_TEMP_L, 8=ADC_TEMP_R
9. I²C pull-ups R_I2C_SCL1/R1 = 4.7 kΩ to +3.3V
10. ERC: 0 errors / 0 warnings with project footprint library fixed

## Open Decisions / Blockers
1. **+3.3 V source (High):** Pixhawk 6C provides no 3.3 V power output (only ADC sense). Need small external 3.3 V regulator/BEC feeding J_TELEM1.1 (input from 5 V or VBAT), or confirm another module supplies 3.3 V.
2. **I²C pull-ups:** Confirm if Pixhawk 6C has internal pull-ups; if yes mark R_I2C_SCL1/R1 DNP.
3. **ESC outputs J1–J4, J7–J10:** currently 2.54 mm headers → need 40–70 A connector/solder pads (SQESC 2670 70 A cont).
4. **ESC branch fuses F3–F10:** decide include optional 60 A slow-blow or remove/DNP. Cannot use 1206.
5. **TVS D1:** replace SMA with high-surge package (SMC/SMDJ/P600M/DO-218AB), standoff >26–33 V.
6. **J_BRIDGE1:** replace 2.54 mm header with custom 10 AWG pad/stud.
7. **F_BAT_L1/R1:** off-board inline 200 A slow-blow; replace 1206 placeholder with 2-pad lug/off-board marker.
8. **Cap ratings:** C3–C14 = 10 µF ≥50 V X7R; verify C15 = 470 µF ≥35–50 V low ESR/ripple.
9. **Shunt thermal (Phase 3):** 160 A = 5.12 W (43%); 240 A = 11.52 W (96%, burst only, terminal ≈102.8 °C max). Needs 4 oz copper + thermal vias.
10. **Network analysis (Phase 3):** solve G v = i for 0.2 mΩ shunts: 29.6 A/side, 35.5 A/side, mismatch 0.3 V/1.0 V, 71 A failover, 160 A/side, 240 A burst.

## Next Steps
- Decide 3.3 V regulator source + ESC connectors/branch fuses.
- Replace remaining placeholder footprints.
- Final ERC → fresh netlist → Phase 3 G v = i + plots.
- PCB layout (4-layer 4 oz, Kelvin pair, thermal vias, heavy VBAT pours).
