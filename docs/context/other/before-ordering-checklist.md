# Before-ordering checklist

Open items across all four areas, one place. Tick when done; move resolved items to the relevant summary. Sources in brackets. Re-checked against the committed repo on 2026-10-20 evening (tip 2efd39f "review fixes", after b5c43af / e4183ee / 33c8d40): items the files settle are ticked. Cross-checked against the project docs 2026-10-21. Power section re-checked 2026-10-26 against the sheets and board Jordane attached in chat; those items are marked [files 2026-10-26]. **Re-checked 2026-11-05 against the repo at e366ca4 with KiCad 10.0.6** (netlist, ERC, DRC); items changed then are marked [e366ca4]. References are the repo's at e366ca4; the two scripts of node 895 renumber some of them (map in the PCB summary).

## Schematic / electrical

- [x] Join PGND and DGND — the committed netlist has one DGND net, no PGND. [C1, D10, repo]
- [ ] MCU power source: VDDH is on the +5V boost output rather than the charger's SYS rail (chain SYS → Q1 load switch → V_IN_TPS → TPS61288 → +5V); decide whether to move it (the boost's EN is tied to V_IN_TPS, so the board does start). [A7, C1, repo]
- [ ] IEXT limit in HV mode: **provisionally decided** (Jordane 2026-10-20, software summary "Firmware notes"): cap radio TX at +4 dBm in firmware, which raises the limit to 25 mA and covers the 23 pull-ups on V_REG0. Still open: measure what V_REG0 actually draws, then decide for good between the TX cap, moving the pull-ups, or 3.3 V normal mode. [A12, review-flags 2, repo]
- [ ] Reset line: add a pull-up and ~100 nF on P0.18 (needed if the Adafruit UF2 bootloader is used); only SW8 and U1 are on /MCU/RESET. [A14, C1, e366ca4]
- [x] SKQGAKE010 footprint pad pairing: renumbered 1,1,2,2 and converted to the KiCad 10 format (2efd39f); SW8 reads DGND / RESET, SW62 reads Column7 / D62. [D12, repo]
- [x] MP2721 INT and the two INTB lines are on the ladder/jumper circuit (R62–R65, JP2–JP4) → P0.29/AIN5. [A11, repo]
- [x] Duplicate reference D76 — one D76 on the sheets now. Power-symbol glyphs not re-checked. [C1, repo]
- [ ] LED-matrix defects found in June: LED16_1 floating anode (→ SW61); LED27_2 BLUE cathode tap without a junction; SW76's diode-row junction — references were renumbered since; re-run ERC. [C2]
- [x] R41/R45 13 kΩ → 22 kΩ (0603WAF2202T5E), 2efd39f. [D10, repo]
- [ ] **Footprint ≠ chosen part on four resistors** — R41/R45: part 0603WAF2202T5E (0603) but footprint `R_0201_0603Metric`; R52/R53: part 0402WGF1001TCE (0402) but footprint `R_01005_0402Metric`. KiCad's names are imperial first, so these are an 0201 and an 01005 pad. Set them to `R_0603_1608Metric` and `R_0402_1005Metric`. Still so at e366ca4; R52/R53's pads 0.10 mm apart are also DRC errors. [files 2026-10-26, e366ca4]
- [x] TPS61288 footprint: redrawn in 6539e89 with pads 1–11 only (the extra pads 12–15 are gone); courtyard tightened to the pads + 0.25 mm on Nov 5. [D10, e366ca4]
- [ ] Firmware must write UICR.REGOUT0 to 3.3 V early (REG0 defaults to 1.8 V); document on the controller sheet, add a V_REG0 test point. [C1]
- [ ] Verify from datasheets before routing: LED pad-5 polarity, EC10E shaft direction, TC-1109 pin pairing, and the internal diagrams of the new latches (SS-3235S-L3, BTSA-L-S-8) — see the latch item below. [B2, repo]
- [ ] Never examined: VDDH cap placement, power-on sequencing, watchdog, battery reverse-polarity protection. (Encoder RC filters exist: 10 k / 10 k / 10 nF.) [C1, repo]
- [x] Jumpers: JP2–JP6 are solder jumpers `SolderJumper-2_P1.3mm_Open_RoundedPad1.0x1.5mm` (7f05fb8), after headers and then DSIC01LSGET DIP switches (too large). JP1 is gone; the two LED drivers' SYNC pins are joined directly. The DSIC01LSGET library (part C54948) and its FreeCAD model stay in the repo unused. Mark the jumper symbols "exclude from BOM / position files" so JLC places nothing. [D13, E3, e366ca4]
- [ ] Set the end-click switch SW63 value to TC-1109-B-D (footprint C-E has the same pads; value is still "SW_Push", description "TC-1109"). [D12, repo]
- [x] Diodes D1–D82: value set to BAS16TS, description "part selected: BAS16TS_R1_00001" (2efd39f). [repo]
- [ ] **USB data polarity — disputed, parked by Jordane (2026-11-05).** KiCad's netlist has J1's D+ pins A6/B6 on `/MCU/USB.D-` (with U1 pin 34 D− and IC2 pin 20 D−) and J1's D− pins A7/B7 on `/MCU/USB.D+` (pins 35 and 21). Two wires cross once between J1 and D0 on the power sheet since 467f7b8. Ten-second check: click the wire on J1 pin A6 and read the net name. If it is real, the fix is to cross the pair a second time after FL1 (or undo the first cross) before the pair is routed for good. [node 897, e366ca4]
- [ ] **Latch buttons SW74–SW77 need their own symbol.** The old SPEF110100 symbol's column pins C1/C2 and its MH1–MH4 pins have no pad on the BTSA-L-S-8 footprint, so on the board each button reaches only its diode (34 schematic-parity errors together with the next item). Parked by Jordane until the encoder removal is done. [node 896, e366ca4]
- [ ] **Slide latches SW69–73, SW78–82 still use the SSSS820201 symbol:** column on pin 2 (common of one pole), diode on pin 4 (a throw of the other pole), pin 7 (housing) has no pad on the SS3235SL3 footprint. Check the SS-3235S-L3's internal diagram and rewire or re-symbol. Parked with the buttons. [node 896, e366ca4]
- [ ] **Run the node-895 scripts** (`20261105T1000-schematic+pcb-remove_bottom_encoders.py`, then `20261105T1000-schematic+pcb-shift_references.py`), open KiCad 10.0, F8 without "Delete footprints with no symbols", commit. [node 895]
- [ ] **Excess LEDs:** 18 LEDs have no key — the four that lost their encoder (LED79–LED82 after renumbering, parked below the board) and the 14 centre spares. Decide how many and which to remove. [node 895, Jordane 2026-11-05]
- [ ] Other parts that do not earn their place, and the brightness slider (needs an analog pin: AIN0–AIN4 carry Row3–Row5 and encoder 10, movable to the pins the removal frees). [node 895]
- [ ] ERC: 52 items at e366ca4, listed in the schematic summary; none is new. Worth a pass: the no-connect flags on connected pins of LED8, LED42, LED54 and the dangling hierarchical labels on the root sheet. [e366ca4]

### Power check (2026-10-20; TPS61288 SLVSFP3C, MP2721 datasheet)

- [x] **J1's ground pins:** A1/A12/B1/B12 and SHIELD are on DGND now (2efd39f). [repo]
- [x] C47 (MP2721 BST): now 22 nF, part 0402B223K500NT (22 nF 50 V 0402) on a C_0402 footprint. [files 2026-10-26]
- [ ] C50 (BATT) still 10 µF; the datasheet asks for ≥20 µF. SYS (C40 + C54 = 2×10 µF 0805) meets 20 µF only on paper. Cheapest fix: make C40, C54 and C50 the 22 µF part already on C37–C39 (CL21A226MAQNNNE, 22 µF 25 V X5R 0805, JLC C45783, Basic) — same footprint, no placement change. Still 10 µF in the 2026-10-26 files. [MP2721 p.6]
- [ ] L2: the footprint is the MWSA1005S and Jordane confirmed the part is MWSA1005S-2R2MT (16.8 A) on Oct 24, but the symbol's description still reads "part selected: MWSA1004S-2R2MT". Fix the text so the BOM orders the right part. [TPS61288 §9.2, D13, e366ca4]
- [x] Boost compensation: stays R56 15 kΩ / C45 2.2 nF, C_P open (Jordane, Oct 24). The sizing notebook's ideal at 1.39 A is 21.6 kΩ / 2.0 nF; 15 kΩ crosses over at about 13 kHz instead of 19 kHz, slower with more margin. A load-step test on the bench is still the real check. [node 899]
- [ ] MP2721 power-on defaults: 2 A charge, 4.2 V full, 500 mA input limit until source detection, charging enabled. Firmware must set the charge current to suit the chosen cell. The watchdog starts expired; once kicked, a timeout resets the charge settings. [MP2721 pp.22, 28–31]
- [ ] Status LEDs D87/D90: R52/R53 are 1 kΩ, still fed from VCC (the MP2721's internal LDO), not SYS. Move them to SYS, and fix the R52/R53 footprints (see the mismatch item above). [MP2721 p.17; e366ca4]
- [ ] MP2721 D+/D− charger detection shares the nRF52840's USB data lines. Test that USB still enumerates; detection can be turned off with AUTODPDM = 0. [MP2721 pp.17–18, 32]
- [ ] The TPS61288 has no output short-circuit protection; only the MP2721's 7 A battery over-current trip limits a short on +5V. Consider a fuse. [TPS61288 §8.3.3, MP2721 p.10]
- [ ] Standby drain: R44 still 100 k (~45 µA while on); the boost idles at ~110 µA. Consider 1 M for R44. [TPS61288 §7.5]
- [x] Checked OK: FB divider gives 5.00 V (VREF 0.600 V); BST 0.1 µF, VCC 2.2 µF and input 10 µF + 0.1 µF on the boost; EN tied to VIN; IN 1 µF, PMID 10 µF and VCC 4.7 µF on the MP2721; the 10 k + 10 k NTC divider (TH1 B = 3435); L1 1 µH (Isat 10 A); Q1 orientation; 5.1 k CC pull-downs.
- [x] Capacitor voltage ratings / DC-bias margin (2026-10-26): every bulk cap in the power train is a 25 V 0805 Samsung part (22 µF CL21A226MAQNNNE C45783, 10 µF CL21A106KAYNNNE C15850, 4.7 µF CL21A475KAQNNNE), all JLC Basic; 1 µF 0402 is 25 V, 0.1 µF 0402 is 50 V, 2.2 µF 0603 is 16 V. At 5 V these keep most of their nominal value, so the TPS61288's "three 22 µF" and 10 µF-input recommendation and the MP2721's PMID minimum hold with margin. **Decision (Claude recommendation, 2026-10-26): do not shrink these to 0603/0402** — the Basic 0603 22 µF/10 µF parts are 6.3–10 V rated and would lose roughly half or more of their capacitance at 5 V (TI's own example: a 10 V 0805 10 µF drops under 5 µF at 5 V, SLVSFP3C §9.2.2.3).
- [ ] Test points: none on the board yet. Add them on V_BUS, PMID, V_OUT_MP (SYS), BATT, V_IN_TPS, +5V, V_REG0 and DGND, plus a 0 Ω link or switch between +5V and its loads so the boost can be brought up unloaded.
- [ ] Capacitor curves still missing: the ripple figures assume C41 loses 40 % and C37–C39 lose 60 % of their value under voltage, and that C49/C55 carry 0.86 A RMS each; C44 (2.2 µF 16 V 0603 on the TPS61288's VCC pin, needs more than 1 µF at about 4.8 V) was estimated too. Read Samsung's per-part DC-bias, ESR and ripple-current graphs. [nodes 899, 898]
- [ ] Boost placement (Nov 5 review): C44 is about 6 mm from the VCC pin on a thin trace — bring it to pin 11; L2's pad is 0.6 mm from the pin column, where the BST and VCC traces also have to pass — slide L2 (with C41) about 1.2 mm away. C37 and R50 sit 0.6 / 0.4 mm from the chip's pads, under JLCPCB's 1.0 mm QFN-to-passive spacing: his call. [node 896]
- [ ] Battery: none chosen; it has to give about 3 A continuously (1.39–1.5 A on 5 V at 3.0 V cell voltage). [node 899]

## PCB

- [x] Scroll caps: library footprints now have 3.9 mm pads on 3.1 mm holes (2efd39f). The two cap footprints on the board are still "REF**" with no net — see next item. [D12, repo]
- [ ] Scroll caps have no net: board-only footprints with reference REF** and no schematic symbol are Jordane's choice (board-outline hand-off). Their footprints say "tie to GND"; still undecided whether to give the pads DGND on the board. [D12, hand-offs, repo]
- [ ] 12 mm pins-only cap redesign may change the caps' hole layout — do it before ordering; keep the 16 mm cap outline trace-free meanwhile. [D12]
- [x] Clearance rules: `slack.kicad_dru` holds the stricter of JLCPCB's and PCBWay's limits (467f7b8). [node 897]
- [ ] LED footprint against those rules: pads 1–2 and 2–3 of the LTST-FC12WEGBD-5A are 0.10 mm apart, the pad-to-pad rule is 0.15 (192 errors, plus 85 mask slivers and 192 label-size warnings from the same footprint). Decide: ask the fab, relax the rule for this footprint, or redraw the pads. [node 896]
- [ ] **Net classes:** five exist, no net is assigned. Assign every net, and correct two values that sit below the rule file's minimums (Default track 0.1 mm, USB clearance 0.076 mm). Job 2 of node 895. [e366ca4]
- [ ] **Stack-up numbers:** the file has 0.1 mm prepreg and a 1.24 mm core, which is no fab's stack-up (JLCPCB's 7628 build is about 0.21 mm prepreg, 1.065 mm core). Enter the chosen fab's values before working out the USB pair's width and gap. [e366ca4]
- [ ] **Antenna keep-out is on F.Cu and B.Cu only.** U1's two keep-out zones do not include In1.Cu and In2.Cu, so the ground and +5V planes would pour under the antenna. Add the inner layers before pouring. [e366ca4]
- [x] Board is 4 layers (since b5c43af); stack-up entered in 467f7b8. Plan: In2 ground, unbroken; In1 +5V. [D10, D13, node 898, e366ca4]
- [ ] Edge plating: the rule is written (DGND may touch the edge, other copper stays 0.3 mm back). Still to do: pick JLCPCB or PCBWay; write the order notes (plated edge, ground copper 0.5 mm past the outline, 3–5 mm unplated gaps, one at the antenna). U1's courtyard reaches about 0.4 mm past the top edge (edge y ≈ 74.29, courtyard to 73.88) against JLCPCB's 1 mm body-to-edge rule. [D13, node 897, e366ca4]
- [ ] Battery location (≥ 30 mm from the antenna, near the charger, TH1 touching it, wedge fit), then any outline changes. J2 is now in the centre at (196.06, 106.89) with TH1 beside it. [D13, e366ca4]
- [x] Outline v2 applied (e4183ee, `20261019T0546-pcb-migrate_outline.py` + `slack_outline_curves_v2.json`): one gr_poly, H5–H9 edge at 10°, MCU cliffs chamfered; J1 at (70.2168, 87.7268) with its "PCB Edge" mark on the left edge (front overhangs ~2.5 mm — confirm on GCT's drawing). [D13, repo]
- [x] Top edge raised over the four top encoders (66613c2, `20261104T1934-pcb-top_encoders_latches_edge.py`): the H1/H2 bumps merge into a straight edge that runs 2 mm past the inner encoders and drops vertically to the MCU cliff with 4 mm corners. J1 is now a GCT USB4105 at the top centre (208.35, 77.97), so the J1 note above is history. [node 896]
- [x] Placement: everything is inside the outline except the four parked encoder groups (36 footprints). The node-895 scripts delete 32 of them; the four LEDs wait for the excess-LED decision. [nodes 898, 896, e366ca4]
- [ ] Trackpoint back-side pads 7–10 overlap alignment holes on SW33/SW47, SW37/SW51: restore ~0.8 mm, shrink the pads, or remove them. [D10]
- [x] IC2 (MP2721) footprint: pins 1, 6, 11, 17 and 22 are real custom-shaped pads since 6539e89 and the loose copper polygons are gone. Still worth one look: the corner-pad shapes against the datasheet's package drawing (QFN-22, 2.5 × 3.5 mm). [hand-offs, e366ca4]
- [ ] Trackpoint sensor hole Ø7.5 → ~Ø5 once the cap is chosen (not applied anywhere; `keycaps.FCStd` sensor_hole_d 7.5). [D6, D9, repo]
- [x] DSIC01LSGET 3D model: `hardware/v1-mechanics/DSIC01LSGET.FCMacro` + `.FCStd`; STEP in the footprint library and linked from the footprint at zero offset/rotation (33c8d40). Housekeeping: the library folder holds both `DSIC01LSGET.step` and an earlier `.stp` export plus `.lib`/`.mod`/`.dcm` legacy files — only `.kicad_mod`, `.kicad_sym` and `.step` are used. [Jordane 2026-10-20] The part is no longer used (solder jumpers since Oct 30).
- [ ] **DRC backlog, job 3 of node 895:** 1,239 violations and 41 parity items at e366ca4 (1,223 after the node-895 scripts), by cause in node 896: thin prototype tracks, the LED footprint, the mounting holes' via rings (0.4 mm drills against the 0.5 rule, 0.35 mm apart), through-hole rings on J1/J2/SW7/SW63, TH1's pad gap, the encoders' pad C1 next to its peg, the trackpoint pads, courtyard overlaps (latches inside key courtyards, thumb keys clipping corners, SW7 into SW3), silk over pads and edges, 11 board copies that differ from their library. [node 896]
- [ ] Prototype tracks: 234 segments on B.Cu at 0.102 and 0.2 mm, no vias. Replace with real widths once the net classes exist; converter nodes as filled shapes; a via to In2 at every ground pad of the converters and LED drivers. [node 896]
- [x] Mounting holes H1–H14 placed, DGND, board-only, mirrored. [D13, repo]

### Power placement check (2026-10-26) — superseded

**The power train moved to the centre of the board on Nov 4 (node 896); the positions and distances below describe the left-edge placement that no longer exists.** Kept for the reasoning. Current positions are in the PCB summary; the Nov 5 review of the boost is in the power-check list above.

Pad-to-pad distances, IC pin → nearest pad of the part on that net. All power parts on B.Cu, rotated with the 10° column splay.

- **IC1 TPS61288 at (147.6, 97.7):** 0.1 µF C42 1.9 mm from VIN; BST C48 2.3 mm; VCC C44 2.8 mm; FB divider R50/R55 2.1 mm; COMP C45 2.4 mm — all good. Output caps C37/C38/C39 in a line at 4.1 / 6.8 / 9.8 mm from the PGND/VOUT pads (first one acceptable; ideally fan all three around the VOUT–PGND corner so each has its own short ground return). Input 10 µF C41 is 19.7 mm from VIN, parked at L2's far end — for a boost the inductor sits between it and the switch, so it is tolerable; moving it next to C42 (below the VIN pins) is the one easy improvement. L2 pad to SW pads ≈ 3 mm edge-to-edge — fine; keep SW a short wide blob. FB/COMP parts sit on the opposite side of the chip from the inductor and output caps — good.
- **IC2 MP2721 at (94.8, 92.5):** IN 1 µF C43 1.6 mm; VCC C46 1.5 mm; BST C47 1.4 mm from both BST and SW; PMID C55 2.9 mm (C49 5.1 mm); SYS C54 3.7 mm (C40 5.5 mm); BATT C50 3.2 mm; L1 4.3 mm from SW — all within reason; nudging C55 toward pins 3/5 is the only improvement. Footprint corner pads broken (item above).
- **Q1 at (116.6, 91.3):** 22 mm from IC2, 32 mm from IC1 — DC path, anywhere is fine. Gate pull-up/down R44/R48 (1206) right beside it.
- **Runs to plan copper for:** BATT from J2 to IC2 ≈ 34 mm at up to 3 A charge plus the load (wide trace or pour); +5V from C37–C39 to U1 ≈ 75 mm and to both LED drivers; USB D+/D− from FL1 (x ≈ 78) to U1 (x ≈ 221) ≈ 145 mm — fine at full speed, keep the pair together. SW7 only switches Q1's gate (via R48), so its 57 mm run carries no current.

## Mechanical

- [ ] 12 mm pins-only cap redesign: pegs ~0.2 mm under the Ø3.1 holes, ~2.4 mm stick-out; split `mount_hole_diameter` for pegs vs screws. (`cap_mount` is already pegs.) [D11, D12, repo]
- [ ] Knurl the bar's Ø10.8 main section (Bar_Vars pitch/depth/angle + on/off) or cut grooves (JLCCNC doesn't knurl). [A19, D12]
- [ ] Insert-hole side wall 0.7 mm in inserts mode (needs ≥ 1–1.5) — moot if inserts are dropped. [D11]
- [ ] Decide the bar's finish: anodising insulates, so the pogo land needs chem-film/nickel. [D4]
- [ ] Model the pogo pin in `scrollbar.FCStd` (absent) and settle the part number (P70-2300045R vs -1). [A20, D4, repo]
- [ ] After any part/cap move: run `push_board_to_kicad` and `push_cap_footprints_to_kicad` on the example board, copy cap footprints into `Mechanical/`, re-run `uv run python hardware/scripts/generate_layout/layout_porter/ai_transfer_scrollbars.py`. [D12]
- [ ] The FreeCAD scroll-bar model still has the right wheel's LED and diode the old way round (they were swapped on the board on Oct 30). Flip the pair in FreeCAD, or re-run `20261030T1230-pcb-diode_side_and_centre_leds.py` after the next push. `ai_transfer_scrollbars.py`'s table is renamed by the node-895 script (RE5/RE6, SW/LED/D 58 and 59). [nodes 898, 895]
- [ ] Latch parts against the makers' drawings: the heights used to choose them (SS-3235S-L3 6.6 mm, BTSA-L-S-8 about 7.5 mm) came from JLCPCB's part data, and the BTSA footprint and model were made in chat. [node 896]
- [x] Front spacer `= actuation_diameter` (3.8), length 1.0 is in the committed file. Re-run `check_dfm` still pending. [hand-offs]
- [ ] Trackpoint: modify the keycaps so the sensor cap clears them (Jordane's call; `pseudo-bom.md` plans corner-modified caps); choose cap variant, material, hole size; write-back script for gap/hole/outline; fix the Sensor tab (hole Ø1.80). [D6, D9]
- [ ] Bench-test the bar tilting in the encoder bore (the click pivot is untested). [D4]
- [ ] Jordane's `todo.md`: size the keyboard for the keycaps in use; design the click housings; pick a colour scheme. [repo]

## Software

- [ ] Firmware exploration (C / Rust, bare-metal, Embassy / Zephyr, ZMK / RMK) — decide when it ends; choose the bootloader (Adafruit UF2 vs ZMK/RMK path) — affects P0.18. [A14, O1, Jordane 2026-10-20]
- [ ] IS31FL3733 driver (none exists in either repo); plan the encoder inputs — 12 channels for 6 encoders once node 895 is in (20 before). [A8, A13, repo]
- [ ] Charger setup at boot: write the MP2721 charge current for the chosen cell, then either kick or disable its watchdog. Read CC1/CC2 on AIN6/AIN7 and write the input current limit (REG01h), or a USB-C charger without D+/D− signalling stays at 500 mA. [power check 2026-10-20, node 898]
- [ ] Cap the LED drivers' global current in firmware (about 240 of 255 keeps the red die inside its 40 mA peak rating with tolerance). [node 899]
