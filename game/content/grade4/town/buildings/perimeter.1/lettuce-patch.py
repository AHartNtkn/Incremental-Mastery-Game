"""A square bed of lettuces in rows, for the snail."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    H, x = B["H"], -1 * 2.4
    k.box("lightwood", x, 1.75, H, 2.0, 2.0, .16)
    k.box("soil", x, 1.9, H + .1, 1.7, 1.7, .1)
    for y in (2.25, 3.15):
        for dx in (-.55, 0, .55):
            k.ball("lettuce", x + dx, y, H + .3, .3)
            k.ball("lightleaf", x + dx - .05, y - .05, H + .48, .14)
