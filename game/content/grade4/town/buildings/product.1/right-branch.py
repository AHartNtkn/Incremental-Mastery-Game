"""The right arm grown grand, with three great swirly lollies."""
import math
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    s = 1
    B["branch"](k, s, .66, .46, .4)
    for dx, dz in B["HEADS"]:
        x, y, z, r = B["HUB_X"] * s + dx, B["Y"] - .2, B["HUB_Z"] + dz, .64
        B["disc"](k, "red", x, y, z, r, .26)
        for i in range(160):   # a white swirl wound out from the middle
            t = i / 159
            a = 1.3 * math.tau * t + math.pi / 2
            q = (r - .16) * t
            B["disc"](k, "white", x + q * math.cos(a), y - .06, z + q * math.sin(a) / .7071, .1, .06, no_shadow=True)
