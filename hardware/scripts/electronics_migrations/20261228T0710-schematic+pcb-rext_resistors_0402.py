"""LED drivers: change the 22 kOhm resistors R41 and R45 from an 0603 part on 0201 pads to an 0402 part on 0402 pads.
The pads are copied from R50, which is the same part. Close the board and the schematic in KiCad first. Run once."""
import re, sys, uuid
from pathlib import Path

V1 = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[2] / "v1-electronics"
OLD, NEW = ("R_0201_0603Metric", "0603WAF2202T5E"), ("R_0402_1005Metric", "0402WGF2202TCE")

def swap(text):                                        # footprint name and part number, each found once
    for old, new in zip(OLD, NEW):
        assert text.count(old) == 1, old
        text = text.replace(old, new)
    return text

for name in ("matric_controller_1", "matrix_controller_2"):
    sch = V1 / f"{name}.kicad_sch"
    sch.write_text(swap(sch.read_text()))

pcb = V1 / "slack.kicad_pcb"
B = re.split(r"\n\t(?=\()", pcb.read_text())           # one string for each item on the board
def find(ref): return next(i for i, b in enumerate(B) if b.startswith("(footprint") and f'"Reference" "{ref}"' in b)
SHAPES = "\n\t\t(duplicate_pad"                        # the pads, outlines and 3D model start here
r50 = B[find("R50")]
descr = re.search(r'\(descr "[^"]*"\)', r50)[0]

for ref, old_y, y, ext in (("R41", "42.180001", 42.35, "1/R_EXT"), ("R45", "33.494999", 33.325, "2/R_EXT")):
    head, _ = B[find(ref)].split(SHAPES)
    shapes = SHAPES + r50.split(SHAPES)[1]
    shapes = shapes.replace('"+5V"', '"DGND"').replace("/Power Train/FB", f"/LED Matricies/LED Matrix Controller {ext}")
    shapes = re.sub(r'\(uuid "[^"]+"\)', lambda m: f'(uuid "{uuid.uuid4()}")', shapes)
    if ref == "R41":                                   # R41 is turned by 180 degrees compared with R50 and R45
        shapes = re.sub(r"(\(at \S+ 0) (90|270)\)", lambda m: f"{m[1]} {360 - int(m[2])})", shapes)
    assert old_y in head
    head = head.replace(old_y, str(y))                 # 0.17 mm away from the chip, because the pads are longer
    head = re.sub(r'\(descr "[^"]*"\)', lambda m: descr, head).replace("1.05 ", "1.17 ")
    B[find(ref)] = head.replace(OLD[0], NEW[0]).replace(OLD[1], NEW[1]) + shapes
pcb.write_text("\n\t".join(B))
