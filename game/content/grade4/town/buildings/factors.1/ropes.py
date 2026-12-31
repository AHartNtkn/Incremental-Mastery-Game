"""A red velvet rope on golden posts each side of the way in."""
import runpy
from pathlib import Path

m = runpy.run_path(str(Path(__file__).with_name("parts.py")))
P = m["P"]


def draw(k):
    for s in (-1, 1):
        for x in (1.25, 2.85):
            k.cyl("brass", s * x, -1.45, 0, .15, .95)
            k.ball("brass", s * x, -1.45, 1.08, .2)
        k.rope(s * 1.25, .9, s * 2.85, .9, -1.45, mat="red", sag=.28, r=.12)
