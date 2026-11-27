# Adds mounting hole H15, brought over from the mock board, to slack.kicad_pcb.
# It is a copy of H13 (M2, plated, DGND, locked) with a new name, place and ids.
# The mock has it at (192.45, 54.3); here x is snapped to the centre line, like H13 and H14.
# Close the board in KiCad first. To undo: delete H15.
import re
import uuid
from pathlib import Path

BOARD = Path(__file__).parents[2] / "v1-electronics/slack.kicad_pcb"

text = BOARD.read_text()
assert '"Reference" "H15"' not in text, "H15 is already on the board"

at = text.index("(at 192.324133 99.062213)")            # H13
start = text.rindex("\n\t(footprint ", 0, at)
end = text.index("\n\t)\n", at) + len("\n\t)")

hole = text[start:end]
hole = hole.replace("(at 192.324133 99.062213)", "(at 192.324133 54.3)")
hole = hole.replace('"H13"', '"H15"')
hole = re.sub(r'\(uuid "[^"]*"\)', lambda _: f'(uuid "{uuid.uuid4()}")', hole)

BOARD.write_text(text[:end] + hole + text[end:])
print("added H15 at (192.324133, 54.3)")
