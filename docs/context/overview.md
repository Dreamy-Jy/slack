# Keyboards project — start here

Jordane is building "Slack": a unibody split-style BLE keyboard (one nRF52840 on a Raytac MDBT50Q) with Cherry MX ULP switches, per-key RGBW LEDs, 4 clickable encoders along the top edge (8 until November 2026), two clicking scroll bars, a TrackPoint sensor, and latching switches. Repo: github.com/Dreamy-Jy/slack (`hardware/v1-electronics`, `hardware/v1-mechanics`, `docs/`; his own README: "a custom plank style keyboard meant for being used while relaxing", two prototype revisions planned, experimental modules hosted there too). Firmware exploration repo: github.com/Dreamy-Jy/learning_rmk. Tools: KiCad 10 (stable + a 10.99 nightly), FreeCAD 1.1.3, ergogen, pixi, marimo notebooks, git/jj, Rust and Python. Portfolio piece for his move into embedded systems. His target (2026-10-26): the board in hand and programmed by December, built from JLCPCB basic parts wherever possible.

These docs were built from all 44 readable chats (read in full, 2026-10-19) and then checked against the committed repo (tip ba3e9c3, 2026-10-17) on 2026-10-20: the summaries state what the files contain, the history nodes carry real git dates, and `other/review-flags.md` lists what only Jordane can settle. On 2026-11-05 the work of Oct 20 – Nov 5 was added (nodes 899–895) from seven more chats and the repo at e366ca4, checked with KiCad 10.0.6; those chats were read in part, as `other/read-notes.md` records.

## What's where (all under `claude/`)

- `summaries/schematic.md`, `summaries/pcb.md`, `summaries/software.md`, `summaries/mechanical.md` — what is true now, per area, with the reasons. Read the one for the area you're about to touch.
- `history/9NN-*.md` — the linked list of work done. **Lower number = newer.** 895 is the current head (open: removing the four bottom encoders and renumbering, then net properties and the DRC backlog), 908 is the oldest. Each node: dates, what the work was, Jordane's decisions and why, files touched, state at the end, previous/next, the chats it came from. Note: by git, 905 (schematic, May–Aug) happened before 907 (parts, Jul–Aug) and 906 (layout, Aug); the numbering follows the chat grouping, not strict chronology (flag 33).
- `other/before-ordering-checklist.md` — every open item across all areas.
- `other/facts-that-cost-us-time.md` — gotchas by tool. Read before scripting KiCad, ergogen or FreeCAD.
- `other/tools-and-files.md` — repos, versions, formats, what the sandbox can and can't do (it can run KiCad 10 now: recipe there), which files to ask for, where every script lives.
- `other/review-flags.md` — the places where chats disagree, the files disagree with the chats, or a decision is still Jordane's; he settles them, then the line is deleted.
- `other/read-notes.md` — how these docs were built from the chats.
- `scrollbar-handoff.md`, `board-outline-handoff.md` — the two older hand-offs; still accurate for the scroll bar's parameters and the board's DRC state of 10-17.

## The history rule (standing instruction for every chat)

When it looks like a new piece of work has started, or the current piece has finished, **ask Jordane** whether to open or close a history node — he decides; don't open or close one on your own. A new node takes the next number down from the head (894 after 895, then 893…), gets `Previous: 895`, and the old head's `Next:` is updated. Closing a node means: fill in the state at the end, update the area summary and the checklist, and record new gotchas in the facts doc.

Node template: title with dates · Previous / Next · chats or sessions it came from · what the work was · decisions (Jordane's) and why, with "considered, not chosen" items · facts worth keeping · open items carried forward.

## How Jordane works (apply every time)

- Concise, plain language, nothing assumed; explain why a method works, not just what to do. He has a short attention span: brief answers, pictures when the look matters, cheat sheets ("change this variable") over guides. A second answer that repeats the first with more words annoys him.
- He makes the design calls. Ask before changing, re-homing or restructuring anything he didn't ask for; offer options with a picture when the look changes. He catches silent drops and unilateral choices and calls them out, sometimes bluntly.
- Claims must be sourced from datasheets, the real files or the real source code — not forum posts, not renderings, not Claude's rules of thumb. Say how each claim was checked (measured in the file, read in the datasheet, or not checked). When unsure, say so; he will ask "where is that written?". For connectivity, KiCad's own netlist export is the reference. Never invent geometry (hull sketches, shrink-wrap lobes): use only the real board. The repo is public: clone it and query the files instead of asking for uploads.
- Calculations: every value with its unit, formulas in LaTeX, each formula next to its worked numbers. Start a sizing job from his list of what has to be decided.
- Code: minimal and readable, hardcoded paths, plain Python or Rust, no CLI flags, no project scanning, no backups — git is the undo, so commit first. Throwaway scripts are a few dozen lines. Verify maps and tables before writing a script; stop at verification checkpoints for approval; don't write the script before the map is approved. Delivered scripts get an `ai_` prefix in the repo for now (he plans to reorganise the repo and choose another naming scheme); his `docs/agents.md` also asks for `ai@`/`man@` commit prefixes and `*.corrections.md` files beside generated docs.
- FreeCAD macros: delivered as `.py` (he renames to `.FCMacro`), run on a copy on his Mac; he pastes the Report view back. Steps print `ok`/`FAIL`, one transaction that undoes everything on failure, checks with `cap_mount` on both pegs and inserts. Values come from VarSet formulas, never hardcoded; every value gets a tooltip, every feature a descriptive Label and a Label2 description. PartDesign workbench. Never `raise SystemExit` in a macro.
- Never read CAD or 3 MB board files into the chat; query them with short scripts. Lowest-token approach. Uploads don't carry over between chats — ask for the files listed in `other/tools-and-files.md`.
- Don't loop on fix-and-rerun without checking in: stop after two failed fixes or a run over ~2 minutes, use smaller tests, separate required checks from slow optional ones. Side questions go in a short pre-message, the step in the main response.
- He keeps a "Learning Library" artifact (https://claude.ai/code/artifact/9d246485-fab3-41f7-be4c-66bf24ad9a1b) of Claude-written explainers; offer to add a tab when a method is new to him. He reviews working docs through artifact comments and expects replies in the artifact's own thread.
