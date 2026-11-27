# Hand-off: mounting holes and board outline

Written 2026-10-17 for the next chat. The board is `slack.kicad_pcb`, the Slack keyboard's main PCB (repo github.com/Dreamy-Jy/slack, folder `hardware/v1-electronics`). The scroll-bar FreeCAD model has its own hand-off, `claude/scrollbar-handoff.md`.

## The next chat's job

1. **Mounting holes:** choose them (screw size, plated and grounded or not, how many) and place them.
2. **Outline:** shrink-wrap the board. Replace the six placeholder rectangles on Edge.Cuts with one outline that hugs the parts.
3. **Edge plating:** Jordane wants it, made by JLCPCB or PCBWay. Look up both fabs' current edge-plating rules (layer count, minimum size, price, design rules) before designing, then pick one.

## Where the board stands (Jordane's upload of 2026-10-17, DRC run at 11:30)

- KiCad 10.0 format (`version 20260206`), edited in stable KiCad 10. **Never save it in the 10.99 nightly:** that rewrites it in a format stable KiCad can't open.
- 2 copper layers, 1.6 mm thick. 410 footprints, all on the top side. Not routed yet: no tracks or vias, 499 unconnected pads. Jordane is thinking about 4 layers (ground and noise from the PWM LED drivers and the switching power parts). That affects which fab options are available.
- No mounting holes yet.
- Outline today: six rectangles on Edge.Cuts (mm):
  - main: x 58.4–384.4, y 54.2–226.8
  - left: x 24.4–54.0, y 190.4–228.6
  - right: x 389.8–423.6, y 188.5–228.2
  - top: x 195.3–242.9, y 4.7–50.3
  - bottom: x 111.5–153.6, y 236.8–269.8, and x 199.5–238.9, y 237.0–267.8
- All the parts' courtyards together span x 29.7–417.5, y 8.0–266.1 (388 × 258 mm).
- **Radio:** U1, a Raytac MDBT50Q, sits at (216.83, 247.94), turned 180° so the antenna end faces the bottom. Its antenna keep-out (no copper on either layer) covers x 210.6–223.0, y 251.9–255.7. The antenna wants to sit at the board edge, so keep edge plating and ground copper away from it. Check Raytac's layout guidance.
- **Scroll bars:** finished and placed (details below).

### DRC: 1266 violations, 499 unconnected pads, 13 footprint errors

These matter for the outline: 104 copper-to-edge errors (board edge clearance is 0.5 mm; mostly parts that cross the placeholder rectangles) and 15 silk-to-edge warnings. Edge plating puts copper right on the edge, so the edge-clearance rules will need rethinking.

The rest is for later:

| Count | Check | What it is |
|---|---|---|
| 499 | clearance (error) | LED pads 0.18 mm apart against a 0.2 mm rule. Set the rule from the chosen fab's minimum. |
| 199 + 199 | silk overlap, silk over copper (warnings) | |
| 96 + 96 | silk text height and thickness (warnings) | small LED reference text |
| 13 | solder mask bridge (error) | mostly IC1 pads |
| 12 | hole clearance (error) | the PEC11S encoders' pads, e.g. RE2/SW8 |
| 10 | courtyards overlap (error) | |
| 8 | NPTH inside courtyard (error) | the trackpoint holes |
| 6 | shorting items (error) | IC1's unconnected duplicate pins (FB_2, VOUT_2, PGND_2, VIN_2) touch the real pads; IC2 has a copper polygon with no net touching pads 11 and 22 |
| 4 | padstack (warning) | the two scroll caps: 2.6 mm pads on 3.1 mm holes |
| 4 | net conflict (warning) | SW62's pads 3 and 4 have nets but no schematic pin, plus one pad missing Column8 |
| 4 + 3 | extra and duplicate footprints (warning) | the 2 caps and 2 trackpoints exist only on the board (REF**). Expected. |
| 2 | footprint not in library (warning) | the Sprintek trackpoint isn't in the `Amazon` library |
| 1 | footprint differs from library (warning) | J2, the XT30 connector |

## Scroll bars (finished in the last chat)

- The roller is 12.1 mm long (`Bar_Vars.main_length` in the FreeCAD model is the one input).
- **Left (RE9):** middle click. Switch SW62 = `ALPS Electric:SKQGAKE010`, plain cap `Mechanical:grounded_scrollcap`, plus LED62 and D62.
- **Right (RE10):** end click. Switch SW63 = `XKB Connection:TC-1109-C-E`, switched cap `Mechanical:switched_grounded_scrollcap`, plus LED63 and D63.
- `ai_transfer_scrollbars.py` placed all 8 parts exactly where the example board has them (checked to 0.000001 mm).
- The caps exist only on the board: no schematic symbol, reference REF**, no net. This was Jordane's choice.

## Open before ordering (not part of the outline work)

1. **SKQG wiring:** inside an SKQG, the top two pads (1, 2) are one piece of metal, and so are the bottom two (3, 4). KiCad's own SKQG footprint numbers them 1, 1, 2, 2 for that reason. On this board pads 1 and 2 carry different nets on:
   - **SW8**, the reset button: RESET is tied to DGND, so the chip would never start;
   - **SW62:** the click always reads as pressed.

   To fix it, renumber the `SKQGAKE010` footprint's pads by row (2 → 1; 3 and 4 → 2), update SW8 and SW62 from the library, then press F8. Jordane put this off because it doesn't affect placement.
2. **Scroll caps' pads:** they're 2.6 mm copper on a 3.1 mm hole, so no copper is left. Library files with 3.9 mm pads were made; update the two caps from the library.
3. **Caps have no net:** their footprints say "tie to GND". If they should be grounded, give their pads DGND on the board.
4. **12 mm pins-only cap redesign:** this may change the caps' hole layout, so do it before the board is ordered.

## Files and tools

- **Uploads don't carry over.** Attach the latest `slack.kicad_pcb` again (the DRC report is optional). Ask whether a case or enclosure design fixes where the mounting holes go.
- **KiCad:**
  - Stable 10.0 (Homebrew) for this project, which still has the pcbnew Python module.
  - A 10.99 nightly, which Jordane will build from source. It has no pcbnew Python.
  - Nightlies built after 2026-10-08 can turn 10.99 files back into 10.0 with `kicad-cli pcb downgrade`.
- **Still in the 10.99 format** (stable can't open them): `example_scrollbar.kicad_pcb`, `keycaps_test_assembly.kicad_pcb` and `.kicad_sch`.
  - The FreeCAD push macros (`push_board_to_kicad`, `push_cap_footprints_to_kicad`) only read 10.99. So the example board stays 10.99 and opens only in the nightly until they're updated.
- **`ai_transfer_scrollbars.py`** (`uv run python hardware/scripts/generate_layout/layout_porter/ai_transfer_scrollbars.py`):
  - plain Python;
  - the Slack board must be 10.0, the example board can be 10.0 or 10.99;
  - stops unless `slack.kicad_pcb` is committed in git.
- **The sandbox has no KiCad.** Read the board with a small s-expression reader (one was written in the last chat), and never paste the 3 MB file into the chat.

## How Jordane works

- Concise, plain language, nothing assumed. Explain why a method works.
- Scripts must be readable and minimal: hardcoded paths, plain Python. He runs them on his Mac and pastes the output back. Git is the undo, so commit first.
- Use the lowest-token approach: query big files with short scripts.
- He makes the layout calls (switch sides, board-only caps). Ask before changing things he didn't ask for.

## Facts that cost us time

- **KiCad 10.0 board format:**
  - A footprint's place is its `(at x y angle)`.
  - Pads and texts store their position in the footprint's own frame, but their angle already turned.
  - Keep-out zones inside footprints are stored in board coordinates.
  - 10.99 uses a `(transform ...)` block instead and stores those zones in the footprint's frame.
- **Rotation (KiCad, y down):** x' = x·cos a + y·sin a, y' = y·cos a − x·sin a.
- **Cap library:** its nickname is `Mechanical` (capital M); the files are in `v1-electronics/mechanical/`.
- **F8 (Update PCB from Schematic):** don't tick "Delete footprints with no symbols". It would delete the two trackpoints and the two caps, which exist only on the board.
