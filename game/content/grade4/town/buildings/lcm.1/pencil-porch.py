"""A porch of long pencils laid side by side, where the dancing is."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    for i, mat in enumerate(("blue", "yellow", "red")):
        y = -1.95 + i * .42
        k.box(mat, -.35, y, 0, 6.3, .4, .12)
        k.box("pink", -3.6, y, 0, .3, .4, .13)
        k.box("metal", -3.32, y, 0, .28, .4, .13)
        for j, (w, m) in enumerate(((.4, "bread"), (.2, "black"))):
            k.box(m, 3.0 + j * .3, y + .08 * (j + 1), 0, .4 - j * .2, .4 - .16 * (j + 1), .12)
