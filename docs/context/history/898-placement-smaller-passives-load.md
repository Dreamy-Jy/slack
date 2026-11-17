# Node 898: placing the power train and LED drivers, smaller passives, the load number

Dates: 2026-10-25 → 2026-10-30 (git: eb64a01 "PCB Layout Automations & Outcomes" committed Oct 29, 7f05fb8 "complete draft placements", dfaea6a "power system analysis script" and d8a3096 "updating power system before routing" committed Oct 30).
Previous: 899. Next: 897.
Chats: E2 "Keyboard power system layout" (Oct 25–26), E3 "Keyboard electrical load" (Oct 26, Oct 30), E4 "PCB passive sizing tradeoffs" turns 2–39 (Oct 26–30). Jordane's messages read in full, Claude's replies in part (see `other/read-notes.md`).
Closed. Written 2026-11-05 as a backfill.

## What this work was

Getting every part onto the board before routing — the power train, both LED drivers, the encoder filters, the MCU's support parts, the LED + diode pairs of the non-Cherry keys, the spare LEDs — and shrinking passives where it costs nothing.

## Decisions (Jordane's) and why

1. **Deadline and budget (Oct 26).** "I need to have it in hand and programmed by December." JLCPCB basic parts only; make parts smaller only inside that catalogue. He does not yet derate ceramic capacitors himself, so every size change came with the reason.
2. **Design load: 1.5 A on the 5 V rail (Oct 26).** The sum is about 1.3 A (both LED drivers full white 1.22 A, MCU 50 mA, pull-ups 7.6 mA, housekeeping 15 mA); 1.5 A adds margin for the spare LEDs and tolerances. Battery side at about 90 % efficiency: 2.0 A at 4.2 V, 2.3 A at 3.7 V, 2.8 A at 3.0 V. Typical use about 0.1 A.
3. **First power placement (Oct 25–27): one slanted line on the back, upper left** — USB-C → MP2721 → AON7423 → TPS61288, each chip with its parts huddled round it, following the key slant. `ai_power_lc_layout.py` did it from his outlines on User.3, and also turned LED controller 1's group to the key slant (IC3 at (72.23, 141.81), 80°) and placed controller 2 as its mirror (IC4 at (367.87, 142.41), 100°). "it worked". **The power part of this was replaced by the centre placement in node 896; the LED controllers are still here.**
4. **Four layers with a ground plane and a power plane** (stated Oct 27; set up in node 897).
5. **Smaller passives, at his request.** In the repo now: R50 and R56 0402, R55 0603, C45 0603 X7R 0603B222K500NT ("I changed C45 to 0603B222K500NT, which is X7R" — fine on COMP, which sits near 1 V), C44 0603 2.2 µF 16 V, C47 0402 22 nF, R52/R53 1 kΩ, R58/R59 0402. Not done: C44 as a 0402 6.3 V part (the TPS61288's VCC pin sits at about 4.8 V and needs more than 1 µF of real capacitance; that part keeps an estimated 0.5–0.7 µF); a smaller L2 (TI wants the inductor to saturate above the chip's fixed 15 A switch limit, which means about 10 × 10 mm at 2.2 µH — swapping the boost chip was offered and not taken). The bulk capacitors stay 25 V 0805 parts.
6. **Jumpers → solder jumpers (Oct 30).** "The issue is that the switches I'm using are too large." Nothing smaller exists in JLC's basic catalogue (the usual small slide switch, MSK12C02, is an Extended part). JP2–JP6 are `SolderJumper-2_P1.3mm_Open_RoundedPad1.0x1.5mm`; JP1 is gone and the two LED drivers' SYNC pins are joined directly (7f05fb8). The DSIC01LSGET library and its model remain in the repo unused.
7. **Encoder filters (Oct 29):** one clean pattern per encoder type, applied in each encoder's own frame so the parts follow its angle (`ai_encoder_filters.py`, from his two hand-placed examples).
8. **MCU area and LED + diode pairs (Oct 30, `ai_mcu_and_led_patterns.py`):** every non-Cherry key gets the Cherry pair — LED, then the diode 2.45 mm along the LED's +x, turned 90°. The scroll wheels' pairs are placed from FreeCAD and stay as FreeCAD put them (2.7 mm apart): he had the script's first version undone there.
9. **Diodes on the outer side (Oct 30, `ai_diode_side_and_centre_leds.py`).** His two sentences pointed opposite ways; asked, he chose diodes outboard: on the left half the diode is left of its LED, on the right half right of it. 36 pairs changed on the left. He then had the right scroll wheel's pair swapped too, and the two scroll-encoder filter clusters centred on the encoder body.
10. **Spare LEDs:** two columns of seven, mirror images about the centre line (x 218.317 and 224.58, rows every 4.3 mm from y 139.8).

Claude's recommendations he did not object to (not his decisions): keep In2 as one unbroken ground plane with no split pours; do not shrink the bulk capacitors.

## Facts worth keeping

- **IS31FL3733 current:** each output gives 840 / R_EXT × GCC / 256 mA (38 mA at 22 kΩ). The chip scans 12 rows one at a time with 16 outputs on, so its supply current is 16 × that, all the time; multiplexing lowers each LED's average (38 / 12 ≈ 3.2 mA per die), not the supply's.
- **LED limits (LTST-FC12WEGBD-5A):** 75 mA peak for white/green/blue, 40 mA for red at 1/10 duty. 38 mA at 1/12 duty is inside, with red at the edge.
- **MP2721 input limit:** REG01h IIN_LIM defaults to 500 mA and is updated by the chip's own D+/D− detection (data port or unknown 500 mA, charging port 1.5 A, wall charger 2 A). The chip does not read the CC lines, so a USB-C charger with no D+/D− signalling stays at 500 mA until firmware reads CC (through R60/R61) and writes the register. Above the limit the charge current drops to zero first, then the battery makes up the rest.
- **EC10E footprint:** its origin is pin A1; the body's centre line is 2.5 mm away through pin B1. The two scroll encoders are turned copies of each other, not mirror images.
- **The scroll wheels' pair gap is 2.7 mm**, the one pair not at the Cherry 2.45 mm. Changing it is a FreeCAD change, then push and transfer.
- **FreeCAD still has the right scroll wheel's LED and diode the old way round.** After the next push from FreeCAD, flip the pair there first or re-run `ai_diode_side_and_centre_leds.py`.
- **How he wants calculations shown (Oct 26):** values with their units, formulas in LaTeX, each formula next to its worked numbers.
- **Idea, not built (Oct 25):** an "effective capacitance checker" that reads the datasheets' minimum capacitances and checks the chosen capacitors under their working voltage.

## Open after this node

- R41/R45 have the footprint `R_0201_0603Metric` and R52/R53 `R_01005_0402Metric`, but the chosen parts are 0603 and 0402. (KiCad names are imperial first: the 0402 footprint is `R_0402_1005Metric`.)
- C44's real capacitance at 4.8 V was estimated, not read from Samsung's curve.
- C50, the status LEDs on VCC, R44, test points, the fuse: carried from node 899.
- Firmware: read CC and write the charger's input limit; cap the LED current.
