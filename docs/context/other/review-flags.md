# Review flags — where the docs may be wrong, stale or unconfirmed

For Jordane to check. Each line says what's uncertain and where to look. When settled, fix the summary or node and delete the line. All chats have been read in full (see `read-notes.md`) and on 2026-10-20 the committed repo (tip ba3e9c3) was checked against the docs; flags that the files settled were deleted and the summaries corrected. What remains is either a decision only you can make, or a disagreement between the files and the chats.

**Re-checked 2026-11-05 against the repo at e366ca4** when nodes 899–895 were added. Flags the files settle are marked "Settled" and keep their number so references elsewhere still point right; delete them once read. New flags start at 39. The chats of Oct 20 – Nov 5 were not read in full this time (your messages yes, Claude's replies in part) — see flag 40.

## Settled by the repo (deleted; recorded here once so you know what changed)

SW7 = Dailywell 2TED3M6RES main slide switch, SW8 = SKQGAKE010 reset button (the encoder clicks are the combined references RE1/SW7 … RE8/SW50, so no clash); the interrupt ladder is on the controller sheet, ~INT = P0.29/AIN5; R58/R59 = 10 kΩ; J2 = XT30PW-M in the schematic too; PGND is gone — one DGND net; 14 spare LEDs (LED511–527) are on the sheets and board; the 63/64 reference gap is just the combined encoder refs (SW21/22/35/36/49/50 and SW7/8 are the encoders); encoder pull-ups are external 10 k on V_REG0 with 10 k / 10 nF filters; encoder pins listed in the schematic summary; H1–H14 match node 900 exactly and are board-only on DGND; the outline is one gr_poly, committed; the ergogen config has 5 thumbs, latches and half_gap 4.90 kx; `cap_mount` = pegs; front spacer 3.8 / 1.0 is in the file; the lever-3 switch in FreeCAD is labelled TC-1109-B-D; the hole shrink was not applied (sensor_hole_d 7.5); scripts in the repo and their real names are in `tools-and-files.md`; `led_ref_remap`, `hier_to_bus_labels`, `remove_thumb_keys` and the Rust layout transfer all took effect (their results are in the committed files).

## Electronics / schematic

1. **SW63 part:** board and schematic footprint `XKB Connection:TC-1109-C-E` (2.6 N); FreeCAD uses TC-1109-B-D (1.6 N; same pads); the ergogen config comment also says C-E. Decided (Jordane, 2026-10-20): TC-1109-B-D. Still to propagate: SW63's Value in switch_matrix.kicad_sch (now "SW_Push") and its footprint name (XKB Connection:TC-1109-C-E — rename the library footprint or add a B-D copy, then update from library); the ergogen config comment (section I, "TC-1109-C-E click") and tc1109.js; the BOM/LCSC part; the schematic and PCB summaries and nodes 904/907 still say C-E for the board. On the checklist. (SW63 becomes SW59 when the node-895 scripts run.)
2. **IEXT limit (5 V on VDDH):** provisional decision (Jordane, 2026-10-20): cap TX at +4 dBm in firmware (recorded in the software summary, "Firmware notes"). Still to investigate: how much the V_REG0 rail really draws — pull-ups only conduct while the pin is low — before choosing for good between capping TX at +4 dBm, moving the pull-ups off V_REG0, or 3.3 V normal mode. On the sheets today 20 encoder pull-ups (10 k each; 12 after node 895), R58/R59 and R65 all hang on V_REG0.
3. **Review findings still open on the sheets:** only the reset line (no pull-up, no capacitor). R41/R45, the TPS61288 pads and the diode value were fixed in October. Still unanswered: the July "recommendations from Cyril" commits implemented something — who is Cyril and is there a list? `claude_design_review.md` is not in the repo.
4. **Settled 2026-10-20 (2efd39f):** the SKQGAKE010 footprint's pads are numbered 1, 1, 2, 2; SW8 reads DGND / RESET and SW62 Column7 / its diode.
5. **Battery:** no cell chosen. Known now: it must give about 3 A continuously (node 899). Candidates looked at: Grepow 5C pouch cells, Adafruit's 2500 mAh PKCell. J2 is XT30 — intended, or a placeholder? Where the battery sits is open too.
6. **Boost converter:** the TPS61288 stays (Oct 25: a smaller inductor would need a different chip; that option was offered and not taken). Say so if that was not meant as a decision.
7. **Latching switches:** which functions they're bound to isn't recorded, nor whether any carries power. The parts are now 10 XKB SS-3235S-L3 and 4 ROCPU BTSA-L-S-8 (node 896). The jumpers are settled: JP2–JP4 interrupt-ladder bypass and JP5/JP6 CC lines are solder jumpers, JP1 is gone.
8. **Settled from the files:** D87 (KT-0805W, on the charger's PG/NTC2 pin) and D90 (KT-0805G, on STAT/IB) are the two indicator LEDs, through R53/R52 1 kΩ from VCC; D88/D89 are 3.6 V zeners on the CC lines to the MCU, not LEDs.
9. **I²C bus speed** (nRF TWIM max 400 kHz; 3733 allows 1 MHz) not recorded.

## PCB

10. **Settled:** everything is placed; only the four parked encoder groups (36 footprints) are outside the outline, and node 895 removes them (their four LEDs wait for the excess-LED decision).
11. **Antenna to edge:** U1 is at (233.16, 82.13) now. Its courtyard reaches y 73.88 and the board edge in front of it is at y ≈ 74.29, so the courtyard is about 0.4 mm *past* the edge; JLCPCB's body-to-edge rule for plated edges is 1.0 mm (0.5 minimum). Decide: move U1 down, or accept and ask the fab.
12. **Scroll-cap pads:** the pads are 3.9 mm on 3.1 mm holes since 2efd39f. Still open: the two caps have no net — give them DGND or not.
13. **Trackpoint pads 7–10** overlap alignment holes on four switches after the key pull-in; three fixes offered, none chosen.
14. **Settled:** the board is 4 layers (since b5c43af), stack-up entered in 467f7b8. See flag 42 for which plane carries what.
15. **Edge-plating fab:** JLCPCB vs PCBWay not chosen. The rule is written in `slack.kicad_dru` (DGND may touch the edge, other copper 0.3 mm back).
16. **Settled:** DRC re-run on 2026-11-05: 1,239 violations and 41 parity items at e366ca4, by cause in node 896. KiCad caps each type at 199 (499 for clearance and unconnected); the real unrouted count is 1,090.
17. **Moot:** the SPEF110100 is no longer on the board (replaced by the BTSA-L-S-8 buttons, node 896).

## Mechanical

18. **Settled (Jordane, 2026-10-20):** `keycaps.FCStd` `Layout.switch_gap` is 0.0 and that is correct — it is the gap between switches *not* counting the courtyards (the courtyards touch). The Sprintek SK8707-01-004 cap will be redesigned to fit in the gap the touching courtyards leave. Delete this line once the summary and node 903 are read.
19. **Inserts:** `cap_mount` is pegs. Settled (Jordane, 2026-10-20): pegs only for this version; the insert option is parked (M1 ZWMSSLL kit per D4; M2 "not today" per D11). The DFM macro's inserts pass can be skipped. Delete this line once the summary is read.
20. **Anodising / grounding finish:** never decided. An anodised bar is insulated where anodised; the pogo land would need chem-film or nickel.
21. **Pogo pin:** not modelled in `scrollbar.FCStd` at all; part number P70-2300045R vs -1 (D4/hand-offs vs A20) unresolved; the `Harwin/` library exists — check which part is in it.
22. **Sensor cap / keycap corners:** no cap chosen; `pseudo-bom.md` plans corner-modified mnhttn and OVT13 caps (58 total) — the trim geometry isn't designed. Note the BOM says OVT13 for standard caps while chat A21 said OVT13's caps are Kailh PG1316S, not ULP — which is right?
23. **Keycaps:** shine-through material (WaterShed / seal-coat / CNC PC) undecided. The board's switch 3D model is the T3NB (tactile), the part is the K3NB (click).
24. **Case:** only intent recorded (metal base, clear cover, wedge, ≥ 4 mm metal at the holes, supports after routing). No design started. `pseudo-bom.md` adds light diffusers for scroll encoders, slide-switch row, centre encoders and thumb latches.
25. **DFM accepted limits** are in `claude/scrollbar-handoff.md` as of 10-17; `check_dfm` hasn't been re-run since the manual front-spacer change (3.8 / 1.0). Process per part (CNC/print, JLC/PCBWay) not fixed. `Parts_Vars.min_wall` 0.5 is still in the file though D11 says you deleted it.
26. **Cliff vs plunger geometry** in the plain cap (channel 0.2 vs switched 0.1 above bar centre) was flagged in D7 as unchecked.

## Software

27. **Firmware is an exploration, not a choice:** C and Rust, bare-metal, Embassy/Zephyr, ZMK/RMK are all to be tried (Jordane, 2026-10-20). Only the RMK leg has code (`learning_rmk`, last commit 2025-11-10, rp2040 and nice!nano). Nothing targets the MDBT50Q yet. Decide when the exploration ends, and where Slack's firmware repo will live.
28. **Bootloader:** Adafruit UF2 (P0.18 nRESET, double-tap DFU) vs the ZMK/RMK paths — undecided; affects the reset circuit.
29. **Reading the encoders:** 6 encoders (12 channels) once node 895 is in, 10 (20 channels) before. One QDEC instance and 8 GPIOTE channels cover neither; needs the PORT event or polling. Not designed.
30. **IS31FL3733 driver:** no Rust driver for the 3733 exists in either repo (only the 3741 audit); the DRV2605L plan is a post-rev-1 item.
31. **Layout/keymap:** `docs/plan.md` bases it on the Glorious Engrammer with latches and encoders — nothing further written.

## Docs and history

32. **Node order vs git:** real dates from the commit log are now on each node. By the files, the schematic work (905: May–Aug 3) came before the parts/latches (907: Aug 21–26 footprints, Oct 7 assets) and the ergogen layout (906: Aug 21–28); the display chat (907) is Oct 3. Renumber if you want the list strictly chronological.
33. **Node grouping is my choice:** D9 (10-15, trackpoint cap study) sits in node 903 with the Phase 1 work of 10-10; nodes 901 and 902 overlap in time. Re-split if you'd rather have one node per chat.
34. **Repo notes vs chats:** `docs/plan.md` still lists the nice!nano, IS31FL3741A, 10 encoders (8 + 2), 12 latching buttons, 84 + 15 LEDs and the 5 × 12 layout — it's the February plan, superseded by the files (MDBT50Q, 2 × 3733, 8 + 2 encoders, 14 latches, 96 LED footprints, 6 × 4 + 5 per hand). `to_do.md`'s hardware items (passive values, programming circuitry, USB-C part) are done on the sheets. Mark them or leave as history. (As of November: 4 + 2 encoders once node 895 is in, 14 latches of new types, solder jumpers.)
35. **`docs/agents.md` conventions** (ai@/man@ commit prefixes, `*.corrections.md`, `docs/ai/<topic>/`) aren't followed by the chat-delivered scripts or the git log so far. Do you want future chats to follow them?
36. **Macro names in node 902:** the chat-delivered macro names (`new_boards.py`, `stitch_boards.py`, `tidy_boards.py`, `thumb_cuts.py` …) were matched to the committed `single_use_scripts/*.FCMacro` names by content guess (shown in brackets there). Correct any wrong pairing.
37. **Redacted chat O2** couldn't be read; if it held decisions, they're missing.
38. **ergogen version:** 4.2.1 in the sandbox; your local version isn't recorded.
39. **USB data polarity.** KiCad's netlist of e366ca4 puts J1's D+ pins (A6, B6) on `/MCU/USB.D-` together with the nRF's D− pin 34 and the charger's D− pin 20, and J1's D− pins (A7, B7) on `/MCU/USB.D+` with pins 35 and 21. You called Claude's report of this a hallucination and parked it (2026-11-05). To check in ten seconds: on the power sheet, click the wire on J1 pin A6 and read the net name in the status bar. If it reads USB.D-, the single cross between J1 and D0 (commit 467f7b8) swapped the polarity instead of the channels.
40. **Nodes 899–896 were written from your messages and the committed files; Claude's replies were read only in part.** A decision you made by picking an option in a question box, or by accepting a suggestion without comment, may be missing or shown as "Claude's advice". Three reasons are marked "not in the chats read": why the ten small SSSS820201 latches were changed to the SS-3235S-L3 too; why J1 became the GCT USB4105; which of Claude's answers your fit test of Nov 4 disproved.
41. **Which load sizes the tracks?** Three numbers are in use: 1.5 A on the 5 V rail (yours, Oct 26), 1.39 A (the datasheet sum, Oct 24), and 2 A (what Claude's trace-width table of Nov 5 used). Job 2 of node 895 needs one.
42. **Layer plan:** In2 = unbroken ground, In1 = +5V is Claude's advice of Oct 27, recorded as the plan because you did not contradict it. Confirm.
43. **A recorded "fact" was wrong and is corrected:** the facts doc said a multiplexed LED driver's supply current is the peak divided by the scan count. For the IS31FL3733 the supply current is the full 16 × output current (only each LED's average is divided by 12). The 1.39 A and 1.5 A figures already use the right arithmetic.
44. **Unused parts in the repo:** the DSIC01LSGET library and FreeCAD model (replaced by solder jumpers) and the MS-22D28-G020 library and model (not on the board). Keep as a record, or delete?
45. **Fourth top encoder:** three functions are named (volume, screen brightness, media). The fourth is not recorded. The "keyboard brightness slider" of node 895 is a separate idea.

## Questions for fabricators

Things only a fab can answer, gathered from every doc. Ask before ordering; move the answer into the summary and delete the line.

- **PCB, edge plating (JLCPCB / PCBWay):** is plating allowed on a 4-layer board; does the module at the antenna pass — its courtyard is now about 0.4 mm past the edge (rule says 1.0, min 0.5); where must the 3–5 mm unplated gaps be; is ENIG the only finish; price per board; can the DRC rule "GND to the edge, other copper 0.5 mm back" be checked by their engineer review (PCBWay feedback@pcbway.com, Raytac free layout review service@raytac.com). [node 900, PCB summary]
- **PCB, LED pads:** pads 1–2 and 2–3 of the LTST-FC12WEGBD-5A footprint are 0.10 mm apart; JLCPCB's pad-to-pad minimum in the rule file is 0.15 and the mask sliver between them is below minimum. Will they build and solder it as drawn, or should the pads be redrawn? [node 896]
- **PCBA, spacing at the boost:** C37 and R50 sit 0.6 and 0.4 mm from the TPS61288's pads; JLCPCB recommends 1.0 mm between a QFN and a small passive. Will their DFM check pass it? [node 896]
- **PCBA (JLCPCB):** will they place the through-hole parts (SW7 slide switch, J1 USB-C, J2 XT30, TH1, TC-1109) and the sent-in parts (Bourns PEC11S from Global Sourcing, Harwin pogo pins, Cherry ULP switches, Alps latches); can the two pogo pins be hand-soldered after; is SKQGAKE010 still obtainable (found obsolete in D4). The latches are now XKB SS-3235S-L3 and ROCPU BTSA-L-S-8, both JLCPCB Extended parts: confirm stock and that the footprints match their drawings. [907, 904, 896, to_do.md]
- **Bar, CNC (JLCCNC or another shop):** can they knurl the Ø10.8 section, or must it be grooves; the bar is 12.1 mm long but JLCCNC's stated minimum is > 20 mm long and > Ø4 — will they take it; tolerance they hold on the 1.73 A/F hex peg with the 3° taper (model assumes HEX_FIT 0.05); can they anodise the bar while leaving the pogo land bare (mask), or chem-film / nickel the land. [907, 904, 902]
- **Scroll caps, print or CNC:** which process for a 16 × 11.6 mm cap with 1.2 mm inside corner radii, 0.2 mm bar gap and 1.6 mm walls — JLC SLA, PCBWay SLA, or CNC plastic; their actual minimum wall and fit tolerance; whether CNC can hold the 0.1 mm actuation gap. Pegs only this version, so no insert-wall question. [902 DFM thresholds]
- **Sensor cap, soft part:** who can make a Ø5–9 mm cap in a ~40–50 A silicone/TPU at this size — Formlabs Flexible 50A / Silicone 40A, Carbon DLS, LSR moulding, or silicone cast in a printed mould (platinum-cure inhibits in resin moulds). [903]
- **Keycaps, shine-through:** does the resin shop offer a clear, skin-safe material (Somos WaterShed XC 11122 USP Class VI) or will a 2K-PU seal coat be needed; CNC polycarbonate as the alternative. JLC3DP 8001 is not skin-safe. [907]
- **Case:** metal base with ≥ 4 mm at the M2 holes and a clear cover 2–5 mm above the antenna — which process and material once the case is designed. [900]
- **Knurl vs grooves:** JLCCNC doesn't knurl (A19). Decide knurl at another fab, grooves, or skip.
