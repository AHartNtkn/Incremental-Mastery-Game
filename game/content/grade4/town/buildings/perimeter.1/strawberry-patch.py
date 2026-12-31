"""A square bed of strawberries in rows."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    H, x = B["H"], 1 * 2.4
    k.box("lightwood", x, 1.75, H, 2.0, 2.0, .16)
    k.box("soil", x, 1.9, H + .1, 1.7, 1.7, .1)
    for y in (2.25, 3.15):
        for dx in (-.55, 0, .55):
            k.ball("leaf", x + dx, y, H + .28, .3)
            k.ball("red", x + dx, y - .25, H + .42, .15)
