"""Clean the silkscreen of slack.kicad_pcb. Only silkscreen changes: no part, pad, track or hole moves.

Every reference designator stays. Its letter height follows the longest side of the part:
up to 5 mm -> 0.8 mm, 5 to 12 mm -> 1.0 mm, over 12 mm -> 1.2 mm. Line = height / 6, at least 0.15 mm.
0.8 mm is the smallest height PCBWay prints, and JLCPCB with high-precision print.

silk_name_places.json holds, for each name: [height] or [height, x, y, angle].
x and y are in the frame of the part, in mm; the angle is on the board.

Save and close KiCad, commit, then run once.
"""
import json, re, uuid
from pathlib import Path

HERE = Path(__file__).parent
BOARD = HERE.parents[1] / "v1-electronics" / "slack.kicad_pcb"
NAMES = json.loads((HERE / "silk_name_places.json").read_text())
OX, OY = 192.3245, 15.8595  # start point of the grid
TITLE_BLOCK = '\n\t(title_block\n\t\t(title "Slack")\n\t\t(date "2026-12-30")\n\t\t(rev "A")\n\t)'
# KiCad fills in the variables from the title block (File > Page Settings)
BACK_TEXT = [("SLACK rev ${REVISION}", 160, 3, 0.45), ("${ISSUE_DATE}", 164, 1.2, 0.2)]  # text, y, height, line

s = BOARD.read_text()
assert "(title_block" not in s, "the cleanup is already on the board"


def resize(text, height):
    text = re.sub(r"\(size [^)]*\)", f"(size {height:g} {height:g})", text)
    return re.sub(r"\(thickness [^)]*\)", f"(thickness {max(0.15, round(height / 6, 2)):g})", text)


def name(m, ref):
    p = m[0]
    if ref == "REF**":  # a placeholder, not a name
        return p if "(hide yes)" in p else re.sub(r'(\n\t\t\t\(layer "[^"]+"\))', r"\1\n\t\t\t(hide yes)", p, count=1)
    height, *place = NAMES[ref]
    p = resize(p, height)
    if place:
        p = re.sub(r"\(at [^)]*\)", "(at {:g} {:g} {:g})".format(*place), p, count=1)
        p = re.sub(r"\n\t+\(justify [^)]*\)", "", p) if "mirror" not in p else re.sub(r"\(justify [^)]*\)", "(justify mirror)", p)
    return p


def key_corners():
    """Four corner marks, 0.15 mm outside the old key square."""
    lines = [((a * 7.25, b * 6.55), end) for a in (-1, 1) for b in (-1, 1) for end in ((a * 5.75, b * 6.55), (a * 7.25, b * 5.05))]
    return "".join(
        f'\n\t\t(fp_line\n\t\t\t(start {x} {y})\n\t\t\t(end {u:g} {v:g})\n\t\t\t(stroke\n\t\t\t\t(width 0.15)\n\t\t\t\t(type solid)\n\t\t\t)'
        f'\n\t\t\t(layer "F.SilkS")\n\t\t\t(uuid "{uuid.uuid4()}")\n\t\t)' for (x, y), (u, v) in lines)


def shapes(lib, block):
    """Edit the silkscreen shapes of one footprint: edit(shape) returns the new text."""
    stars = []

    def edit(m):
        p = m[0]
        if ".SilkS" not in p:
            return p
        if lib == "Cherry_ULP_SMD" and m[1] == "poly":
            return key_corners()
        if lib.startswith(("R_", "C_")):  # side lines of resistors and capacitors
            return ""
        if lib == "Raytac_MDBT50Q" and "-7.85" in p:  # U1: lines on the board edge
            return "" if p.count("-7.85") == 2 else p.replace("-7.85", "-7.6")
        if lib == "thqwgd001_mod_encoder_cap":  # 0.1 mm away from the slots
            return re.sub(r"(start|end) (-6|11) ", lambda q: f"{q[1]} {-6.1 if q[2] == '-6' else 11.1} ", p)
        if lib == "thqwgd001_mod_switch_cap":
            return re.sub(r"xy (-?)3\.7 ", r"xy \g<1>3.55 ", p)
        if lib.startswith("QFN-22_MP2721") and '"*"' in p:  # IC2: one pin 1 star, not two
            stars.append(p)
            return p if len(stars) == 1 else ""
        return p

    return re.sub(r"\n\t\t\(fp_(line|poly|text)[\s\S]*?\n\t\t\)", edit, block)


def footprint(m):
    block = shapes(m[1].split(":")[-1], m[0])
    ref = re.search(r'"Reference" "([^"]*)"', block)[1]
    if ref.startswith("TP"):  # test points show their signal name
        block = re.sub(r'\n\t\t\(property "Value"[\s\S]*?\n\t\t\)', lambda p: resize(p[0], 0.8), block)
    return re.sub(r'\n\t\t\(property "Reference"[\s\S]*?\n\t\t\)', lambda p: name(p, ref), block)


s = re.sub(r'\n\t\(footprint "([^"]*)"[\s\S]*?\n\t\)(?=\n)', footprint, s)
s = re.sub(r'\n\t\(gr_text "(?:ON|OFF)"[\s\S]*?\n\t\)', lambda m: re.sub(r"\(thickness [^)]*\)", "(thickness 0.15)", m[0]), s)
back = "".join(
    f'\n\t(gr_text "{text}"\n\t\t(at {OX} {OY + y} 0)\n\t\t(layer "B.SilkS")\n\t\t(uuid "{uuid.uuid4()}")\n\t\t(effects\n\t\t\t(font'
    f"\n\t\t\t\t(size {h} {h})\n\t\t\t\t(thickness {t})\n\t\t\t)\n\t\t\t(justify mirror)\n\t\t)\n\t)" for text, y, h, t in BACK_TEXT)
s = re.sub(r"\n\t\(paper [^\n]*\)", lambda m: m[0] + TITLE_BLOCK, s, count=1)
end = s.rindex("\n)")
BOARD.write_text(s[:end] + back + s[end:])
