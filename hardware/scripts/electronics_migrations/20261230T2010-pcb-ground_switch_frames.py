"""Connect the metal frames of the 58 key switches (Cherry MX6C-K3NB, pad 3) to ground (DGND).

- Symbol: pin 3 changes from "no connect" to "passive", in the library and in the copy inside the schematic.
- Schematic: one DGND symbol on pin 3 of each switch.
- Board: net DGND on the 5 pads of each frame. No tracks or vias.

Save and close KiCad, commit, then run once.
"""
import re, uuid
from pathlib import Path

PROJECT = Path(__file__).parents[2] / "v1-electronics"
LIBRARY, SHEET, BOARD = (PROJECT / f for f in ("Cherry/MX6C-K3NB.kicad_sym", "switch_matrix.kicad_sch", "slack.kicad_pcb"))
new_id = lambda *_: f'(uuid "{uuid.uuid4()}")'

# symbol
passive = lambda text: text.replace("(pin no_connect non_logic", "(pin passive line")
LIBRARY.write_text(passive(LIBRARY.read_text()))

# schematic: copy a DGND symbol to pin 3 of each switch
sheet = passive(SHEET.read_text())
ground = re.search(r'\n\t\(symbol\n\t\t\(lib_id "power:GND"\)[\s\S]*?\n\t\)', sheet)[0]
gx, gy = map(float, re.search(r"\(at (\S+) (\S+) 0\)", ground).groups())
number = 1 + max(int(n) for f in PROJECT.glob("*.kicad_sch") for n in re.findall(r'"#PWR(\d+)"', f.read_text()))
symbols = ""
for x, y in re.findall(r'\n\t\(symbol\n\t\t\(lib_id "Cherry:MX6C-K3NB"\)\n\t\t\(at (\S+) (\S+) 0\)', sheet):
    dx, dy = float(x) - 2.54 - gx, float(y) + 7.62 - gy
    copy = re.sub(r"\(at (\S+) (\S+) 0\)", lambda m: f"(at {round(float(m[1]) + dx, 4):g} {round(float(m[2]) + dy, 4):g} 0)", ground)
    copy = re.sub(r'\(uuid "[^"]*"\)', new_id, copy)
    symbols += re.sub(r"#PWR\d+", f"#PWR{number}", copy)
    number += 1
end = sheet.rindex("\n)")
SHEET.write_text(sheet[:end] + symbols + sheet[end:])

# board
pad_3 = r'"unconnected-\(H[12]-SW\d+-H-Pad3\)[^"]*"([\s\S]*?)"no_connect"'
BOARD.write_text(re.sub(pad_3, r'"DGND"\1"passive"', BOARD.read_text()))
