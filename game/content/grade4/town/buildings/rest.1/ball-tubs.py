"""The three small tubs grow into three big ball tubs, seven balls in each."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    r, y = B["TUB_R"], B["TUB_Y"]
    for x in B["TUBS"]:
        k.cyl("cream", x, y, 0, r - .08, 1.05)
        k.cyl("purple", x, y, .3, r - .05, .42)
        k.cyl("white", x, y, 1.0, r, .2)
        k.cyl("purple", x, y, 1.2, r - .18, .03)
        for n, dy in ((2, .42), (3, 0), (2, -.42)):
            for i in range(n):
                k.ball("red", x + (i - (n - 1) / 2) * .5, y + dy, 1.26, .27)
