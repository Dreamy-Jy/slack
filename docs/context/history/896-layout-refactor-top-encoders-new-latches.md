# Node 896: layout refactor — encoders to the top, new latches, power to the centre

Dates: 2026-11-03 → 2026-11-05 morning (git: b6274aa "update component library before switch migration", 9a7410d "model new switch", 66613c2 "migrate pcb layout", e366ca4 "migrate schematic remove useless components", all committed Nov 5 06:33–06:45).
Previous: 897. Next: 895.
Chats: E6 "Keyboard encoder and switch ideas" (Nov 3–4) and E4 "PCB passive sizing tradeoffs" turns 41–81 (Nov 4–5). Jordane's messages read in full, Claude's replies in part (see `other/read-notes.md`). Positions and part names come from the committed files. **References in this node are the ones in the repo at e366ca4, before node 895 renumbers them.**
Closed. Written 2026-11-05 as a backfill.

## What this work was

A re-think of the middle of the board. The eight encoders used to fill the centre; now four sit along the top edge, four are dropped, the power system takes the centre, and all fourteen latches are smaller parts.

## Decisions (Jordane's) and why

1. **Four encoders stay, four go (Nov 4).** "I've put the 2 encoders on top, removed the bottom encoders, I've put the latches by the thumb, and I've recovered the latching buttons" — done "in prep to refactor its power system". The day before he had uses for three encoders (volume, brightness, media) and asked for more ideas. RE1–RE4 now sit above the top-row keys SW6, SW5 (left) and SW9, SW10 (right), 25 mm up the column, turned like the keys. RE5–RE8 with their filters, diodes and LEDs were parked below the board; taking them off the schematic is node 895.
2. **The power system moves to the centre band** the encoders left: USB-C J1 at the top centre (208.35, 77.97) just left of the radio, which moved right to (233.16, 82.13); charger IC2 (210.28, 94.73) with L1 below it; load switch Q1 (210.94, 115.35); boost IC1 (236.21, 118.07) with L2 to its left; battery connector J2 (196.06, 106.89) with TH1 beside it. All on the back. He had trouble placing the on/off switch and the battery connector; SW7 ended at the top left (115.04, 68.41).
3. **Top edge raised over the encoders.** First "increase the effected top outline by 2.5 mm", then "the height aught to be equal to that of the outline above the mounting hole": the edge over the encoders is the H1/H2 bump's own top line carried on, so the bump merges into it. Then the straight part "needs to end a little past the edge of the inner most facing encoders" (2.0 mm past), and the drop to the MCU cliff was made "much steeper" twice — it is vertical now, with 4 mm rounded corners. Script: `ai_top_encoders_latches_edge.py`.
4. **Latches replaced.** Brief (Nov 3): replace the big SPEF110100 with something smaller that JLCPCB stocks, no taller than a keycap on the Cherry switch, with a stem a thumb can find. The SPEF stands 14.6 mm tall (Alps' "6.9 mm" is the body only) and JLCPCB had none. Tried in turn: a low slide switch (G-Switch MS-22D28-G020, 4.15 mm), a taller slide switch under 7 mm (XKB SS-3235S-L3, 6.6 mm), then "a latching button with a height of around 5 - 8 mm" (ROCPU BTSA-L-S-8, about 7.5 mm). In the repo: **BTSA-L-S-8 on the four thumb buttons SW74–SW77, SS-3235S-L3 on all ten slide latches** SW69–73 and SW78–82. Why the ten small SSSS820201 were changed too is not in the chats read.
5. **Where the latches sit.** Slide latches SW72/SW73 and SW78/SW79 stand on end beside the inner-column keys SW34 and SW37, one above and one below the row. Buttons SW74–SW77 sit centred above thumb keys SW60, SW61, SW64, SW65. The other six slide latches stay above the top row; on the left he pushed SW69 and SW70 apart to fit the on/off switch, and had the right side mirrored (`ai_mirror_latches_for_switch.py`).
6. **Tighter courtyards for routing (Nov 5).** TPS61288 courtyard shrunk to the pads + 0.25 mm; a project copy of the XT30 footprint with a courtyard that hugs the housing (`AMASS_XT30PW-M_1x02_P2.50mm_Horizontal_Tight`). "can you get the chips court yard much tighter? If not explain why" — no further: see the JLCPCB spacing fact below.
7. **J1 is now a GCT USB4105-GF-A-120** (16-pin, top mount), in place of the USB4085. From the committed files; the reason is not in the chats read.
8. **DRC report: explain only.** "summarize, batch, and explain these alerts. Do not solve them or suggest solutions."

## Facts worth keeping

- **Considered for the latches, not used:** G-Switch MS-22D28-G020 (C963205; modelled in FreeCAD as `v1-mechanics/MS-22D28-G020.FCStd` + `MS22D28.FCMacro` — "This was quality work, very good" — and its library is in the repo); HanElectricity MST22D18G30-B (6.5 mm); Panasonic ESB33535 (6.0 mm self-locking button, found only after he insisted a shorter one existed; JLCPCB stock 0, distributors want 25 or more); a tact switch with the toggle done in firmware.
- **The latch heights were taken from JLCPCB's part data, not from drawings.** A fit test of his on Nov 4 showed one of Claude's answers in this search was wrong ("you hallucinated this as the right answer"). Check the drawings before ordering.
- **JLCPCB wants 1.0 mm between a QFN and any small passive** (0402 to 0402 is 0.15 mm). The TPS61288's old courtyard, pads + 1.0 mm, was that rule. With the tight courtyard KiCad no longer enforces it; C37 and R50 sit 0.6 and 0.4 mm from the chip's pads.
- **Boost layout review (Nov 5):** essentially TI's example layout. The hot loop (VOUT pin → C37 → PGND pin) is 0.6 mm pad to pad. Suggested and not known to be done: bring C44 from 6 mm to the VCC pin; slide L2 about 1.2 mm left so the BST and VCC traces fit beside the switch node.
- **DRC report of Nov 5, by cause** (1,779 alerts = 1,239 violations + 499 unconnected + 41 schematic-parity): A nothing routed, 499 (KiCad's list stops at 499; the real count is 1,090); B prototype tracks too thin, 173; C the LED footprint and the LED/diode pairs, 674 (pads 0.10 mm apart against the 0.15 rule, mask slivers, 0.4 mm label text, diode labels on LED silk); D the mounting holes' via rings, 224; E through-hole rings and gaps, 38 (J1, J2, SW7, SW63, TH1, R52/R53, the encoders' pad C1); F the four board-only footprints, about 35; G latch symbol pins with no pad, 34; H courtyard overlaps, 19; I silk, 92; J board copies that differ from the library, 11. KiCad also stops each violation type at 199 entries, so the 199 silk overlaps inside batch C are a floor.
- **Trace widths, the method given for the next step:** power nets from current (IPC-2221, 1 oz outer copper: 0.2 mm carries 0.7 A, 0.5 mm 1.5 A, 1.0 mm 2.4 A, 2.0 mm 4.0 A at 10 °C rise; inner 0.5 oz layers need about 1.7 times the width); the USB pair from JLCPCB's impedance calculator for 90 Ω on this stack-up; 0.2 mm for ordinary signals. A via carries about 1 A.
- **What the schematic needed after the refactor (plan of Nov 4):** remove RE5–RE8 and their filters; give the BTSA buttons a 6-pin symbol (the old symbol's column pins C1/C2 have no pad, so the buttons reach only their diode); re-check the slide latches (the old symbol wires the common of one pole to a throw of the other); then one F8 without "Delete footprints with no symbols".
- He uploaded the XT60 datasheet by mistake; the XT30 tight footprint was rebuilt from the board's own copy of J2.

## Open after this node

- RE5–RE8 are still on the schematic and parked on the board (node 895).
- All fourteen latches still use the old ALPS symbols (DRC batch G).
- Latch heights and the BTSA footprint against the makers' drawings.
- C44 and L2 moves at the boost; net classes; real copper for the power nets.
