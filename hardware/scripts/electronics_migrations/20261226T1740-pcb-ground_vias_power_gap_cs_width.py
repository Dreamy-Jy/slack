# Three small fixes on the slack board. Close KiCad completely first (it would save over the project file).
# Git is the undo. Run it once.
import re
import uuid
from pathlib import Path

HERE = Path(__file__).parents[2] / "v1-electronics"
BOARD = HERE / "slack.kicad_pcb"
PROJECT = HERE / "slack.kicad_pro"

board = BOARD.read_text()
project = PROJECT.read_text()

# 1. MCU (U1): one ground via beside each ground pad. Pad and via, in mm from the centre of U1
CX, CY = 190.635467, 23.730725
GROUND = [
    ((-4.65, -3.75), (-5.40, -3.55)),  # pad 1
    ((-4.65, -2.65), (-5.40, -2.65)),  # pad 2
    ((-4.80, 7.15), (-5.55, 7.15)),    # pad 15
    ((4.80, 7.15), (5.55, 7.15)),      # pad 33
    ((4.65, -3.75), (5.40, -3.55)),    # pad 55
]
assert f"(at {CX} {CY})" in board, "U1 moved"
copper = ""
for (px, py), (vx, vy) in GROUND:
    pad, via = f"{CX + px:.6f} {CY + py:.6f}", f"{CX + vx:.6f} {CY + vy:.6f}"
    copper += f'''
\t(segment
\t\t(start {pad})
\t\t(end {via})
\t\t(width 0.3)
\t\t(layer "F.Cu")
\t\t(net "DGND")
\t\t(uuid "{uuid.uuid4()}")
\t)
\t(via
\t\t(at {via})
\t\t(size 0.6)
\t\t(drill 0.3)
\t\t(layers "F.Cu" "B.Cu")
\t\t(net "DGND")
\t\t(uuid "{uuid.uuid4()}")
\t)'''
at = board.index("\n\t(segment\n")
board = board[:at] + copper + board[at:]

# 2. power line: move the left edge of the two V_IN_TPS shapes, so the gap to +5V is 0.21 mm (was 0.11 mm)
for corner in ("170.968697 49.57", "171.008697 49.57"):
    assert f"(start {corner})" in board, corner
    board = board.replace(f"(start {corner})", "(start 171.07 49.57)")

# 3. net class of the CS lines (LED_Anode): 0.2 mm traces. The SW classes stay at 0.3 mm
cs_class = re.search(r'\{[^{}]*"name": "LED_Anode"[^{}]*\}', project)
wide = '"track_width": 0.3'
assert wide in cs_class[0]
project = project.replace(cs_class[0], cs_class[0].replace(wide, '"track_width": 0.2'))

BOARD.write_text(board)
PROJECT.write_text(project)
print("added 5 ground vias, trimmed V_IN_TPS, set LED_Anode to 0.2 mm")
