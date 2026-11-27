# Solution 1 for the top row (the box on User.4): the row goes from 54.8 mm to 48.6 mm, and J3 leaves the antenna edge.
#   J3 goes below the reset button, turned 180 degrees. The reset button SW84 turns -90 degrees (RESET pads toward U1).
#   The USB group (J1, D0, FL1 and its copper) goes 3 mm to the left. The USB pair to U1 follows: its FL1 end moves 3 mm.
#   The LED group (D87, D90, R52, R53 and its copper) turns 90 degrees and goes beside J1.
#   The 5 SWD pieces at the old place of J3 are deleted. Not touched: U1, its fan-out, SW83, the power line.
# Save the board and close KiCad first. Commit first: git is the undo.
import re
from pathlib import Path

BOARD = Path(__file__).parents[2] / "v1-electronics/slack.kicad_pcb"
pcb = BOARD.read_text()
PARTS = {"SW84": (199.63, 24.35, -90), "J3": (201.5, 33.35, 180)}  # part: new x, new y, turn
USB_GROUP, USB_DX = "5e767115", -3.0
LED_GROUP, LED_A, LED_B = "75645eb7", 198.805, 244.075  # turn by 90 degrees and move: new x = y + A, new y = B - x
AT = r"\(at (-?[\d.]+) (-?[\d.]+)(?: (-?[\d.]+))?\)"
num = lambda v: f"{v:.6f}".rstrip("0").rstrip(".")


def place(block, new_xy, turn):
    """Footprint block at a new place. new_xy is a function of the old x, y. All angles in the block turn too."""
    first = [True]

    def at(m):
        x, y, a = float(m[1]), float(m[2]), float(m[3] or 0)
        if first[0]:
            first[0] = False
            x, y = new_xy(x, y)
        a = (a + turn + 180) % 360 - 180 or 0
        return f"(at {num(x)} {num(y)}" + (f" {num(a)})" if a else ")")

    return re.sub(AT, at, block)


def move_copper(block, new_xy):
    """Track or via block with each point at a new place."""
    point = lambda m: f"({m[1]} {' '.join(num(v) for v in new_xy(float(m[2]), float(m[3])))})"
    return re.sub(r"\((start|end|at) (-?[\d.]+) (-?[\d.]+)\)", point, block)


def members(group):
    block = next(b for b in re.findall(r"\n\t\(group [\s\S]*?\n\t\)", pcb) if f'\n\t\t(uuid "{group}' in b)
    return set(re.findall(r'"([0-9a-f-]{36})"', block.split("(members")[1]))


usb, led = members(USB_GROUP), members(LED_GROUP)
shift = lambda x, y: (x + USB_DX, y)
turn_led = lambda x, y: (y + LED_A, LED_B - x)
count = {"parts": 0, "group items": 0, "pair ends": 0, "deleted": 0}


def edit(m):
    block = m[0]
    uuid = re.search(r'\n\t\t\(uuid "([^"]*)"', block)[1]
    if block.startswith("\n\t(footprint"):
        ref = re.search(r'"Reference" "([^"]*)"', block)[1]
        if ref in PARTS:
            x, y, turn = PARTS[ref]
            count["parts"] += 1
            return place(block, lambda *_: (x, y), turn)
        if uuid in usb or uuid in led:
            count["group items"] += 1
            return place(block, shift, 0) if uuid in usb else place(block, turn_led, 90)
        return block
    if uuid in usb or uuid in led:
        count["group items"] += 1
        return move_copper(block, shift if uuid in usb else turn_led)
    net = re.search(r'\(net "([^"]*)"', block)[1]
    xs = [float(x) for x in re.findall(r"\((?:start|end|at) (-?[\d.]+) ", block)]
    if net in ("/MCU/SWDCLK", "/MCU/SWDIO") and min(xs) > 199:
        count["deleted"] += 1
        return ""
    if net in ("/MCU/USB.D+", "/MCU/USB.D-") and 204.9 < max(xs) < 208:  # the FL1 end of his pair
        count["pair ends"] += 1
        return move_copper(block, lambda x, y: (x + USB_DX if x > 204.9 else x, y))
    return block


pcb = re.sub(r"\n\t\((?:footprint|segment|via)\b[\s\S]*?\n\t\)", edit, pcb)
assert count == {"parts": 2, "group items": 56, "pair ends": 14, "deleted": 5}, count
BOARD.write_text(pcb)
print(count)
