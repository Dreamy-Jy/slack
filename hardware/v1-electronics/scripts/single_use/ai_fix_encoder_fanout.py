# Puts the vias and short tracks of the right-hand encoder LEDs back on their pads.
# After the encoder rows were moved by hand, the tracks of H2-LED38 and its diode stayed near their old place,
# its vias stopped 5 mm short, and KiCad relabelled most of them as ground (DGND). H2-LED37's anode via also
# stayed 18 mm behind. Each one goes back to its place relative to its LED and diode, on its own net again:
# the same pattern as the other encoder LEDs. Close the PCB editor first.
# Expects the board as saved on 2026-11-27 at 08:59.
import re

BOARD = "/Users/jordanethomas/Documents/Projects/keyboards/slack/hardware/v1-electronics/slack.kicad_pcb"

# track or via (by the uuid KiCad gave it): (its net, where its points belong as (x, y) in mm).
# A track has a start and an end, a via one point.
PLACES = {
    "145c177f-03ef-4520-8be2-c7b4ce613021": ("/LED Matricies/Chip2CurrentSource13", [("204.299467", "92.024959")]),
    "30e3bff9-815f-4812-a15e-9a24d86139bd": ("/LED Matricies/Chip2CurrentSource13", [("204.29948", "140.379979"), ("204.299476", "139.180036")]),
    "6df66faa-e96e-4f0a-9873-ba41d508588d": ("/LED Matricies/Chip2CurrentSource13", [("204.299476", "139.180036")]),
    "038f55a3-f120-410f-9ef0-18cc96793174": ("/LED Matricies/Chip2SinkSwitch5", [("202.699539", "141.979959"), ("201.899472", "141.98003")]),
    "3a7b27a5-13c3-44b7-bed8-c9c0ffabd624": ("/LED Matricies/Chip2SinkSwitch5", [("203.699471", "140.980004"), ("202.699539", "141.979959")]),
    "9b7760e6-67f1-49d5-ae38-c6d897df18a9": ("/LED Matricies/Chip2SinkSwitch5", [("203.919512", "140.980014"), ("203.699471", "140.980004")]),
    "fff0afef-1584-4824-b008-68539039451b": ("/LED Matricies/Chip2SinkSwitch5", [("201.899472", "141.98003")]),
    "5bf9bf37-c122-488b-a639-09ced239f336": ("/LED Matricies/Chip2SinkSwitch6", [("203.919517", "140.679956"), ("202.49954", "140.67998")]),
    "a7ede480-12ed-4c3f-b596-a00f1c89dd9a": ("/LED Matricies/Chip2SinkSwitch6", [("202.49954", "140.67998")]),
    "040548fd-4883-47c0-a059-c58c43c7b42e": ("/LED Matricies/Chip2SinkSwitch7", [("203.699463", "140.379987"), ("203.199494", "139.879972")]),
    "364cfbd8-3b5d-4685-a052-f1f7889f690b": ("/LED Matricies/Chip2SinkSwitch7", [("203.919504", "140.379997"), ("203.699463", "140.379987")]),
    "1e234dc6-d534-47ca-95ff-5a7247358b32": ("/LED Matricies/Chip2SinkSwitch7", [("203.199494", "139.879972")]),
    "a756b426-38f3-4b4a-b29c-d38a6fb15576": ("/LED Matricies/Chip2SinkSwitch8", [("204.679464", "140.979977"), ("204.679475", "142.180036")]),
    "fcef83b7-d231-4001-a0f1-b0eddbaa48fc": ("/LED Matricies/Chip2SinkSwitch8", [("204.679475", "142.180036")]),
    "beb7defa-c48e-4115-80e9-ea4183112c6d": ("/MCU/Row3", [("206.7495", "141.38"), ("206.7205", "142.179")]),
    "37ad852f-017a-4372-966b-7a38a5cc8635": ("/MCU/Row3", [("206.7205", "142.179")]),
}

text = open(BOARD, encoding="utf-8", newline="").read()
for uuid, (net, points) in PLACES.items():
    at = text.index(f'(uuid "{uuid}")')
    a, b = text.rindex("\n\t(", 0, at), text.index("\n\t)", at) + 3
    new = iter(points)
    block, n = re.subn(r"\((start|end|at) [-\d.]+ [-\d.]+\)", lambda m: "(%s %s %s)" % ((m.group(1),) + next(new)), text[a:b])
    block, m = re.subn(r'\(net "[^"]*"\)', lambda _: f'(net "{net}")', block)
    assert n == len(points) and m == 1, uuid
    text = text[:a] + block + text[b:]
open(BOARD, "w", encoding="utf-8", newline="").write(text)
print(f"Put {len(PLACES)} tracks and vias back on their pads and nets.")
