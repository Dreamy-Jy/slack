# PCB — what's true now

Board: `slack.kicad_pcb`, the Slack keyboard's main PCB (repo github.com/Dreamy-Jy/slack, folder `hardware/v1-electronics`). One unibody board for both hands, one MCU, no split link. Checked 2026-11-05 against the committed file (tip e366ca4 "migrate schematic remove useless components", committed Nov 5), with KiCad 10.0.6 for the rule checks.

**Pending — node 895.** Two scripts delivered on Nov 5 (`20261105T1000-schematic+pcb-remove_bottom_encoders.py`, `20261105T1000-schematic+pcb-shift_references.py`) were not yet in the repo when this was written. Until they are run and committed, the references below are the repo's. What they change is in the last section.

## State

- **Format and layers.** KiCad 10.0 (`version 20260206`), edited in stable KiCad 10. Four copper layers, 1.6 mm: F.Cu 35 µm, In1.Cu 17.5 µm, In2.Cu 17.5 µm, B.Cu 35 µm. Plan (Claude's advice of Oct 27, not contradicted): In2 is one unbroken ground plane, because everything that switches is on the back and In2 is the plane next to it; In1 carries +5V, the only board-wide supply. The dielectric thicknesses in the file (0.1 / 1.24 / 0.1 mm) are placeholders, not a fab's stack-up.
- **Counts.** 424 footprints, 284 on the front and 140 on the back. 406 have a schematic symbol; 14 mounting holes, 2 trackpoints and 2 scroll caps are board-only. 591 nets.
- **Routing.** Nothing is really routed. 234 prototype track segments on B.Cu (half 0.2 mm wide, half 0.102 mm), no vias: the USB pair, +5V, V_BUS, SYS, the boost and charger nodes. No plane pours yet.
- **Keys.** Layout from ergogen (10° splay), transferred and locked. 58 Cherry ULP switches: SW1–6, 9–20, 23–34, 37–48, 51–56 and five thumb keys per hand (SW57–61, SW64–68). Scroll clicks SW62 (left, SKQGAKE010) and SW63 (right, TC-1109-C-E). Mirror line x = 221.4484.
- **Encoders.** Four Bourns PEC11S along the top edge: RE3/SW21 (164.02, 68.28) and RE1/SW7 (182.75, 71.53) on the left, RE2/SW8 (260.14, 71.55) and RE4/SW22 (278.88, 68.28) on the right, each 25 mm above a top-row key (SW5, SW6, SW9, SW10). Two Alps EC10E scroll encoders: RE9 (146.41, 171.83), RE10 (291.73, 173.24). **Four more PEC11S (RE5/SW35, RE6/SW36, RE7/SW49, RE8/SW50) are parked below the board** with their filters, diodes and LEDs — 36 footprints outside the outline, nothing else is.
- **Latches.** Ten XKB SS-3235S-L3 slide latches and four ROCPU BTSA-L-S-8 latching buttons. SW69–71 and SW80–82 above the top row (SW69/SW70 pushed apart for the on/off switch, mirrored on the right); SW72/SW73 beside SW34 and SW78/SW79 beside SW37, standing on end; buttons SW74–SW77 above thumb keys SW60, SW61, SW64, SW65.
- **LEDs and diodes.** 96 LED footprints: one per switch plus 14 spares in two columns of seven beside the centre line (x 218.317 and 224.58, y 139.8 to 165.6). Every key has the same pair: LED, then its diode 2.45 mm along the LED's +x, turned 90°, the diode on the outer side of the board. The scroll wheels' pairs are 2.7 mm apart (placed from FreeCAD).
- **Power, all on the back, in the centre band the encoders used to fill.** USB-C J1 (208.35, 77.97) at the top, then D0 and FL1; charger IC2 (210.28, 94.73) with L1 below it; load switch Q1 (210.94, 115.35); boost IC1 (236.21, 118.07) with L2 to its left; battery connector J2 (196.06, 106.89) with thermistor TH1 beside it. On/off switch SW7 at the top left (115.04, 68.41).
- **Radio.** U1 (MDBT50Q) at (233.16, 82.13) on the back, antenna toward the top edge. Its courtyard reaches about 0.4 mm past the board edge (edge y ≈ 74.29, courtyard to 73.88). **Its antenna keep-out covers F.Cu and B.Cu only**; In1 and In2 are not in it, so plane pours would run under the antenna until that is fixed.
- **Other.** Reset button SW8 (245.91, 97.77) and programming connector J3 (220.86, 79.04) on the front. LED drivers IC3 (72.23, 141.81) and IC4 (367.87, 142.41) on the back, mirror images, each with its parts turned to the key slant. Encoder filters sit beside their encoders in one pattern per encoder type.
- **TrackPoint clusters:** unchanged since October (SW33/SW38 anchors, neighbours pulled in, sensor under the board). The sensor's back-side pads 7–10 still sit on the pegs of four switches.
- **Mounting holes:** 14 × M2, pads on DGND, board-only, at node 900's positions (none has moved).
- **Outline:** one closed `gr_poly` on Edge.Cuts; bounding box x 52.00–390.89, y 48.83–219.32 (338.9 × 170.5 mm). Version 2 (Oct 20) plus the raised top edge over the encoders (Nov 4): the H1/H2 bumps merge into a straight edge that runs 2 mm past the inner encoders, then drops vertically to the MCU cliff with 4 mm corners. 20 mm chin.
- **Through-hole parts on the back:** SW7 (Dailywell 2TED3M6RES), J2 (XT30PW-M, tight-courtyard copy), TH1; J1 is a GCT USB4105-GF-A-120.
- **Case intent:** metal base, clear cover over the open PCB, wedge, slim, no palm rests, visible edge plating; base supports after routing.

## Rules and numbers

- **Custom rules: `slack.kicad_dru`** (23 rules, each the stricter of PCBWay's 4-layer "normal process" and JLCPCB's multilayer limits). Tracks 0.127 wide / 0.152 apart outside, 0.102 / 0.127 inside; vias 0.3 hole / 0.45 pad, no buried or micro vias; via hole to track 0.254; plated pad holes ≥ 0.5 with a 0.25 ring; holes of different nets 0.5 apart; SMD pad to pad 0.15; plated hole to track 0.33; copper to edge 0.3 except DGND, which may touch the edge for plating; silk text 0.8 tall / 0.15 thick.
- **Board Setup constraints:** clearance 0.127, track 0.102, via 0.45, hole clearance 0.2, hole to hole 0.5, copper to edge 0.3.
- **Net classes — defined, nothing assigned:** Default (track 0.1, clearance 0.152, via 0.6/0.3), Power_HI (1.0, 0.2, via 0.8/0.4), Power_LO (0.4), Power_SW (0.6, 0.2), USB (pair 0.2 / 0.2, clearance 0.076). Two of these numbers are below the rule file's minimums (Default track, USB clearance). Setting them is job 2 of node 895.
- **Design load:** 1.5 A on the 5 V rail (his number, Oct 26; the sum from the datasheets is 1.3–1.4 A). Battery side up to about 2.8 A at 3.0 V.
- **Trace widths, the method to apply:** power nets by current (1 oz outer copper, 10 °C rise: 0.2 mm 0.7 A, 0.5 mm 1.5 A, 1.0 mm 2.4 A, 2.0 mm 4.0 A; inner layers about 1.7 times wider); the USB pair from the fab's impedance calculator for 90 Ω once the real stack-up is in the file; 0.2 mm for ordinary signals; converter nodes as filled shapes; about 1 A per via.
- **Spacing the fab asks for:** JLCPCB wants 1.0 mm between a QFN and a small passive. Courtyards only govern part-to-part spacing; the tight TPS61288 courtyard no longer enforces that 1.0 mm.
- **Edge plating:** JLCPCB body-to-edge 1.0 (0.5 minimum), ENIG, no V-score; both fabs need 3–5 mm unplated gaps, one at the antenna; ask for ground copper 0.5 mm past the outline. Fab not chosen.
- **LED current set:** R41/R45 22 kΩ (38 mA per output).

## Libraries and files

- Project libraries under `hardware/v1-electronics/`, by maker: `ALPS Electric`, `Alpha & Omega Semiconductor`, `Amass` (with the tight XT30 copy), `Amazon` (trackpoint sensors), `Bourns`, `Cherry`, `Dailywell`, `Diodes Incorporated`, `Dongguan Guangzhu Industrial` (DSIC01LSGET, unused now), `G-Switch. Electronic` (MS-22D28-G020, not on the board), `Harwin`, `LTST-FC12WEGBD-5A`, `Lumissil Microsystems`, `Mechanical` (scroll caps), `Monolithic Power Systems`, `Panasonic`, `ROCPU Switches` (BTSA-L-S-8 with STEP), `STMicroelectronics`, `Sprintek Cap 109`, `Texas Instruments`, `Vishay Intertech`, `XKB Connection` (TC-1109, SS-3235S-L3).
- `example_scrollbar.kicad_pcb` and `keycaps_test_assembly.kicad_pcb` are `version 20260901` (10.99 nightly only).
- Board scripts in `scripts/electronics_migrations/`, newest first: `20261105T0644-pcb-mirror_latches_for_switch.py`, `20261104T1934-pcb-top_encoders_latches_edge.py`, `20261030T1230-pcb-diode_side_and_centre_leds.py`, `20261030T1230-pcb-mcu_and_led_patterns.py`, `20261029T2217-pcb-encoder_filters.py`, `20261026T2217-pcb-power_lc_layout.py`, `20261019T0546-pcb-migrate_outline.py` (+ `slack_outline_curves_v2.json`), then the hole and first-outline scripts of node 900. All edit the board as text and expect it as it was on their day; they are records, not tools to re-run. `scripts/generate_layout/layout_porter/ai_transfer_scrollbars.py` (`uv run python hardware/scripts/generate_layout/layout_porter/ai_transfer_scrollbars.py`) is the one that is re-run.

## DRC (report of 2026-11-05, repo as committed)

1,239 violations (737 errors, 502 warnings) and 41 schematic-parity items. KiCad stops each violation type at 199 entries and the unconnected list at 499, so those two totals are floors; counted with KiCad's library the board has 1,090 unrouted connections. By cause: prototype tracks thinner than the minimum (173); the LED footprint and the LED/diode pairs (674: pads 0.10 mm apart against the 0.15 rule, mask slivers, small label text, diode labels on LED silk); the mounting holes' via rings (224); through-hole rings and gaps (38); the four board-only footprints (about 35); latch symbol pins with no pad (34); courtyard overlaps (19); silk (92); board copies that differ from the library (11). Detail in node 896. Fixing these is job 3 of node 895.

## After node 895's scripts

- 392 footprints and 374 parts: RE5–RE8 with 16 resistors, 8 capacitors and 4 diodes are gone. Nothing moves; no track changes. DRC drops to 1,223 and the unrouted connections to 1,002.
- Switches and diodes 37–48 become 35–46 and 51–82 become 47–78. So: Cherry keys SW1–6, 9–20, 23–34, 35–46, 47–52 and thumb keys SW53–57, SW60–64; scroll clicks SW58, SW59; latches SW65–78, of which the buttons are SW70–73; scroll encoders RE5 and RE6.
- LED n is under switch n. The four LEDs that lost their encoder are LED79–LED82 and stay parked below the board; with the 14 spares that makes 18 LEDs with no key. What to do with them is an open decision.
- First save in KiCad afterwards moves five V_REG0 track segments inside the file; that is file order only.
