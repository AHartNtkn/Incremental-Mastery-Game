"""The upper floor, above the first run, painted sky blue."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("paint.py")))
B = P["B"]


def draw(k):
    P["paint"](k, lambda x, v: v >= B["along"](B["UPPER"], x), ("roof", "lift", "spinner"))
