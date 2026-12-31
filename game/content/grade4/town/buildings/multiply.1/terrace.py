"""A terrace of chequered tiles all along the front."""

from pathlib import Path
from runpy import run_path

P = run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    for i in range(12):
        k.box("cream" if i % 2 else "terracotta", -4.95 + (i + .5) * .825, -2, 0, .825, .8, .06)
