"""Remove the crossing of the two USB data wires between the plug (J1) and D0.

Before: plug D- went to the net USB.D+, and plug D+ went to USB.D-.
After: the two wires go straight. D- goes to D-, D+ goes to D+.

Save and close KiCad first. Commit first: git is the undo.
Run this script and then 20261229T2201-pcb-fix_USB_data_nets.py.
"""
import pathlib

SHEET = pathlib.Path(__file__).resolve().parents[2] / "v1-electronics" / "power.kicad_sch"
s = SHEET.read_text()
for old, new in [
    ("(xy 63.5 106.68) (xy 68.58 111.76)", "(xy 63.5 106.68) (xy 68.58 106.68)"),
    ("(xy 63.5 111.76) (xy 68.58 106.68)", "(xy 63.5 111.76) (xy 68.58 111.76)"),
]:
    assert s.count(old) == 1, old
    s = s.replace(old, new)
SHEET.write_text(s)
print("2 wires are now straight")
