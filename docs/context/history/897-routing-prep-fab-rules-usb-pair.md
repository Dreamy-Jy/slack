# Node 897: routing prep — part fixes, fab rules, the 4-layer setup, the USB pair

Dates: 2026-10-31 → 2026-11-02 (git: 6539e89 "Fix component footprints and symbols ahead of power system routing" Oct 31; 467f7b8 "draft usb differential pair wiring" written Oct 31, committed Nov 2).
Previous: 898. Next: 896.
Chat: E5 "KiCad power routing aesthetics" (40 turns). All 20 of Jordane's messages read; Claude's replies read only around the USB pair (see `other/read-notes.md`). The rule values below come from the committed files.
Closed. Written 2026-11-05 as a backfill.

## What this work was

He started routing the power system and wanted it to look good. That ran straight into three blockers: the USB pair would not route, a footprint was wrong, and KiCad's clearances did not match what the fabs can make. So the board setup was rebuilt before any real routing.

## Decisions (Jordane's) and why

1. **Say how each claim was checked.** "Explain why a suggestion was made, and depth at which you verified it." Answers in this chat mark each point as measured from the file, read in the docs, or not checked.
2. **Board setup that both fabs can build.** "I want a board setup that is compatible with JLCPCB and PCBway", later sharpened: the board settings should match both fabs' capabilities and checks for a 4-layer board. Result, all in 467f7b8: `slack.kicad_dru` (23 custom rules, each value the stricter of PCBWay's KiCad rule pack for the 4-layer "normal process" and JLCPCB's multilayer limits), the Board Setup constraints, and five net classes.
3. **Four layers, 1.6 mm:** F.Cu 35 µm / prepreg 0.1 mm / In1 17.5 µm / core 1.24 mm / In2 17.5 µm / prepreg 0.1 mm / B.Cu 35 µm. "so we're doing a 4 layer board."
4. **USB clearance lowered** after "the clearance on the USB line are two … big, I can't route".
5. **Parts fixed before routing (6539e89):** the AON7423 footprint (he insisted twice on the corner notch in the big drain pad and on the pad being no wider than the row of small pins), the MP2721 symbol and footprint (pins 1, 6, 11, 17 and 22 are real custom-shaped pads now, no loose copper polygons), the TPS61288 symbol and footprint.
6. **The USB pair.** He found why it would not route: "the differential parts need to cross each other so KICAD won't rout them … find a way to make the orientation of the differential pair such that they align or have them cross." Measured on that day's board, the pair keeps one handedness from J1 through D0 and FL1 into IC2; only the branch to U1 is reversed. Options drawn for him: A swap FL1's two windings on the schematic (recommended); B swap D0's two channels; C route from J1's B6/B7 pads; D let the short IC2 branch take the twist through one via per net; and, for KiCad's pair tool at IC2, E turn IC2 to 0° or 90°, F make the pair 0.2 mm wide with a 0.2 mm gap, G make the corner polygons real pads. He then crossed the two wires between J1 and D0 on the power sheet and routed a prototype pair (467f7b8).

## Facts worth keeping

- **Rules in `slack.kicad_dru`:** tracks 0.127 mm wide and 0.152 mm apart on outer layers, 0.102 / 0.127 inside (PCBWay is the stricter fab here); vias 0.3 mm hole, 0.45 mm pad, no buried or micro vias; via hole to track 0.254; plated pad holes ≥ 0.5 mm with a 0.25 mm ring; slots 0.5 mm plated, 0.8 mm not; holes of different nets 0.5 mm apart; SMD pad to pad 0.15 (JLCPCB is the stricter one); plated hole to track 0.33; copper to the board edge 0.3 mm, except DGND which may touch the edge for plating; 0.2 mm clearance for the two heavy power classes; silk text 0.8 mm tall and 0.15 thick, silk to pad 0.15.
- **Board Setup constraints:** minimum clearance 0.127, track 0.102, via 0.45, hole clearance 0.2, hole to hole 0.5, copper to edge 0.3.
- **Net classes exist but no net is assigned to any of them:** Default (track 0.1, clearance 0.152, via 0.6/0.3), Power_HI (1.0, 0.2, via 0.8/0.4), Power_LO (0.4), Power_SW (0.6, 0.2, via 0.8/0.4), USB (pair 0.2 wide / 0.2 gap, clearance 0.076). The USB clearance is below both fabs' minimum and the Default track width is below the outer-layer minimum; job 2 of node 895 sets these properly.
- **Edge plating note in the rule file:** tell the fab the edge is plated, ask for the ground copper to run 0.5 mm past the outline, leave 3–5 mm unplated gaps including one at the antenna.
- **Swapping a channel is not the same as crossing two wires once.** Options A and B work because both ends of a winding or channel move together, so D+ still reaches D+. One cross on one side swaps the polarity instead.

## Open after this node

- **USB polarity — disputed.** KiCad's netlist of e366ca4 puts J1's D+ pins (A6, B6) on `/MCU/USB.D-` with U1 pin 34 (D−) and IC2 pin 20 (D−), and J1's D− pins (A7, B7) on `/MCU/USB.D+` with U1 pin 35 and IC2 pin 21. Claude reported this on Nov 5; Jordane called it a hallucination and parked it. Check: on the power sheet, click the wire on J1 pin A6 and read the net name.
- No net is in a net class; the prototype tracks are 0.102 and 0.2 mm wide.
- Fab not chosen; the edge-plating order notes.
