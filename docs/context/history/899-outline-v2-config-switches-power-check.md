# Node 899: outline v2, config switches, power check and the sizing notebook

Dates: 2026-10-20 → 2026-10-24 (git: b5c43af "update config switch", e4183ee "update outline", 33c8d40 "add 3D model for config switches", 2efd39f "review fixes", all committed Oct 20; the two notebooks were written Oct 21–24 and committed Oct 30 as dfaea6a "power system analysis script").
Previous: 900. Next: 898.
Chats: D13 continued ("Keyboard mounting holes design", turns 93–192). Every message of Jordane's was read; Claude's replies were read where the result mattered (see `other/read-notes.md`). The docs chat E1 built this context set in the same days; it is not board work and is only noted here.
Closed. Written 2026-11-05 as a backfill.

## What this work was

Four jobs in one chat after the first outline went in: a second outline, small switches in place of the jumper headers, a datasheet check of the whole power sheet, and a calculator for sizing the power parts.

## Decisions (Jordane's) and why

1. **Outline v2 (Oct 20).** His brief: extend the H3→H5 edges so the USB-C port J1 fits (both sides); turn the H5→H9 edges to line up with the switches they run under (both sides); chamfer the cliffs into the MCU zone. He drew guide lines on User.3. Result: J1 moved 2.708 mm outward so its "PCB Edge" mark sat on the left edge, H5–H9 edges at 10°, MCU cliffs chamfered. Applied with `scripts/single_use/ai_migrate_outline.py` + `slack_outline_curves_v2.json` (e4183ee). J1 has since been replaced and moved (node 896), so the J1 part is history.
2. **Jumpers JP1–JP6 → 1-position DIP switches (Oct 20).** He asked for small switches sold by JLC or PCBWay with a 3D model, maker's model preferred. Offered: three 3-position switches grouping the jumpers by job, six 1-position KE-SWITCH DSIC01LSGET, 1.27 mm-pitch DSHP parts, 0 Ω links, solder jumpers. "these are all too expensive lets find cheap items with available foot prints", then "I want 1 position switches". He made the swap himself in KiCad with his own library `Dongguan Guangzhu Industrial/DSIC01LSGET` (b5c43af) and did not need Claude's `jumpers_to_dip.py`. The part is JLC C54948 (his choice; it is the number on the library symbol — Claude's script text had C5144998). **Superseded Oct 30 (node 898): too large, solder jumpers instead.**
3. **3D model of that switch (Oct 20).** "model and color the DSIC01LSGET in FreeCAD primarily using a part design workflow, focus on human editability." Delivered as `v1-mechanics/DSIC01LSGET.FCMacro` + `.FCStd`, STEP linked from the footprint (33c8d40). He approved: "thats great check it of the list".
4. **"Review fixes" (2efd39f, Oct 20),** after the power check and a repo review: J1's ground pins and shield joined to DGND; R41/R45 13 kΩ → 22 kΩ; TPS61288 pads 12–15 connected; SKQGAKE010 pads renumbered 1, 1, 2, 2; diodes D1–D82 given the value BAS16TS; scroll-cap pads 3.9 mm on 3.1 mm holes. (The board file has had four copper layers since b5c43af.)
5. **How to check the power values (Oct 21–24).** He wanted "one more check … with as little usage as possible" and proposed turning the datasheets into an applet. Agreed form: a marimo notebook (Python) that takes the input source, the battery and the load and shows the datasheet's ideal value beside his own. Claude's first version (`scripts/power_check.py`) was rejected twice: for size ("this … is 700 LOC all you need to do is calculate around 10 formulas … I can do this is a less than 20 lines on Desmos") and for sizing the wrong things ("your shorting included none of the components that needed to be sized. I've written them out myself"). **His list defines what gets sized:** for the MP2721, inductor L1 (inductance, saturation current) and the PMID capacitor C49 (RMS current); for the TPS61288, the output divider R50/R55, inductor L2 (peak current), input capacitors C41/C42 (ripple under 100 mV), output capacitors C37–C39 (ripple, load step, DC bias) and the loop compensation R56/C45/C_P. He then wrote his own short notebook (`scripts/simple_power_check.py`), asking for the source of each formula. Both are in the repo (dfaea6a).
6. **Compensation stays R56 = 15 kΩ, C45 = 2.2 nF.** At the lighter load the notebook's ideal is 21.6 kΩ / about 2.0 nF. With 15 kΩ the loop crosses over at about 13 kHz instead of 19 kHz: slower, more phase margin, safe. C_P (about 2 pF) is left open.
7. **Part changes from the check:** C55 added beside C49 so the two PMID capacitors share the ripple current; C47 (charger bootstrap) became a real 22 nF part; L2 is the MWSA1005S-2R2MT ("L2 is already MWSA1005S-2R2MT", Oct 24). These reached the repo in eb64a01 (node 898).

## Facts worth keeping

- **Power check of Oct 20** (TPS61288 SLVSFP3C, MP2721 Rev 1.1). Wrong then: J1's grounds floating (fixed), C47's part was 22 µF (fixed), L2's part 1004S on a 1005S footprint (fixed, text still says 1004S), C50 on BATT 10 µF where the datasheet asks ≥ 20 µF (**still 10 µF**), status LEDs fed from the charger's VCC pin (**still so**, now through 1 kΩ), R44 100 kΩ draining about 45 µA (**unchanged**), no fuse or short protection on +5V, no test points. Right: FB divider gives 5.00 V, boost BST/VCC/input values, EN tied to VIN, charger IN/PMID/VCC values, the 10 k + 10 k NTC divider, L1, Q1's orientation, the 5.1 k CC pull-downs.
- **LED load from the datasheets (Oct 24):** 38 mA per driver output at R_EXT 22 kΩ, about 42 mA with tolerance; 16 outputs on at once per chip = 0.67 A; two chips + MCU ≈ **1.39 A on 5 V**. The two chips scan on their own clocks, so the peaks can coincide. The older 2.12 A figure assumed the 13 kΩ resistors. Battery side: about 2.7 A at 3.0 V, "about 3 A continuous".
- **Notebook results at 1.39 A:** L1 needs 0.82 µH / 4.5 A (has 1 µH, 10 A); L2 peak 3.61 A; input ripple 84 mV; output ripple 48 mV + 6 mV.
- **Not confirmed:** the ripple numbers assume C41 loses 40 % and C37–C39 lose 60 % of their value under voltage, and that C49/C55 take 0.86 A RMS each. Samsung's per-part curves would settle it; the sheets he had are reference specs without them.
- **Battery:** none chosen. Looked at: Grepow 5C pouch cells (1200 mAh 3.0 mm 6 A; 2200 mAh 5.9 mm 11 A; 3000 mAh 7.3 mm 15 A; samples by contact form, protection board not stated) and Adafruit's 2500 mAh PKCell LP785060 (discharge limit not listed).
- **MP2721 at power-on:** 2 A charge, 4.2 V, charging enabled; firmware must set the charge current for the cell.

## Open after this node

- C50 (and the SYS pair C40/C54) below the datasheet's 20 µF once DC bias is counted.
- Status LEDs on VCC rather than SYS; R44; test points; a fuse on +5V.
- Capacitor curves for C41, C37–C39, C49/C55.
- Battery choice (about 3 A continuous) and where it sits.
- L2's description text.
