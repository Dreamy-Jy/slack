"""Clean the text on F.Fab and B.Fab of slack.kicad_pcb. The fab does not print these layers: they are a map of the parts.

- Every part shows its name, and its value where it has a real one. No text touches the silkscreen or another text.
- Part up to 5 mm long: name 0.5 mm, value 0.4 mm. Up to 12 mm: 0.8 and 0.6. Longer: 1.0 and 0.8.
- Hidden: file and symbol names (such as MountingHole_2.2mm_M2_Pad_Via), REF**, the pin 1 stars of IC2.
- Added: names of the key switches and J2, a 14 x 12.8 mm outline for each key switch, part numbers of 6 chips.

fab_text_places.json holds [height, x, y, angle] for each text; x and y are in the frame of the part, in mm.
Save and close KiCad, commit, then run once.
"""
import json, re, uuid
from pathlib import Path

HERE = Path(__file__).parent
BOARD = HERE.parents[1] / "v1-electronics" / "slack.kicad_pcb"
PLACES = json.loads((HERE / "fab_text_places.json").read_text())

s = BOARD.read_text()
new_id = lambda: uuid.uuid4()


def text(kind, layer, place, uid=None):
    """One text on a fabrication layer."""
    height, x, y, angle = place
    mirror = "\n\t\t\t\t(justify mirror)" if layer == "B.Fab" else ""
    return (f'\n\t\t({kind}\n\t\t\t(at {x:g} {y:g} {angle:g})\n\t\t\t(layer "{layer}")\n\t\t\t(uuid "{uid or new_id()}")\n\t\t\t(effects\n\t\t\t\t(font'
            f"\n\t\t\t\t\t(size {height:g} {height:g})\n\t\t\t\t\t(thickness {max(0.06, round(height / 6, 2)):g})\n\t\t\t\t){mirror}\n\t\t\t)\n\t\t)")


def footprint(m):
    block = m[0]
    ref = re.search(r'"Reference" "([^"]*)"', block)[1]
    layer = re.search(r'\n\t\t\(layer "(.)', block)[1] + ".Fab"
    place = PLACES.get(ref, {})

    # old names and stars go
    block = re.sub(r"\n\t\t\(fp_text user [\s\S]*?\n\t\t\)", lambda t: "" if '.Fab"' in t[0] else t[0], block)

    value = re.search(r'\n\t\t\((property "Value" "[^"]*")[\s\S]*?\n\t\t\)', block)
    if "value" in place:
        new = text(value[1], layer, place["value"], re.search(r'uuid "([^"]+)', value[0])[1])
    elif '.Fab"' in value[0] and "(hide yes)" not in value[0]:
        new = re.sub(r'(\n\t\t\t\(layer "[^"]+"\))', r"\1\n\t\t\t(hide yes)", value[0], count=1)
    else:
        new = value[0]
    if "name" in place:
        new += text('fp_text user "${REFERENCE}"', layer, place["name"])
    if m[1] == "Cherry:Cherry_ULP_SMD":
        new += (f"\n\t\t(fp_rect\n\t\t\t(start -7 -6.4)\n\t\t\t(end 7 6.4)\n\t\t\t(stroke\n\t\t\t\t(width 0.1)\n\t\t\t\t(type solid)\n\t\t\t)"
                f'\n\t\t\t(fill no)\n\t\t\t(layer "F.Fab")\n\t\t\t(uuid "{new_id()}")\n\t\t)')
    return block.replace(value[0], new)


BOARD.write_text(re.sub(r'\n\t\(footprint "([^"]*)"[\s\S]*?\n\t\)(?=\n)', footprint, s))
