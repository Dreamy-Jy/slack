# Facts that cost us time

Gotchas learned the hard way, grouped by tool. Read before scripting or advising in that tool. Sources in brackets are read-notes chat IDs, history nodes, or the hand-offs.

## nRF52840 / electronics

- With 5 V on VDDH (high-voltage mode) the chip caps *external* current — all GPIO currents plus anything drawn from the VDD pin — at 5 mA when TX > +4 dBm, 25 mA at ≤ +4 dBm (PS §5.3.8.2, footnote 11). It's buried in the POWER chapter, not in the current-consumption tables. [A12]
- In HV mode VDD is an output (REG0) and defaults to 1.8 V until firmware writes UICR.REGOUT0; GPIO logic-high equals that level. Pull-ups must reference the same rail or I²C high levels won't match. [A5, C1]
- PSELRESET reset value is 0xFFFFFFFF = P0.18 is plain GPIO. A DevZone-observed 0x12 is what the SDK/bootloader writes, not the silicon default. The Adafruit UF2 bootloader hex writes 0x12 (P0.18 becomes nRESET, needed for double-tap DFU). [A14]
- "Standard frequency I/O" is Raytac wording; Nordic only marks pins as "low frequency I/O only" (< 10 kHz, near the radio). Those pins are fine for encoder channels; keep I²C/SPI off them. [A5, A13]
- An IS31FL3733 always has one of its 12 rows on, with up to 16 outputs sourcing at once, so its **supply** current is the full 16 × output current all the time (0.61 A per chip at 38 mA). Only each LED's average is divided by 12. This corrects the earlier note here, which divided the supply current too. Output current = 840 / R_EXT × GCC / 256 mA. [E3, D13, corrects A3]
- Lumissil never documents SYNC across different part numbers; an earlier "it isn't possible" claim had no source. [A9]
- Boost converters can't regulate when Vin ≥ Vout; a synchronous boost passes Vin through (minus the FET drop). [A6]
- TPS61288 EN has an internal ~1 MΩ pull-down: default off. On the schematic it is tied to V_IN_TPS, so the boost is always on. [A7, C1]
- Inside an SKQG tact switch the top two pads (1, 2) are one piece of metal and so are the bottom two (3, 4); a 2-pin symbol needs the footprint numbered 1, 1, 2, 2 by row. On the board this makes SW8 tie RESET to DGND and SW62 read as always pressed until fixed. [hand-offs, D12]
- A schematic review from a PDF rendering was wrong on five "critical" points; only a netlist trace of the real `.kicad_sch` files was right. [C1]
- In a split KiCad project all sheets share one reference namespace: a bare `SW1` for an LED collides with the switch `SW1`, hence `LED<n>`. [C2]
- The IS31FL3733's current-set resistor applies to all colours: 13 kΩ overdrives the red die (40 mA max) while white/green/blue allow 75 mA. [D10]
- Two IS31FL3733s scan on their own clocks, so their peaks can coincide: add the two supply currents, don't average them. Joining SYNC lines up the timing but does not prevent the overlap. [D13]
- The TPS61288's VCC pin is an internal regulator's output at about 4.8 V and needs more than 1 µF of *real* capacitance there. A 6.3 V 0402 "2.2 µF" keeps well under that; pick 10 V or more and read the DC-bias curve. [E2]
- The TPS61288's switch limit is fixed at 15 A (no pin to lower it) and TI wants the inductor to saturate above it. That is why L2 is 10 × 10 mm even though the keyboard draws about 4 A peak; a smaller inductor means a different boost chip. [E2]
- MP2721 input current limit: REG01h IIN_LIM defaults to 500 mA and the chip updates it itself from D+/D− detection (AUTODPDM = 1): data port or unknown 500 mA, charging port 1.5 A, wall charger 2 A. It never reads the CC lines, so a USB-C charger with no D+/D− signalling stays at 500 mA until firmware reads CC and writes the register. Claude first said the limit stays at 500 mA until firmware acts — wrong for wall chargers. [E3]
- Alps gives "H" as the body height: the SPEF110100's 6.9 mm body carries a plunger that stands 14.6 mm above the board. Heights in JLCPCB's part data are no better; read the drawing. [E6]
- A common-mode choke's two windings and a USBLC6's two channels are interchangeable, but only as a whole: both ends of a channel must move together. Crossing the pair on one side only swaps D+ and D−. [E5, node 897]

## KiCad

- KiCad 10.0 board format: a footprint's place is `(at x y angle)`; pads and texts store their position in the footprint's frame but their angle already turned by the footprint's rotation — moving a footprint by text means adding the delta to every `(at x y a)`, normalised to (−180, 180] and rounded to 1e-6; `fp_line`/courtyard/model are local; keep-out zones inside footprints are in board coordinates. 10.99 uses a `(transform …)` block instead and stores those zones in the footprint's frame. [B4, hand-offs]
- Rotation (y down): x' = x·cos a + y·sin a, y' = y·cos a − x·sin a. [hand-offs]
- Never save `slack.kicad_pcb` in the 10.99 nightly: it rewrites the file in a format stable 10.0 can't open. Nightlies after 2026-10-08 can downgrade with `kicad-cli pcb downgrade`; `downgrade_to_kicad10.py` does it by text. The nightly also dropped SWIG `pcbnew` (gone in KiCad 11). [D12]
- Stable 10.0 (Homebrew) still has the pcbnew Python module (bundled python at `/Applications/KiCad/KiCad.app/Contents/Frameworks/Python.framework/Versions/Current/bin/python3`, no stubs). `pcbnew.LoadBoard` returns None on a bad path (`'NoneType' object has no attribute 'FindNet'`): resolve the board path relative to the script. [B4, D13]
- F8 (Update PCB from Schematic): don't tick "Delete footprints with no symbols" — it would delete the two trackpoints and the two scroll caps, which exist only on the board. Board-only parts (mounting holes, caps) are marked as such so F8 doesn't flag them. KiCad re-annotates `LED??` on F8. [hand-offs, B4, D13]
- A `.kicad_sch` holds each reference twice (the `Reference` property and `(instances … (reference))`); rename chains must look up each symbol by its current ref, not text-replace. `kiutils_kicad` 0.3.0 can set the property but not the instances block (KiCad reverts a half-rename), has no symbol-delete API, and its "lossless" writer still perturbs lines; `kiutils-rs` can't serialise `ast_mut()` edits; kiutils (Python) re-serialises and lags the format. Edit the text or the `kiutils_sexpr` CST directly. [C2, C3, B4]
- Real vs ergogen-generated footprints are told apart only by the `(path "…")` field; references and values collide (both have D1, LED1). Deleting a footprint block must also drop its preceding `\n\t`. [B4]
- "Plated board edge" in Board Setup only feeds the Gerber job and board characteristics; the 3D viewer never renders it; real plating needs copper to the edge and an `edge_clearance` rule, and 3–5 mm unplated gaps. [B4, D13]
- A `gr_poly` on Edge.Cuts accepts `(arc start mid end)` points, so one polygon can hold true curves; separate line/arc pieces can gap when hand-edited; inside corners ≥ 1 mm for the router. [D13]
- Switch courtyards 19 × 19 on a 19.05 pitch touch each other: nothing fits between keys. The scroll roller and the SSSS top switches have no courtyard; RE9/RE10's origin is 2.5 mm off the cap axis. [D13]
- Courtyard "holes" don't block copper; a keep-out area is the wrong tool for a courtyard overlap — use a courtyard hole inside the courtyard. [D11]
- The `Mechanical` library (capital M) lives in `v1-electronics/mechanical/`. Jordane's ALPS footprints come as legacy `.mod`. [hand-offs, D12]
- KiCad 10.99's geometric constraint solver acts only on PCB_SHAPE graphics and dimensions, never footprints, pads or tracks (verified in `constraint_builder.cpp`). Clipboard coordinates are relative to the clipboard origin, not the board. [D4]
- KiCad STEP models often float 0.06–0.19 above the board; vendor STEP bores can differ from the drawing (EC10E draft 2.4° vs 3°). [D4]
- ngspice via KiCad: `.probe p(…)` power probes plus PSpice compatibility mode crash this build; `spinit`/`ivlng.so` errors on macOS are noise; `Circuit: *` is the startup placeholder. [C5]
- KiCad's SMD footprint names put the imperial size first: `R_0402_1005Metric` is the 0402; `R_01005_0402Metric` is an 01005 and `R_0201_0603Metric` an 0201. Four resistors on the board carry the wrong one. [E2, node 898]
- KiCad's DRC stops listing a violation type at 199 entries, and at 499 for clearance errors and for unconnected items. Exact 199s and 499s in a report are caps, not counts (the Oct 17 report had 499 clearance and 199 + 199 silk; the Nov 5 one 499 unconnected and 199 silk overlaps). The real number of unrouted connections comes from `pcbnew`: `board.GetConnectivity().GetUnconnectedCount(True)` — 1,090 at e366ca4. [node 895]
- For the LEDs a schematic symbol is a driver slot and a board footprint is a place under a key. Renumbering therefore renames the symbols and gives each footprint the link and nets of the symbol that now has its name, without moving anything. [node 895]
- KiCad writes tracks ordered by net, and numbers nets in order of first appearance in the file. Deleting the first part on a net makes that net's tracks move inside the file at the next save: file order only. [node 895]
- `kicad-cli` has no "Update PCB from Schematic". To know what F8 would do, export the netlist and compare every pad's net, pin name and pin type with the board, and run DRC with schematic parity. [node 895]
- A schematic symbol can join pins inside itself (`jumper_pin_groups`): D0 joins pins 1–6 and 3–4, FL1 joins 2–3 and 1–4. A wire-by-wire trace that ignores this splits the USB nets in two. [node 895]
- A courtyard only governs part-to-part spacing; tracks and vias ignore it. JLCPCB wants 1.0 mm between a QFN and a small passive (0402 to 0402 is 0.15 mm), which a tight courtyard no longer enforces. [E4, node 896]
- U1's antenna keep-out zones belong to the footprint and list only F.Cu and B.Cu; on the 4-layer board the inner layers need adding by hand. [node 895]
- The single-use board scripts (`ai_*.py` in `scripts/electronics_migrations/`) each expect the board as it was on their day (references, guide outlines on User.3). After the node-895 renumbering the older ones point at the wrong parts; treat them as records. [node 895]

## ergogen

- ergogen never mirrors a footprint, only rotates; `adjust.resist: true` applies the same shift/rotate in each hand's own frame — the tool for cancelling a footprint's internal offset on both hands. [B2, B3]
- `padding` = the gap above that key (so a per-key margin goes on the row below and the key itself); `key.rotate` accumulates per column (use `key.adjust.rotate` for part orientation); units must be defined before first use; a `*pinky_home` filter matches both hands; `--debug` for `points/points.yaml`; custom footprints only via the CLI folder bundle (the web UI has built-in + ceoloide + infused-kim only). [B2, B3]
- Footprint params named r/x/y/at/ref collide with ergogen fields → silently unconnected pad; use long names. KiCad 8 footprints can't hold dimensions; keepouts emitted as board zones on Dwgs.User aren't DRC-enforced. `expand:` on a many-shape outline produced garbage. ergogen → KiCad coordinates: (x, −y, r). [B2, B3]

## FreeCAD (1.1.3, PartDesign + VarSets)

- VarSet cycles: Cap_Vars already reads Bar_Vars, so Bar_Vars must never read Cap_Vars; masters that read board placements while boards read masters also cycle — boards read Places_Vars and are moved via the VarSet, never dragged. [hand-offs, D11, D12]
- Pad/Pocket in 1.1 has no "TwoLengths"; look option names up with `getEnumerationsOfProperty`. An enum compared as text (`== <<pegs>>`) never matches; compare the index and keep the entry order. [hand-offs, D7]
- A corner rounding needs both faces longer than its radius; the switched cap (Part005) is turned 180°, so in its own frame +y is toward the cap's far end (global −y); the same bar goes into both caps, so the back spacer is sized by the harder (plain) cap. [hand-offs, D11]
- There is no "copy features to another body"; rebuild with `=VarSet.<name>` expressions. Mirrored bodies renumber edges (AdditivePipe `TopoDS: Wire`). A body's Origin is deleted with the body; labels auto-suffix (`…001`) — find features by type. [D2, D4, D11]
- App::Link lacks `getGlobalPlacement` in 1.1 (walk App::Part parents); names can't contain '*' (REF**); Length values can't be negative; a VarSet named "V" breaks `max()`; expressions need units. [D5, D6, D11]
- FreeCAD caches an edited helper module within a session; `importlib.reload` and recompute per step or a crash hides completed steps. Never `raise SystemExit` in a macro (closes FreeCAD unsaved). [D6]
- A sandbox-built `.FCStd` with hand-written colour data crashed FreeCAD on open: generate on Jordane's machine. The sandbox has OCP (cadquery-ocp) for reading `.brp` shapes inside an unzipped FCStd and STEP files, no FreeCAD, can't download it; FreeCAD 1.0.2 can't open 1.1 files. [D5, hand-offs]
- `BRepAlgoAPI_Common` can silently return wrong intersection volumes on mesh-derived shapes; cross-check with trimesh + manifold. KiCad model rotation = offset·Rz(−rz)·Ry(−ry)·Rx(−rx); Cherry's STEP is Y-up. [D6, D9]
- STEP files vary in spacing (`#n = TYPE (` vs `#n=TYPE(`); adding colour needs the full STYLED_ITEM chain; `Part.read` drops STEP colours. [D3, D5]

## Fabs / DFM

- JLC FDM minimum part size 10 × 30 × 30 can't be met by the caps; drop FDM or print joined. [hand-offs]
- PCBWay CNC corner rule (depth/3 → R2.33 at 7 deep) isn't met at the plain cap's cliff and channel end; JLC (max(0.5, depth/10 + 0.5)) is met everywhere. PCBWay MJF rules only via quote/support. [hand-offs, D11]
- JLCCNC: turned parts > 20 mm long and > Ø4; no knurling in their process list. JLCPCB's through-hole tact-switch floor is 100 gf; LCSC heat-set inserts are M2 only. [A19, D4]
- JLC3DP 8001 resin is not skin-safe; Somos WaterShed XC 11122 is (USP Class VI). Nobody prints soft-enough material at trackpoint-cap size (TPU 95A only); LSR moulding or Formlabs/Carbon elastomers. [A17, D9]
- Bare or anodised aluminium won't ground: chem-film or nickel the pogo land, anodise the rest. [D4]
- Edge plating: JLCPCB wants ENIG, no V-score, 1.0 body-to-edge, GND 0.5 past the outline; both fabs need 3–5 mm unplated gaps. [D13]

## Working with Claude on this project

- Claude's LED-brightness (mcd) thresholds and the "10–14 mounting holes" rule were unsourced; the honest answers were a lux meter + sample keycap, and a plate-bending simulation. Ask for sources. [A4, D10]
- When Claude states a restriction (SYNC, register defaults), ask where it's written; twice the claim came from a forum post or inference, not the datasheet. [A9, A14]
- "Shrink-wrap" outlines and hull/case sketches invented spiky geometry; use only the real board geometry. [D13]
- Claude silently dropped a planned step, re-attached sketches unasked, wrote a script before the map was approved, and looped on slow fix-and-rerun rounds; all were caught by Jordane. Ask first; stop after two failed fixes or a > 2 min run. [C2, D6, D11]
- Claude's first scripts were over-engineered (rglob, CLI flags, backups, 7-step plans); the right size is a few dozen lines with hardcoded paths. [B4]
- The first power notebook was 700 lines for about ten formulas and sized none of the parts that needed sizing; Jordane wrote the list himself and then his own short notebook. Start from his list of what must be decided. [D13, node 899]
- Claude changed the scroll wheels' LED and diode positions unasked (they belong to FreeCAD) and had to undo it. [E4]
- Part searches: "as short as a latching button gets" was wrong (a 6.0 mm Panasonic part existed), and one recommended part failed his fit test. Give the source of every dimension and say when it is a catalogue field rather than a drawing. [E6]
- Reading past chats with `read_conversation`: Claude's turns come back with their full tool logs (10–25 thousand tokens each). Fetch Jordane's turns one at a time (`max_turns` 1) and Claude's only where the result matters; his turns are usually every second one, but the parity flips after an empty Claude turn. Search inside one chat with `conversation_search` + `within_conversation_id` to find a decision. [node 895]
