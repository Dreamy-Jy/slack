"""J2 battery footprint: mark the four wires B+ T+ T- B- (B = battery, T = temperature sensor)."""
import re, sys
from pathlib import Path

V1 = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[2] / "v1-electronics"
NAME = "MicroFit_Cable_2x18AWG_2x24AWG"
MARKS = {0: "B+", 4: "T+", 8: "T-", 12: "B-"}       # x of the pin, mark

def mark(text, tab):                                 # tab = indent of the texts in this file
    text = re.sub(rf'{tab}\(fp_text user "SENSOR".*?\n{tab}\)\n', "", text, flags=re.S)
    for x, word in MARKS.items():
        text, n = re.subn(rf'(fp_text user )"[^"]*"(\s*\(at {x} 2\.6 )', rf'\1"{word}"\2', text)
        assert n == 1, f"mark at pin x={x} not found"
    return text

lib = V1 / "Molex" / f"{NAME}.kicad_mod"
lib.write_text(mark(lib.read_text(), "\t"))

pcb = V1 / "slack.kicad_pcb"
board = pcb.read_text()
start = board.index(f'\n\t(footprint "Molex:{NAME}"')
end = board.index("\n\t)\n", start)
pcb.write_text(board[:start] + mark(board[start:end], "\t\t") + board[end:])
