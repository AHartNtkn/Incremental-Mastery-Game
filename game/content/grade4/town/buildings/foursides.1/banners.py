"""Two banners in two of the shapes, hung out from the tower's sides."""
import runpy
from pathlib import Path

s = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    for side, name, mat in ((-1, "trapezoid", "blue"), (1, "rhombus", "blue")):
        k.box("wood", side * 2.06, -.14, 7.84, 1.46, .14, .16)
        x = side * 2.15
        wide, tall = .7, .55
        pts = s["shape"](name, 0, 0, 1)
        sx, sz = max(a for a, _ in pts), max(b for _, b in pts)
        s["prism"](k, mat, [(x + a / sx * wide, 7.84 - tall + b / sz * tall) for a, b in pts], -.12, -.04)
