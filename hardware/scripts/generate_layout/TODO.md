# TODO: overhaul layout generation

Status: out of date. Do not re-run these tools on the real board.

## Why

- The generated layout (`ergodox_starter/`, ergogen) and the final layout of `slack.kicad_pcb` are very different. The board was changed by hand and by the scripts in `../electronics_migrations/` after the transfer.
- The generated layout never agreed with the schematic or the PCB (references, part count, positions).
- Most of the Rust in `layout_porter/` failed and will be removed.

## What the overhaul must do

1. Make the ergogen config match the final board (keys, encoders, latches, scroll bars, thumb fan).
2. Make the generated references and parts match the schematic.
3. Keep one working transfer path from the generated layout to the board; remove the failed tools.

## Exception

`layout_porter/ai_transfer_scrollbars.py` still works and is still used (FreeCAD scroll-bar board → `slack.kicad_pcb`).
