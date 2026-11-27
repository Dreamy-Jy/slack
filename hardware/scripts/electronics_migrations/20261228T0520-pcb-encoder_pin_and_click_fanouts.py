# Step 3 of the fan-out move: two fan-outs that slack_mock.kicad_pcb does not have.
#   1. Encoder push switch (pins D1 and E1): one via 2 mm from each pin, toward the middle of the encoder, on all 4 encoders.
#      The new vias and traces join the group of their encoder, so the group still moves as one.
#   2. Left scroll-wheel click switch H1-SW27: one via 1.3 mm outside each of its two left pads.
#   The right click switch H2-SW28 has through-hole pads. It needs no via.
# Run steps 1 and 2 first. Save the board and close KiCad first. Commit first: git is the undo. Run it once.
import math
import re
import uuid
from pathlib import Path

BOARD = Path(__file__).parents[2] / "v1-electronics/slack.kicad_pcb"
main = BOARD.read_text()

# part: {pad: where its via goes, in mm from the centre of the part}
VIAS = {
    "H1-RE1": {"D1": (-2.5, -5.0), "E1": (2.5, -5.0)},
    "H1-RE2": {"D1": (-2.5, -5.0), "E1": (2.5, -5.0)},
    "H2-RE1": {"D1": (-2.5, -5.0), "E1": (2.5, -5.0)},
    "H2-RE2": {"D1": (-2.5, -5.0), "E1": (2.5, -5.0)},
    "H1-SW27": {"1": (-4.4, -1.85), "2": (-4.4, 1.85)},
}

new = ""
for ref, vias in VIAS.items():
    block = re.search(r'\n\t\(footprint (?:(?!\n\t\(footprint )[\s\S])*?"Reference" "%s"[\s\S]*?\n\t\)' % ref, main).group(0)
    x, y, angle = (float(n or 0) for n in re.search(r"\(at (\S+) (\S+?)(?: (\S+))?\)", block).groups())
    a = math.radians(angle)
    on_board = lambda u, v: (x + u * math.cos(a) + v * math.sin(a), y - u * math.sin(a) + v * math.cos(a))
    ids = []
    for pad, via in vias.items():
        u, v, net = re.search(r'\(pad "%s" [\s\S]*?\(at (\S+) (\S+?)[ )][\s\S]*?\(net "([^"]*)"\)' % pad, block).groups()  # the first pad with this name
        (px, py), (vx, vy) = on_board(float(u), float(v)), on_board(*via)
        ids += [str(uuid.uuid4()), str(uuid.uuid4())]
        new += (f'\n\t(segment\n\t\t(start {px:.6f} {py:.6f})\n\t\t(end {vx:.6f} {vy:.6f})\n\t\t(width 0.3)\n'
                f'\t\t(layer "F.Cu")\n\t\t(net "{net}")\n\t\t(uuid "{ids[-2]}")\n\t)'
                f'\n\t(via\n\t\t(at {vx:.6f} {vy:.6f})\n\t\t(size 0.6)\n\t\t(drill 0.3)\n\t\t(layers "F.Cu" "B.Cu")\n'
                f'\t\t(net "{net}")\n\t\t(uuid "{ids[-1]}")\n\t)')
    # the group that holds this part takes in the new copper
    part_id = re.search(r'\(uuid "([^"]*)"\)', block).group(1)
    for group in re.findall(r"\n\t\(group [\s\S]*?\n\t\)", main):
        if f'"{part_id}"' in group:
            members = re.search(r"\(members[^)]*\)", group).group(0)
            main = main.replace(group, group.replace(members, members[:-1] + "".join(f' "{i}"' for i in ids) + ")"), 1)

at = main.index("\n\t(segment\n")
BOARD.write_text(main[:at] + new + main[at:])
print(f"{new.count('(via')} vias and {new.count('(segment')} traces added")
