# Node 895 (head, open): remove the bottom encoders and renumber; then net properties and DRC

Dates: 2026-11-05 → open.
Previous: 896. Next: none yet — new work starts at 894.
Chat: the session of 2026-11-05 (https://claude.ai/code/session_01EY47iMNXxk1NYR5VzhQqZs), opened by Jordane for three jobs. Repo tip e366ca4 throughout. This node is open: the scripts below were delivered on Nov 5 and were not in the repo when this was written.

## What this work is

His three jobs, in his order:

1. "Remove the 4 encoders, and other unjustifiable components from the design. And consider adding a keyboard brightness slider."
2. "Select the correct properties (trace thickness, diff pair gaps, etc) for all nets on the board."
3. "Fix DRC problems related to routing, trace, component placement and the silk screen."

Done so far: the encoder removal and the renumbering that follows from it, as two scripts. Everything else is open.

## Decisions (Jordane's) and why

1. **RE5–RE8 go, their LEDs stay.** "RE5 - RE8 are the encoders we're removing, we are not removing the LEDs, we need to figure way to shift everything in the schematics and pcb while not disrupting any of the work happening." (An earlier plan from Nov 4 would have removed the LEDs and kept the names RE9/RE10; he did not want that.)
2. **The shift map, approved at the checkpoint before any script was written:** switches and diodes 37–48 become 35–46 and 51–82 become 47–78; the LED under switch n is LEDn again.
3. **LED driver order: re-pack.** Each driver lights its half's keys in key order with no gaps; the four LEDs that lost their encoder go after the keys.
4. **Scroll encoders renamed RE5 and RE6,** on encoder channels 5 and 6, same MCU pins as before.
5. **R and C numbers keep their gaps.**
6. **Script names:** `ai_*` for now; "I want to reorganize the repo at some point so we'll need to figure out a different naming scheme".
7. **Three review findings parked** "when we have a grip on the removal of the encoders": the USB polarity (he called it a hallucination — see node 897 for the netlist lines), and the two latch findings, which "are there because I haven't aligned the symbols and footprints yet".
8. **Next after the shift:** "determine what do with the excess LEDs on the board and how many and which to remove."
9. **History:** open this node, and add the work since node 900 (nodes 899–896).

## What was delivered (Nov 5)

Two scripts for `scripts/single_use/`, run in this order with KiCad closed and the repo committed: `ai_remove_bottom_encoders.py`, then `ai_shift_references.py`. Each checks everything before it writes anything, so a wrong order or a second run changes nothing.

- **Removed (32 parts):** RE5/SW35, RE6/SW36, RE7/SW49, RE8/SW50; resistors R11, R17–R25, R27–R32; capacitors C9–C16; diodes D35, D36, D49, D50. On the matrix sheet the 68 wires, 24 junctions, 8 labels and 24 power symbols that only served them go too. On the board the 32 footprints are deleted; nothing else moves and no track changes.
- **MCU pins freed:** P0.17, P0.19, P0.20, P0.21, P0.22, P0.23, P0.24, P0.25 (pads 41–46, 48, 49), each with a no-connect flag.
- **Renumbered:** SW and D as in the map; RE9 → RE5 on channel 5 (A = P0.26, B = P0.27) and RE10 → RE6 on channel 6 (A = P0.05, B = P0.28); the bus is `RotaryEncoder_AChannel[1..6]` / `BChannel[1..6]`. Scroll clicks are SW58 and SW59, latches SW65–SW78, of which the four buttons are SW70–SW73.
- **LEDs:** driver chip 1 (left) lights LED1–7, 15–21, 29–34, 41–46, 53–58, 65–71, then LED79, LED80, then spares LED511–518. Chip 2 (right) lights LED8–14, 22–28, 35–40, 47–52, 59–64, 72–78, then LED81, LED82, then spares LED521–527. LED79–LED82 are the old LED35, LED49, LED36, LED50; they stay parked below the board.
- **`ai_transfer_scrollbars.py`:** its table gets the new names (RE5/RE6, SW/LED/D 58 and 59).

**Checked in KiCad 10.0.6 on a copy:** the netlist goes from 406 to 374 parts, and all 347 nets connect the same pins as before, matched by each symbol's id. All 1,632 board pads agree with that netlist (net, pin name, pin type). ERC 52 → 52; DRC 1,239 → 1,223, the 16 fewer all belonging to deleted parts; schematic parity 41 → 41. F8 itself cannot be run outside KiCad's window, so "F8 has nothing new to offer" is inferred from the pad check.

## Facts worth keeping

- **A symbol and a footprint mean different things for the LEDs.** On the schematic an LED symbol is a driver slot (slot i of a chip is current-source line i // 3 + 1, block i % 3). On the board an LED footprint is a place under a key. So the scripts only rename the symbols, and each footprint keeps its place but takes the link and the five nets of the symbol that now has its name.
- **All eight analog-capable pins are in use.** The removal frees eight digital pins, so a brightness slider (an analog input) needs one existing signal moved to a freed pin first.
- **First save in KiCad after the scripts:** git will show five V_REG0 track segments moving inside the board file. KiCad orders tracks by net, nets are numbered in order of first appearance, and R17 used to be the first part on V_REG0. No track changes.
- **Two parts share numbers with encoder clicks:** plain SW7 is the on/off switch and plain SW8 the reset button; the encoder clicks are RE1/SW7 and RE2/SW8.
- **Excess LEDs after the shift: 18.** LED79–LED82 parked below the board (they sit on current-source line 14 of their chip), and the 14 centre spares.
- **KiCad's DRC lists are capped:** 199 entries per violation type, 499 for clearance and for unconnected items. Claude's earlier "499 unrouted connections" was the cap. Counted with KiCad's own library the board has 1,090 unrouted connections at e366ca4 and 1,002 after the scripts. The "199 silk overlaps" in the DRC report is a cap too.
- **The sandbox can run KiCad now** (10.0.6 in a chroot; recipe in `other/tools-and-files.md`): ERC, DRC with schematic parity, netlist and drawing export, Python `pcbnew`.

## Open

- Run the two scripts, open KiCad, F8 (never tick "Delete footprints with no symbols"), commit.
- Excess LEDs: how many and which to remove.
- The rest of job 1: other parts that do not earn their place; the brightness slider.
- Job 2: net classes for every net (none is assigned today). Before that: the fab's real stack-up numbers in the file (they are placeholders), then the USB pair's width and gap from them, and one load number to size the power tracks (review flag 41).
- Job 3: the DRC backlog (batches in node 896). Found while checking the files on Nov 5: U1's antenna keep-out covers only F.Cu and B.Cu — add In1 and In2 before any plane is poured.
- The three parked findings: USB polarity; the BTSA buttons' missing column pads; the slide latches' wiring on the old symbol.
- A naming scheme for scripts once the repo is reorganised.
