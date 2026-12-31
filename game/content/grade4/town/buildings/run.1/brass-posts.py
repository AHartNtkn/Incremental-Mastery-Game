"""Brass bands round the two jar posts."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    for s in (-1, 1):
        for z in (2.3, 3.2, 4.1):
            k.cyl("brass", s * 3.0, B["SIDE"], z, .45, .42)
