"""Correct the order data of 12 encoder capacitors (1 nF part number, but 10 nF is needed) and of 6 latch buttons
(they still named the old switches). Only text changes. Close the board and the schematic in KiCad first. Run once."""
import re, sys
from pathlib import Path

V1 = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[2] / "v1-electronics"

BUTTONS = ["H1-L4", "H1-L5", "H1-L6", "H2-L1", "H2-L2", "H2-L3"]
FIELDS = {"Manufacturer_Name": "ROCPU Switches",
          "Manufacturer_Part_Number": "BTSA-L-S-8",
          "Description": "part selected: BTSA-L-S-8, latching push button, DPDT, SMD",
          "Datasheet": "https://lcsc.com/datasheet/lcsc_datasheet_2409302331_ROCPU-Switches-BTSA-L-S-8_C5289958.pdf",
          "Height": "7.5"}
REMOVE = ["Mouser Part Number", "Mouser Price/Stock", "Arrow Part Number", "Arrow Price/Stock"]

for name, kind in (("switch_matrix.kicad_sch", "(symbol\n"), ("slack.kicad_pcb", "(footprint")):
    text = (V1 / name).read_text()
    assert text.count("0402B102K500NT") == 12
    B = re.split(r"\n\t(?=\()", text.replace("0402B102K500NT", "0402B103K500NT"))   # one string for each item
    for ref in BUTTONS:
        i, = [i for i, b in enumerate(B) if b.startswith(kind) and f'"Reference" "{ref}"' in b]
        for field, value in FIELDS.items():
            B[i], n = re.subn(rf'(\(property "{field}" )"[^"]*"', rf'\1"{value}"', B[i])
            assert n == 1, (ref, field)
        for field in REMOVE:
            B[i], n = re.subn(rf'\n\t\t\(property "{field}" .*?\n\t\t\)', "", B[i], flags=re.S)
            assert n == 1, (ref, field)
    (V1 / name).write_text("\n\t".join(B))
