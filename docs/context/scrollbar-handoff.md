# Hand-off

Written 2026-10-16 for the next chat, updated 2026-10-17 (see "Done on 2026-10-17"). It replaces the 2026-10-12 version.

The project is `scrollbar.FCStd`, a parametric FreeCAD 1.1.3 model of the clicking scroll bar. Master bodies are shown through links, and VarSets hold every value. It pushes component positions and the two cap footprints one way into `example_scrollbar.kicad_pcb`. The older working doc "Scroll Bar Refactor — Working Doc" (claude.ai/code/artifact/067fa643-67c2-409b-ba1f-37bb6d246e58) still holds the original decisions and VarSet history; this page says where things stand now. Board work (mounting holes, outline) has its own hand-off: `claude/board-outline-handoff.md`.

## Done on 2026-10-17

1. **Roller length is the one input.** `Bar_Vars.main_length` = 12.1 (option B) is typed, no longer a formula. Downstream values follow from it:
   - `Places_Vars.cap_y = Bar_Vars.main_length + Bar_Vars.angled_shaft_length + Bar_Vars.front_spacer_length + bar_gap − Parts_Vars.encoder_hex_face_y`
   - New `Places_Vars.assembly_length = cap_y + Cap_Vars.cap_length` (≈ 26.3, encoder bore to the cap's far end).

   Done by `roller_length_input.py`, which Jordane ran.
2. **One lever variant per side on the Slack board:**
   - **Left (RE9):** middle click (Lever class 2, `B2-…`), SKQGAKE010, plain cap.
   - **Right (RE10):** end click (Lever class 3, `B1-…`), TC-1109-C-E, switched cap.
3. **Transfer done.** `ai_transfer_scrollbars.py` placed all 8 parts on `slack.kicad_pcb` exactly where the example board has them. It's plain Python, run with `uv run python hardware/scripts/generate_layout/layout_porter/ai_transfer_scrollbars.py`.
   - It finds the caps by their footprint, because they exist only on the board.
   - It checks each part's pads match the example part's.
   - It needs the Slack board in KiCad 10.0's format and committed in git.
4. **Cap footprints:** they live in `v1-electronics/mechanical/` (library nickname `Mechanical`), in KiCad 10.0 format. Their pads are now 3.9 mm on the 3.1 mm holes; the old 2.6 mm pads left no copper.
5. **The push macros now:**
   - `push_cap_footprints_to_kicad` makes pad = drill + 0.8 (`RING` 0.4) and turns curved outlines into straight runs within 0.005.
   - Both push macros write only the example board and only read KiCad 10.99's format.
   - `push_board_to_kicad` refuses to turn a footprint.

## Where things stand

The cap and switch phase is done. The latest FreeCAD file is the one Jordane uploaded on 2026-10-16 at 17:04 (after `split_spacers_move_switch`, with the TC-1109-B-D swapped in), plus the roller-length change. Its last `check_dfm` run (17:10) is clean except the known limits below.

Done on 2026-10-16, in order (all run and confirmed on his FreeCAD):

1. `remove_cap_lips` — caps off the attachment lip; sketches on origin planes; `Cap_Vars.end_wall`, `cap_length`.
2. `thumb_cuts` — Thumb Curve, Thumb End Bevel, Thumb Corners in both caps.
3. Lever 3 switch → XKB **TC-1109-B-D** (height code D, 5.0; travel 0.25). Coloured STEP made; Jordane swapped it in.
4. `cap_dfm_fixes` (option "B", what he wanted):
   - Back spacer Ø6.4 (`Bar_Vars.spacer_step` 1.3), length 1.8, with "Spacer End Bevel" 1.0 (= `cnc_cliff_radius − spacer_gap`) on its cap end.
   - Each cap keeps the cliff that holds the spacer; entrance and channel 0.2 clear all round (`Cap_Vars.spacer_gap`), spacer 0.2 clear of the cliff.
   - PartDesign Fillets with descriptive names: CNC Corners, Spacer Cliff (R1.2), Switch Opening End (R1.2), Bar Channel End (R1.25), LED/Diode Pocket (R0.6). The radii are in Cap_Vars (`cnc_cliff_radius`, `cnc_corner_radius`, `cnc_channel_end_radius`, `cnc_pocket_corner_radius`); `spacer_reach` is 0.1.
   - Cap top raised to keep `top_wall` (now 1.6) over the entrance; LED/diode pockets moved before the pegs/insert holes so their edges don't depend on `cap_mount`.
   - `plain_actuation_gap = cnc_channel_end_radius − spacer_gap`.
5. `split_spacers_move_switch`:
   - `Bar_Vars.front_spacer_diameter` / `back_spacer_diameter`; `spacer_diameter` deleted.
   - `Bar_Vars.actuator_shift` (0.6) moves the following 0.6 toward the caps' far end: the switch (Part007 placement), the actuator end (Pad026), the switch opening (Pocket003), the plain channel (Pocket005) and `Cap_Vars.body_length`. The plunger is 0.23 clear of the spacer bevel and 0.12 from the bar end.
6. `manufacturability_check.py` (his `check_dfm.FCMacro`):
   - switch travel 0.25 for the switched cap;
   - hints name `back_spacer_diameter`;
   - comparisons allow 0.001 for measuring noise.

Since then Jordane changed the front spacer himself: `front_spacer_diameter = actuation_diameter` (3.8) and `front_spacer_length` 1.0. Its tooltip still says "actuation_diameter + 1.2"; fix it.

### Known DFM limits (accepted, not bugs)

- JLC FDM part size (needs 10 × 30 × 30): can't be met; drop FDM or print joined.
- Bar hex Ø1.73 vs JLC's Ø2 pin rule: set by the encoder.
- Spin 0.2 vs 0.5 for SLM, binder jet, FDM: a bigger gap breaks the click (wobble must stay ≤ travel 0.25).
- Plain cap cliff: 0.1 flat left after the R1.2 rounding (detail warning).
- PCBWay CNC corner rule not met at the plain cap's cliff and channel end (7 deep → R2.33); JLC is met everywhere.
- **Open, fixable:** insert-hole side wall 0.7 in inserts mode (needs ≥ 1 to 1.5). Move the holes in or widen the cap. Pre-existing.

## Next steps, in order

1. **12 mm pins-only cap redesign** (before ordering anything). Without threaded inserts the caps can shrink to 12 mm wide. Fix the peg fit at the same time:
   - The pegs are the same size as the board holes (3.1), so they need to be about 0.2 smaller.
   - They stick out about 2.4 mm behind the board.

   The hole layout may change, so update the cap footprints and the board afterwards.
2. **Knurl the bar** on the Ø10.8 main section (`Body005`, Pad024 "Bulk Main001"), driven by new Bar_Vars values: pitch, depth, angle, and an on/off for review. Keep the knurl inside the main length so the caps' `bar_gap` and the spin check still hold; re-run `check_dfm` (wall, detail).
3. **After any change that moves parts or caps:**
   - Run `push_board_to_kicad` and `push_cap_footprints_to_kicad` on the example board. The example board stays in 10.99 format and opens only in the nightly.
   - Copy the cap footprints into `mechanical/`. The transfer script no longer writes them; keep 3.9 mm pads and the 10.0 header.
   - Re-run `uv run python hardware/scripts/generate_layout/layout_porter/ai_transfer_scrollbars.py`.

## Files the new chat needs

Attach these again; uploads don't carry over.

- `scrollbar.FCStd`, the latest.
- `example_scrollbar.kicad_pcb` and `slack.kicad_pcb`.
- The push macros `push_board_to_kicad` and `push_cap_footprints_to_kicad`, `check_dfm.FCMacro` (the manufacturability_check.py from 2026-10-16 with `EPS`), and `ai_transfer_scrollbars.py`.
- `TC-1109-B-D.step` (coloured) and the TC-1109-B-D datasheet, if switch geometry comes up.

## How Jordane works

- Concise, plain language, nothing assumed; explain why a method works.
- Macros as `.py` (he renames them `.FCMacro`), run on a **copy** in FreeCAD 1.1.3 on his Mac; he pastes the Report view back.
- Macro style: steps that print `ok`/`FAIL`, one transaction that undoes everything on failure, checks with `cap_mount` on both pegs and inserts.
- Values from VarSet formulas, never hardcoded; every new value gets a tooltip, every new feature a descriptive Label and a Label2 description. PartDesign workbench.
- Ask before re-homing or restructuring anything he didn't ask for; offer options with a picture when the look changes.
- Never read CAD files into the chat; query them with short scripts. The sandbox has OCP (cadquery-ocp) for reading the `.brp` shapes inside an unzipped FCStd and STEP files; it has no FreeCAD and can't download it.
- Lowest-token approach; throwaway scripts minimal.

## Facts that cost us time

- In the switched cap's own frame +y is toward the cap's far end, which is global −y (Part005 is turned 180°); that's why Part007's y formula subtracts `actuator_shift`.
- The caps' entrance is a U-slot open at the bottom. Its walls run straight down (3.5 in the switched cap, 7 in the plain cap), so a cliff or step has real vertical inside corners that CNC must round.
- A corner rounding needs both faces longer than its radius. The cliff's ledge (`spacer_step`) and the entrance (`back_spacer_length − bar_gap + spacer_gap` = 1.5) must both exceed `cnc_cliff_radius`.
- The same bar (`Body005`) goes into both caps, so the back spacer and its bevel are sized by the harder (plain) cap.
- PartDesign Pad/Pocket in 1.1 has no "TwoLengths"; look option names up with `getEnumerationsOfProperty`.
- VarSet cycles: Cap_Vars already reads Bar_Vars, so Bar_Vars must never read Cap_Vars.
- TC-1109-B-D: plunger Ø2.44, top at 5.0 above the board. Its STEP uses the same origin as the old C-E model (Y up), so it drops into the old placement.
- KiCad's pad and text angles are stored already turned by the footprint's rotation. Changing only a footprint's rotation leaves its pads turned wrong; turn them by the same amount.
- Inside an SKQG, the top two pads (1, 2) are one piece of metal, and so are the bottom two (3, 4). A 2-pin switch symbol needs the footprint's pads numbered 1, 1, 2, 2 by row.
