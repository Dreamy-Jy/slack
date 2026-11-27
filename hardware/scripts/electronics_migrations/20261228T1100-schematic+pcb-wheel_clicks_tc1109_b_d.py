# Both scroll-wheel click switches become the XKB TC-1109-B-D (160 gf, the lighter one).
#   1. Library: TC-1109-B-D.kicad_mod is the C-E footprint with the new name. The pads are the same.
#      The 3D model is still the C-E one (0.5 mm too tall).
#   2. Schematic: H1-SW27 and H2-SW28 get the B-D footprint.
#   3. Board: H2-SW28 gets the new footprint name. It does not move.
#      H1-SW27 (was the SKQGAKE010, in the middle of the wheel) becomes a copy of H2-SW28 at the mirror place.
#      The 2 vias and 2 traces of the old H1-SW27 are deleted: through-hole pins need none.
#   4. The switch name changes in the layout generator files.
# Save the board and close KiCad first. Commit first: git is the undo. Run it once.
import re
import uuid
from pathlib import Path

HW = Path(__file__).parents[2]
PROJECT = HW / "v1-electronics"
OLD, NEW = "TC-1109-C-E", "TC-1109-B-D"
MIRROR_X = 192.3245  # the line between the two halves

# 1. library
library = PROJECT / "XKB Connection"
(library / f"{NEW}.kicad_mod").write_text((library / f"{OLD}.kicad_mod").read_text().replace(OLD, NEW))

# 2. schematic
sheet = PROJECT / "switch_matrix.kicad_sch"
sch = sheet.read_text()
for ref in ("H1-SW27", "H2-SW28"):
    at = sch.index(f'(property "Reference" "{ref}"')
    symbol = sch[sch.rfind("\n\t(symbol", 0, at):sch.index("\n\t)", at)]
    changed = re.sub(r'\(property "Footprint" "[^"]*"', f'(property "Footprint" "XKB Connection:{NEW}"', symbol)
    changed = re.sub(r'\(property "Description" "[^"]*"', f'(property "Description" "part selected: {NEW}"', changed)
    sch = sch.replace(symbol, changed)
sheet.write_text(sch)

# 3. board
board = PROJECT / "slack.kicad_pcb"
pcb = board.read_text()


def footprint(ref):
    return re.search(r'\n\t\(footprint (?:(?!\n\t\(footprint )[\s\S])*?"Reference" "%s"[\s\S]*?\n\t\)' % ref, pcb).group(0)


right, left = footprint("H2-SW28"), footprint("H1-SW27")
renamed = right.replace(OLD, NEW).replace('"part selected: TC-1109"', f'"part selected: {NEW}"')

x, y, angle = (float(n) for n in re.search(r"\(at (\S+) (\S+) (\S+)\)", right).groups())
first = [True]


def mirror(m):  # the first "at" is the part itself, the others are its pads and texts: their angle turns with the part
    if first[0]:
        first[0] = False
        return f"(at {2 * MIRROR_X - x:.6f} {y:.6f} {-angle:g})"
    return f"(at {m.group(1)} {m.group(2)} {(float(m.group(3)) - 2 * angle + 180) % 360 - 180:g})"


new_left = re.sub(r"\(at (\S+) (\S+) (\S+)\)", mirror, renamed)
new_left = new_left.replace("H2-SW28", "H1-SW27").replace("/MCU/Column12", "/MCU/Column3").replace("Net-(H2-D28-A)", "Net-(H1-D27-A)")
new_left = re.sub(r'\(uuid "[^"]*"\)', lambda m: f'(uuid "{uuid.uuid4()}")', new_left)
for keep in (r'\(uuid "[^"]*"\)', r'\(path "[^"]*"\)'):  # the part's own id and its link to the schematic symbol stay
    new_left = re.sub(keep, re.search(keep, left).group(0), new_left, count=1)
pcb = pcb.replace(right, renamed).replace(left, new_left)

OLD_VIAS = ("113.745249 144.09282", "112.693216 147.640105")  # the fan-out of the old H1-SW27
old = [item for item in re.findall(r"\n\t\((?:segment|via)\n[\s\S]*?\n\t\)", pcb) if any(via in item for via in OLD_VIAS)]
assert len(old) == 4, len(old)
for item in old:
    pcb = pcb.replace(item, "", 1)
board.write_text(pcb)

# 4. layout generator files
for name in ("ergodox_starter/tc1109.js", "ergodox_starter/slack-ai-gen-starter-config.yaml", "layout_porter/ai_transfer_scrollbars.py"):
    file = HW / "scripts/generate_layout" / name
    file.write_text(file.read_text().replace(OLD, NEW))
print("done: 2 symbols, 2 footprints, 4 old vias and traces deleted")
