"""One deck of boards right across the front, cut to fit round the big tubs."""
import math
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    for i in range(113):                        # a strip to each column of pixels
        x = -5.65 + i * .1
        back = -.2
        for c in B["TUBS"]:
            d = abs(x - c)
            if d < B["TUB_R"] + .03:
                back = min(back, B["TUB_Y"] - math.sqrt((B["TUB_R"] + .03) ** 2 - d * d) - .06)
        if back > -2.0:
            seam = i % 7 == 0                   # a dark line between one board and the next
            k.box("wood" if seam else "bread", x, -2.0, 0, .11, back + 2.0, .05, no_shadow=True)
        k.box("cream", x, -2.0, .05, .11, .18, .02, no_shadow=True)
