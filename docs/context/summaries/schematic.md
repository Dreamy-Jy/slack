# Schematic — what's true now

Project "slack" in KiCad; root `slack.kicad_sch` plus sheets power, controller, switch_matrix, led_matrix, matric_controller_1 (sic), matrix_controller_2 (`hardware/v1-electronics/`). PDFs in the repo: `slack_rev_A.0.0.pdf`, `A.0.5`, `A.0.7` (all older than the sheets). Checked 2026-11-05 against the committed files (tip e366ca4) with KiCad 10.0.6's own netlist export and ERC: 406 parts.

Git, in short: schematic started 2026-04-09; power train reworked Apr–May; references renumbered Jun 24; load switch Aug 3; latch symbols Aug 26; review fixes Oct 20; smaller passives and solder jumpers Oct 29–30; USB wiring redrawn Oct 31; latch and connector parts changed Nov 5.

**Pending — node 895.** Two scripts delivered on Nov 5 remove RE5–RE8 with their 28 parts and renumber what is left. They were not in the repo when this was written; the references below are the repo's. The last section says what changes.

## Parts and nets (from the files)

| Block | Part / nets | Notes |
|---|---|---|
| MCU + radio | U1 Raytac MDBT50Q-1MV2 (nRF52840). VDDH on +5V (high-voltage mode); V_REG0 = the module's VDD output, the 3.3 V rail for pull-ups; DCCH unconnected; VBUS pin on V_BUS. All 48 GPIO pins are used | bare module for pin count; certified; ceramic antenna |
| Reset | SW8 (SKQGAKE010, `SW_Push`) between `/MCU/RESET` (P0.18) and DGND; no pull-up, no capacitor | |
| Main switch | SW7 Dailywell 2TED3M6RES slide switch between DGND and R48 1 kΩ → gate of Q1 (AON7423 P-FET) which sits between V_OUT_MP (charger SYS) and V_IN_TPS (boost input); R44 100 kΩ gate pull-up | plain "SW7"/"SW8" are these two; the encoder clicks are RE1/SW7, RE2/SW8 |
| USB-C | J1 GCT USB4105-GF-A-120; ground pins and shield on DGND; R49/R51 5.1 kΩ CC pull-downs; CC1/CC2 also reach the MCU's AIN6/AIN7 through R60/R61 10 kΩ (solder jumpers JP5/JP6 across them, 3.6 V zeners D88/D89 on the MCU side); data through D0 USBLC6-2SC6 and FL1 EXC14CE900U to the nRF and to the charger's D+/D− | **polarity disputed, see issues** |
| Charger / power path | IC2 MPS MP2721GRH: IN from V_BUS (C43 1 µF), PMID C49 + C55 2 × 10 µF, SYS = V_OUT_MP (C40 + C54 2 × 10 µF), BATT to J2 (C50 10 µF), VCC C46 4.7 µF, BST C47 22 nF, L1 1 µH; I²C shared with the LED drivers; ~INT to the interrupt ladder; status LEDs D87 (PG/NTC2) and D90 (STAT/IB) through R53/R52 1 kΩ from VCC; TH1 10 kΩ NTC + R57 10 kΩ on VRNTC | |
| Boost (+5V) | IC1 TI TPS61288LRQQR: EN tied to V_IN_TPS (always on); FB divider R50 22 kΩ / R55 3 kΩ → 5.00 V; COMP R56 15 kΩ + C45 2.2 nF; L2 2.2 µH on the MWSA1005S footprint; input C41 10 µF + C42 0.1 µF; VCC C44 2.2 µF; BST C48 0.1 µF; output C37–C39 3 × 22 µF; tantalums C21/C26 22 µF at the LED drivers | 15 A part, oversized; passes Vin through when Vin ≥ Vout |
| Battery | J2 Amass XT30PW-M on BATT and DGND | cell not chosen; needs about 3 A continuous |
| LED drivers | IC3/IC4 Lumissil IS31FL3733-QFLS4 (chip 1 = left, chip 2 = right); R41/R45 22 kΩ current-set; R42/R43, R46/R47 100 kΩ pull-ups; the two SYNC pins joined directly (JP1 is gone) | 16 × 12 outputs = 48 RGBW LEDs per chip |
| LEDs | Lite-On LTST-FC12WEGBD-5A RGBW: LED1–LED82 (LED n under switch n) plus spares LED511–518 and LED521–527 | slot i of a chip is on current-source line i // 3 + 1, block i % 3; a chip lights its half's keys in key order |
| I²C | one bus: SDA P0.11, SCL P0.12, pull-ups R58/R59 10 kΩ to V_REG0; both 3733s and the MP2721 | |
| Switch matrix | Column1–14, Row1–6; diodes D1–D82 BAS16TS | 58 Cherry ULP keys + 8 encoder clicks + 2 scroll clicks + 14 latches = 82 |
| Encoders | 8 Bourns PEC11S (RE1/SW7, RE2/SW8, RE3/SW21, RE4/SW22, RE5/SW35, RE6/SW36, RE7/SW49, RE8/SW50) + 2 Alps EC10E (RE9, RE10). Each channel: 10 kΩ pull-up to V_REG0, 10 kΩ series, 10 nF to DGND (R1–R40, C1–C20). A/B pins: 1 = P0.07/P0.08, 2 = P0.09/P0.10, 3 = P0.13/P0.14, 4 = P0.15/P0.16, 5 = P0.17/P0.19, 6 = P0.20/P0.21, 7 = P0.22/P0.23, 8 = P0.24/P0.25, 9 = P0.26/P0.27, 10 = P0.05/P0.28 | |
| Latches | XKB SS-3235S-L3 slide latches SW69–73, SW78–82 and ROCPU BTSA-L-S-8 latching buttons SW74–77, all in the matrix. **Value and footprint are the new parts; the symbols are still the old Alps ones** (SSSS820201, SPEF110100) | see issues |
| Interrupts | `/MCU/~{INT}` = P0.29 (AIN5): R65 10 kΩ pull-up; branches R62 4.7 kΩ → charger, R63 10 kΩ → chip 1, R64 22 kΩ → chip 2; solder jumpers JP2/JP3/JP4 short a branch for a plain wired-OR | |
| Programming | J3 3-pin JST-SH: SWDCLK, GND, SWDIO | |
| Scroll clicks | SW62 SKQGAKE010 (left, Column7), SW63 TC-1109-C-E (right, Column8; value still "SW_Push") | FreeCAD models the TC-1109-B-D for SW63 (same pads) |

**Analog-capable pins, all in use:** AIN0–AIN2 (P0.02–P0.04) carry Row3–Row5, AIN3 and AIN4 (P0.05, P0.28) the two channels of encoder 10, AIN5 the interrupt ladder, AIN6 and AIN7 the CC lines.

## Decisions and the reasons (short)

- 5 V on VDDH (high-voltage mode): no separate 3.3 V regulator. Consequences: 1.8 V logic until firmware writes UICR.REGOUT0; external current from the chip is capped (5 mA when transmitting above +4 dBm, 25 mA otherwise); the encoder pull-ups, R58/R59 and R65 all hang on V_REG0.
- Two identical LED drivers: one footprint, one driver, margin.
- One ground net, DGND.
- The MCU sits behind the load switch and boost: SYS → Q1 → V_IN_TPS → TPS61288 → +5V → VDDH. EN is tied to V_IN_TPS, so the boost starts by itself.
- Design load 1.5 A on the 5 V rail (Oct 26). The LED current is set by R41/R45: 38 mA per output at 22 kΩ.
- Loop compensation stays 15 kΩ / 2.2 nF (Oct 24): slower than the datasheet's ideal, with more margin.
- Jumpers are solder jumpers (Oct 30), after headers and then DIP switches.
- Four encoders are enough (Nov 4): RE5–RE8 leave, their LEDs stay (Nov 5).
- Labels between sheets use buses: `Column[1..14]`, `Row[1..6]`, `RotaryEncoder_AChannel[1..10]` and `BChannel[1..10]`, `I2C1{SDA, SCL}`, `USB{D+, D-, CC1, CC2}`.

## Known issues (the full list with sources is `other/before-ordering-checklist.md`)

- **USB data polarity — disputed.** KiCad's netlist has J1's D+ pins (A6, B6) on `/MCU/USB.D-` with the nRF's D− pin 34 and the charger's D− pin 20, and J1's D− pins (A7, B7) on `/MCU/USB.D+` with pins 35 and 21. The two wires cross once between J1 and D0 on the power sheet (since 467f7b8). Jordane called the report a hallucination and parked it; it is not settled.
- **Latch buttons SW74–SW77:** the old symbol's column pins (C1, C2) have no pad on the BTSA-L-S-8 footprint, so on the board each button reaches only its diode. They need a symbol with the BTSA's six pins. Parked by Jordane: "I haven't aligned the symbols and footprints yet".
- **Slide latches:** the old symbol wires the column to the common of one pole and the diode to a throw of the other pole; whether that closes on the SS-3235S-L3 depends on its internal diagram, which has not been checked. Parked with the buttons.
- **Footprint does not match the chosen part:** R41/R45 (0603 part, `R_0201_0603Metric` footprint) and R52/R53 (0402 part, `R_01005_0402Metric` footprint).
- C50 on BATT is 10 µF where the MP2721 datasheet asks for 20 µF or more; the SYS pair only reaches 20 µF on paper.
- Status LEDs run from the charger's VCC pin, which the datasheet says is not for loads.
- Reset line has no pull-up or capacitor. R44 100 kΩ drains about 45 µA while on. No fuse on +5V. No test points.
- L2's description still names the MWSA1004S; the part is the MWSA1005S.
- ERC at e366ca4: 52 items — two names on one net (12, such as BATT/BATTSNS and power symbols beside labels), no-connect flags on connected pins of LED8, LED42 and LED54 (12), dangling hierarchical labels SYNC, I2C_Reset, Shutdown and ~Interrupt on the root sheet (8), "SYNC"/"Sync" look-alike labels (8), power inputs with no driver (6), the J1, D0 and IC2 symbols differ from their libraries (3), IC1's PGND and AGND outputs tied together (2), DCCH unconnected (1). The node-895 scripts leave this count at 52.
- Unverified from the ergogen port: LED pad-5 polarity, EC10E shaft direction, TC-1109 pin pairing. The trackpoint sensors and scroll caps have no symbol (board-only, his choice).
- Never examined: VDDH capacitor placement, power-on sequencing, watchdog, battery reverse-polarity protection.

## After node 895's scripts

- 374 parts. Gone: RE5–RE8, R11, R17–R25, R27–R32, C9–C16, D35, D36, D49, D50. R and C numbers keep their gaps.
- P0.17 and P0.19–P0.25 become free, each with a no-connect flag.
- Switches and diodes 37–48 become 35–46, 51–82 become 47–78: scroll clicks SW58 and SW59, slide latches SW65–69 and SW74–78, buttons SW70–73.
- RE9 and RE10 become RE5 and RE6 on channels 5 (P0.26/P0.27) and 6 (P0.05/P0.28); the buses become `Channel[1..6]`.
- LED n is under switch n again; the four LEDs without a key are LED79–LED82. Chip 1 lights LED1–7, 15–21, 29–34, 41–46, 53–58, 65–71, 79, 80, then its spares; chip 2 lights LED8–14, 22–28, 35–40, 47–52, 59–64, 72–78, 81, 82, then its spares.
- A brightness slider would need an analog pin: move a row or an encoder channel from AIN0–AIN4 to one of the freed pins first.
