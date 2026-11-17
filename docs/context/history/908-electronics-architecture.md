# Node 908 (tail): electronics architecture — MCU module, LED driver, power, pins

Dates: 2026-02 → 2026-05 by git (to-do lists and plan Feb 11 – Mar 14; "pre ai commit" Mar 29; schematic started Apr 9; switch matrix Apr 24–25; USB-C and MCU power mode Apr 25; first power circuitry and LED matrix Apr 26; new LED driver May 4; charger IC swapped May 10; power system refactor complete May 16). Chat dates were lost when the chats were moved. Earliest work in the project.
Previous: none (tail). Next: 907.
Chats: A1–A14 in `other/read-notes.md`. Repo docs from the same period: `docs/plan.md`, `docs/proj_mgnmt/to_do.md`, `docs/v1-electronics-notes.md`, `docs/charger-ic-comparison.md`.

## What this work was

Choosing the main electronics for the Slack split BLE keyboard before any schematic existed: which nRF52840 module, how to drive per-key RGBW LEDs, how to power the board from battery and USB-C, and which nRF52840 pins/limits matter.

## Decisions (Jordane's) and why

1. **nRF52840 on a bare module, not a nice!nano.** The first plan (`docs/plan.md`) was a nice!nano with a 5×12 matrix and 10 encoders; the pin budget didn't fit (matrix 17 pins + 20 encoder channels > ~20 GPIOs). A bare module exposes ~40+ GPIOs. Chosen: **Raytac MDBT50Q-1MV2** (ceramic antenna, full certifications, Nordic-recommended). Holyiot 18010 was rejected: FCC-only, no shield, and a known missing-32 kHz-crystal flaw that wrecks BLE sleep current. nRF54L05/10/15 were looked at as successors (same silicon, binned by memory) and not adopted.
   - Considered, not chosen: MCP23017 I²C GPIO expanders for the encoders (the final design wires encoder channels straight to nRF52840 GPIOs).
2. **Two IS31FL3733 LED drivers (one per hand), replacing the IS31FL3741A.** Jordane's constraint: an RGBW LED needs 4 channels, so the driver's channel count and matrix axis must divide by 4 inside and out; the 3741A is 39×9 (groups of 3). IS31FL3733 is 16 CS × 12 SW = 48 RGBW per chip; two chips give 96 for the ≥ 84 needed. 3733+3737 (exactly 84, zero margin) and TI LP5891 (192 RGBW but a new high-speed serial interface and 76-pin part) were considered and not chosen. SYNC between different part numbers is not documented either way by Lumissil; with two identical 3733s it's moot, and firmware-driven PWM doesn't need SYNC anyway.
3. **Power: battery + USB-C, charger with power path, boost to the LED rail, nRF52840 in high-voltage mode (5 V on VDDH).** Boost chosen: **TI TPS61288** (15 A switch, pass-through when Vin ≥ Vout). The LED rail target moved over time: 5.5 V at 2.05 A was the first brief; the schematic sets the boost to 5.00 V. Charger candidates in order of appearance: BQ25188 (WCSP; BQ25186 is the SON-12 non-BGA sibling; `docs/charger-ic-comparison.md` compares BQ25186 vs BQ25185 and works the LED power budget — realistic 1.68 A at 5 mA per channel), BQ25895 (proposed for a 3 A power path), then **MP2721**, which is what the schematic uses (git: "add different charger ic" May 10).
   - Open from this work: TPS61288's EN pin has an internal ~1 MΩ pull-down (default off). If the MCU is downstream of the boost, it can never enable it. Options given: tie EN to VIN, or power the MCU from the charger's SYS rail instead. The committed schematic ties EN to V_IN_TPS and adds a load switch (Q1 AON7423 + SW7, Aug 3).
4. **Three interrupt lines on one pin.** 2× IS31FL3733 INTB + MP2721 INT share one analog-capable nRF52840 pin (P0.02/AIN0 suggested; the sheet uses P0.29/AIN5). Jordane chose a **dual-mode circuit**: a resistor ladder (4.7 k / 10 k / 22 k branches, 10 k top pull-up) read by the SAADC/LPCOMP so the firing chip can be identified, with a solder jumper across each branch resistor so closing them turns it into a plain wired-OR. Both are to be tried on the board. This is on the controller sheet (R62–R65, JP2–JP4).
5. **Encoder channels on the "low frequency I/O only" pins.** Those 21 pins (P0.02, P0.03, P0.09, P0.10, P0.28–P0.31, P1.01–P1.07, P1.10–P1.15) sit near the radio and shouldn't toggle fast; a knob toggles at ~100–200 Hz, so they're fine for encoders, and the QDEC peripheral's debounce covers contact bounce. Keep I²C on the unmarked pins. (The committed sheet uses P0.07–P0.28 for the encoders, mostly not from that list — see the schematic summary.)
6. **I²C pull-ups go to the module's VDD pin** (the REG0 output in HV mode), because GPIO logic-high equals REGOUT0 there, so bus and logic levels track each other.

## Numbers worth keeping

- Switch matrix: 14 columns (driven high) × 6 rows (inputs); 20 encoder channels (8 clickable encoders + 2 scroll encoders).
- nRF52840 worst case at 5 V on VDDH, no power saving: ~38 mA radio+CPU at +8 dBm; ~46 mA peak with all GPIO loads; budget 50 mA continuous for the rail.
- **IEXT limit (HV mode, PS §5.3.8.2):** external draw (all GPIO currents + anything on VDD) ≤ 5 mA when TX > +4 dBm, ≤ 25 mA at ≤ +4 dBm, ≤ 1 mA in System OFF. 20 encoder pull-ups alone are ~5 mA. Remedies: cap TX at +4 dBm in firmware, or run 3.3 V normal-voltage mode, or move pull-ups off VDD.
- LED current (old 3741A numbers, kept for the method): a multiplexed driver's average is peak ÷ scan ratio; the PVCC bulk cap, not the supply, carries the row-on pulses.
- PSELRESET default is 0xFFFFFFFF (P0.18 is plain GPIO on a blank chip). The Adafruit UF2 bootloader's hex writes 0x12 to both PSELRESET registers, making P0.18 nRESET and enabling double-tap DFU; then P0.18 needs a reset button with pull-up and ~100 nF.
- Jordane's own notes from this period (`v1-electronics-notes.md`, `writting/README.md`): the power system took 3–5 iterations and picking passives needed control theory he didn't have; lessons — specify the load first, don't build a power system; wanted indicator lights for charging / full / on / low power; questions he worked through: two oscillators, LDO vs DC/DC, REG0 only in HV mode, simplified USB-C ports.

## Open items carried forward

- TX power cap or rail change for the IEXT limit.
- LED brightness: no sourced mcd thresholds exist; test a real LED behind a sample keycap.
