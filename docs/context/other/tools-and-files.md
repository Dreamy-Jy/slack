# Tools and files

## Repositories

- **github.com/Dreamy-Jy/slack** — the keyboard. `hardware/v1-electronics/` (KiCad project `slack.kicad_pro/.kicad_sch/.kicad_pcb`, sheet files, `slack_rev_A.0.0/0.5/0.7.pdf`, project-local footprint/symbol libraries by manufacturer, `Mechanical/` cap footprints, `scripts/`), `hardware/v1-mechanics/` (`scrollbars/`, `keycaps/`, `pseudo-bom.md`, `todo.md`), `hardware/notes.md` (empty), `docs/` (`plan.md`, `v1-electronics-notes.md`, `charger-ic-comparison.md`, `agents.md`, `proj_mgnmt/to_do.md`, `writting/README.md`, `ai/`). 95 commits 2026-02-11 → 2026-11-05 (tip e366ca4); author Jordane only. Commit messages are `feat/fix/refactor/docs(v1 hardware): …`.
- **github.com/Dreamy-Jy/learning_rmk** — the RMK/Embassy firmware leg (see the software summary).
- Both are public: clone them at the start of a chat (`git clone https://github.com/Dreamy-Jy/slack`). A clone lives in the sandbox for that chat only.

## Versions and formats

- **KiCad:** stable 10.0 via Homebrew (`/Applications/KiCad/`), has the `pcbnew` Python module — use it for board scripts, run with KiCad's own Python. A 10.99 nightly ("KiCad Nightly.app", built from source with kicad-mac-builder) has no pcbnew Python (SWIG bindings are gone in KiCad 11) and saves files in a format stable can't open; nightlies after 2026-10-08 can downgrade with `kicad-cli pcb downgrade`. `slack.kicad_pcb` is 10.0 (`version 20260206`) and stays that way. `example_scrollbar.kicad_pcb` and `keycaps_test_assembly.kicad_pcb/.kicad_sch` are `version 20260901` (nightly only); the FreeCAD push macros read only 10.99.
- **FreeCAD 1.1.3** on his Mac, PartDesign workbench, VarSets. `scrollbar.FCStd` (`v1-mechanics/scrollbars/`), `keycaps.FCStd` (`v1-mechanics/keycaps/`).
- **ergogen** 4.2.x for the layout (`scripts/generate_layout/ergodox_starter/slack-ai-gen-starter-config.yaml` with the DESIGN INVARIANTS block; custom footprints as KiCad-8-syntax JS modules; CLI folder bundle only, the web UI can't load custom footprints).
- **uv** for Python (`pyproject.toml` + `uv.lock` at the repo root: Python 3.14, numpy, marimo, JupyterLab, kicad-skip, sexpdata, gmsh; `uv sync`, then `uv run python <script>`). Scripts are in `hardware/scripts/`; finished one-off edits are in `hardware/scripts/electronics_migrations/`, named `[YYYYMMDDTHHMM]-[schematic|pcb|schematic+pcb]-[purpose].py`; git/jj for version control (commit before any script that edits a file). The newer text-edit scripts need only plain `python3`.
- **marimo** notebooks for the power sizing: `scripts/simple_power_check.py` (his, short) and `scripts/power_check.py` (Claude's, long), layout in `scripts/layouts/`.
- **ngspice** 45.2 inside KiCad for `v1-simulations` (PSpice compatibility mode off; no power probes). `v1-simulations` is not in the repo.

## The sandbox (Claude's side)

- **KiCad 10.0.6 can be installed in the sandbox** (since 2026-11-05; recipe below). No FreeCAD, can't download FreeCAD (a FreeCAD 1.1.0 AppImage worked once for headless pre-checks; never ship a sandbox-built FCStd). Has Python with OCP (cadquery-ocp) to read `.brp` shapes inside an unzipped `.FCStd` and STEP files; trimesh/manifold for mesh checks; shapely for 2D clearance checks; a small s-expression reader for `.kicad_pcb`/`.kicad_sch` (regex over the text, split on `\n\t(footprint ` / `\n\t(symbol\n`; in 10.0 boards pad nets are `(net "name")` without a number).
- VarSet values can be read without FreeCAD: unzip the `.FCStd`, parse `Document.xml` (`<Object name="…_Vars">` → `<Property name=… ><Float value=…>`).
- Scripts that change the repo still run on Jordane's Mac; he commits. With KiCad in the sandbox, Claude can test them on a clone first and report what KiCad says.
- Reading PDFs (datasheets) works: `pdftotext`, page rasterising for tables. Some vendor pages (XKB, the FreeCAD wiki, Reddit) block fetching; use GitHub mirrors or ask Jordane to paste.

### KiCad in the sandbox (worked 2026-11-05)

The KiCad PPA, Docker Hub, flathub and conda-forge are not reachable or have no KiCad; Ubuntu's own archive is, and Ubuntu 26.10 ("stonking") ships KiCad 10.0.6. So: a small Ubuntu 26.10 tree in a folder, entered with `chroot`. About six minutes.

```
apt-get install -y --no-install-recommends debootstrap
debootstrap --variant=minbase --components=main,universe --keyring=/usr/share/keyrings/ubuntu-archive-keyring.gpg \
    stonking /opt/kc/root http://archive.ubuntu.com/ubuntu /usr/share/debootstrap/scripts/gutsy
mount -t proc proc /opt/kc/root/proc; mount --rbind /dev /opt/kc/root/dev; mount -t sysfs sys /opt/kc/root/sys
cp /etc/resolv.conf /opt/kc/root/etc/; printf '#!/bin/sh\nexit 101\n' > /opt/kc/root/usr/sbin/policy-rc.d; chmod +x /opt/kc/root/usr/sbin/policy-rc.d
chroot /opt/kc/root env DEBIAN_FRONTEND=noninteractive apt-get update
chroot /opt/kc/root env DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends kicad kicad-symbols kicad-footprints
mkdir -p /opt/kc/root/root/.config/kicad/10.0
cp /opt/kc/root/usr/share/kicad/template/sym-lib-table /opt/kc/root/usr/share/kicad/template/fp-lib-table /opt/kc/root/root/.config/kicad/10.0/
```

Work on a copy of `v1-electronics` under `/opt/kc/root/work/`, then inside the chroot:

- `kicad-cli sch erc --format json --severity-all -o erc.json slack.kicad_sch`
- `kicad-cli sch export netlist --format kicadxml -o netlist.xml slack.kicad_sch` (KiCad's own netlist: the reference for every connectivity claim)
- `kicad-cli pcb drc --format json --severity-all --schematic-parity -o drc.json slack.kicad_pcb`
- `kicad-cli sch export svg` for drawings of the sheets; `kicad-cli sch upgrade --force` / `pcb upgrade --force` re-save a file the way KiCad writes it (to see what KiCad itself would change).
- `python3 -c "import pcbnew"` works (iterating footprints from Python fails in this build; counts and connectivity work).

How a board-and-schematic script was checked with it (node 895): export the netlist before and after and compare by symbol id; compare every board pad's net, pin name and pin type with the netlist; compare the boards footprint by footprint; diff the ERC and DRC reports.

## Files to ask for at the start of a chat (uploads don't carry over)

- Board work: nothing if the work is committed and pushed (clone the repo); otherwise the latest `slack.kicad_pcb` and sheets, and his DRC report if his Board Setup severities matter.
- Scroll bar: `scrollbar.FCStd`, `example_scrollbar.kicad_pcb`, the push macros, `check_dfm.FCMacro`, `ai_transfer_scrollbars.py`; `TC-1109-B-D.step` and its datasheet if switch geometry comes up.
- TrackPoint: `keycaps.FCStd`, `keycaps_test_assembly.kicad_pcb`, `build_assembly.FCMacro`, `fc_helpers.FCMacro`, `single_use_scripts/sensor_sk8707.FCMacro`.
- Layout: the ergogen config and the footprint JS modules.
- Datasheets Jordane has used: nRF52840 PS v1.11, Raytac MDBT50Q, IS31FL3733 Rev G, MP2721 Rev 1.1, TPS61288 (SLVSFP3C), AON7423, Alps EC10E, Alps SKQG, XKB TC-1109, LTST-FC12WEGBD-5A, Samsung capacitor spec sheets, G-Switch MS-22D28-G020, ROCPU BTSA, Sprintek DS0048, Cherry MX ULP drawings (github.com/frankbenoit/Cherry_MX_ULP, pashutk/Cherry_MX_ULP). Not committed (`docs/datasheets/` doesn't exist in the repo yet; `agents.md` says that's where they go).

## Named scripts and where they live (verified against the repo)

- `hardware/scripts/electronics_migrations/`: `20261018T2332-pcb-add_mounting_holes.py`, `20261018T2332-pcb-move_mounting_holes.py`, `20261019T0335-pcb-write_outline.py`, `20261019T0546-pcb-write_outline_polygon.py`, `slack_outline_curves_chin20mm.json` (node 900); `20261019T0546-pcb-migrate_outline.py`, `slack_outline_curves_v2.json` (899); `20261026T2217-pcb-power_lc_layout.py`, `20261029T2217-pcb-encoder_filters.py`, `20261030T1230-pcb-mcu_and_led_patterns.py`, `20261030T1230-pcb-diode_side_and_centre_leds.py` (898); `20261104T1934-pcb-top_encoders_latches_edge.py`, `20261105T0644-pcb-mirror_latches_for_switch.py` (896); `20260621T1418-schematic-hier_to_bus_labels.py`, `20260619T2356-schematic-global_to_hier.py` (+ `.ipynb`), `20260505T0625-schematic-rename_leds.py`, `20260515T1504-schematic-led_matrix_rename_global_labels_rotate_leds.ipynb`. Delivered 2026-11-05 for this folder, not committed when this was written: `20261105T1000-schematic+pcb-remove_bottom_encoders.py`, `20261105T1000-schematic+pcb-shift_references.py` (895). Renamed 2026-11-30 from `single_use/` and the `ai_` prefix to `[creation date-time]-[plans changed]-[purpose]`; paths fixed for the new folder.
- `hardware/scripts/`: `power_check.py`, `simple_power_check.py`, `layouts/simple_power_check.grid.json`.
- `hardware/v1-electronics/slack.kicad_dru`: the custom design rules (node 897).
- `hardware/scripts/electronics_migrations/20260624T1759-schematic-led_ref_remap/`: Rust crate (`Cargo.toml`, `src/main.rs`).
- `hardware/scripts/generate_layout/layout_porter/`: `ai_transfer_scrollbars.py` (run: `uv run python hardware/scripts/generate_layout/layout_porter/ai_transfer_scrollbars.py`), `ai_fix_references.py`, `ai_swap.py`, `src/main.rs`, `src/bin/{layout_transfer, ai_layout_transfer, remove_thumb_keys, ai_remove_thumb_keys}.rs`, `rust-toolchain.toml`.
- `hardware/scripts/generate_layout/ergodox_starter/`: the ergogen config, eight footprint `.js` modules, `slack-starter_v1.1.kicad_pcb`.
- **`hardware/scripts/generate_layout/` is out of date (2026-11-30).** The generated layout differs from the final board and never matched the schematic or PCB. Do not re-run it on the real board (except `ai_transfer_scrollbars.py`). Overhaul parked; reasons in `generate_layout/TODO.md`.
- New part libraries since October: `Dongguan Guangzhu Industrial/` (DSIC01LSGET, unused), `G-Switch. Electronic/` (MS-22D28-G020, not on the board), `ROCPU Switches/` (BTSA-L-S-8 footprint + STEP), `XKB Connection/SS3235SL3.kicad_mod`, `Amass/AMASS_XT30PW-M_1x02_P2.50mm_Horizontal_Tight.kicad_mod`; new footprints for the AON7423, MP2721 (`QFN-22_MP2721_MNP`) and TPS61288 (`PTPS61288RQQR`).
- `hardware/v1-electronics/Mechanical/`: `grounded_scrollcap.kicad_mod`, `switched_grounded_scrollcap.kicad_mod`. `Cherry/`: `Cherry_ULP_SMD.kicad_mod` and variants, `MX6C-K3NB.kicad_sym`. `Amazon/`: `TP_Sprintek_SK8707-01-004.kicad_mod`, `TP_Lenovo_T460S_Sensor.kicad_mod`. `Sprintek Cap 109/`: cap STEPs v8B/v15/v15C.
- `hardware/v1-mechanics/scrollbars/`: `scrollbar.FCStd`, `scrollbar.step`, the four cap STEPs, `check_dfm.FCMacro`, `push_board_to_kicad.FCMacro`, `push_cap_footprints_to_kicad.FCMacro`, `example_scrollbar/`, `single_use_scripts/` (15 `.FCMacro`, listed in the mechanical summary).
- `hardware/v1-mechanics/` (top level): `DSIC01LSGET.FCMacro` + `.FCStd`, `MS22D28.FCMacro` + `MS-22D28-G020.FCStd` (switch models built by macro).
- `hardware/v1-mechanics/keycaps/`: `keycaps.FCStd`, `build_assembly.FCMacro`, `fc_helpers.FCMacro`, `single_use_scripts/sensor_sk8707.FCMacro`, `sensor_sk8707.FCStd`, `sensor_sk.FCStd`, `ulp_dactyl_keycap.FCStd/.step`, `mnhttn_keycap.step`, `OVT13_keycap.step`, `SK8707-01-004.step`, `keycaps_test_assembly/` (KiCad project), `keycaps_test_assembly.step`, `prompts/` (Overview, Phase 1 plan, Sensor, Methodology PDFs).
- Delivered in chats but **not in the repo**: `renumber_refs.py`, `downgrade_to_kicad10.py`, `transfer_layout.py`, `claude_design_review.md`, `recolor_*.py` / `color_tc1109.py`, `make_length_variants.py`, the ergogen `home_margin` config, `jumpers_to_dip.py` (he did the swap by hand).
- Artifacts (not project files): Learning Library https://claude.ai/code/artifact/9d246485-fab3-41f7-be4c-66bf24ad9a1b (tabs incl. PCB Bending Simulation, DFM checker, Mass Reduction); "Scroll Bar Refactor — Working Doc" claude.ai/code/artifact/067fa643-67c2-409b-ba1f-37bb6d246e58; "TrackPoint Keycap Gap — Working Doc" claude.ai/code/artifact/136281b8-e764-48dc-b3f5-b9b423bef6ca; bending doc claude.ai/code/artifact/e3974d0a-d198-4ebc-9d8e-7acbb96f773a; "Sensor Cap Clearance" viewer (link not recorded); this context set as a Claude Doc https://claude.ai/code/artifact/7e59b45e-4066-46a4-b543-965b21e2504e.
