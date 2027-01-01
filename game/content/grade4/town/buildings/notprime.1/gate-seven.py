"""Half of the wall between the two runs, painted sky blue, with the gate of 7: 7 dots."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("paint.py")))
B = P["B"]


def draw(k):
    P["paint"](k, lambda x, v: x<0 and B["along"](B["LOWER"], x) <= v < B["along"](B["UPPER"], x), ("lift",))
    B["gate"](k, 7, -1.45, 3.65)
