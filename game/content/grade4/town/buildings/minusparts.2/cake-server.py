"""The great cake server lifts three pieces high over the cake, tipped, with air under it."""
import math
import runpy
from pathlib import Path

import numpy as np

B = runpy.run_path(str(Path(__file__).with_name("building.py")))
I = runpy.run_path(str(Path(__file__).with_name("pink-icing.py")))
CW, RD, TOP, FRONT = (B[n] for n in ("CW", "RD", "TOP", "FRONT"))
ANGLE = math.radians(14)
LEFT, LOW, Y = -1.2, TOP + 2.0, FRONT + RD + .65     # the blade's left end, how high that is, and the row it came from
END = LEFT + 3 * CW + .1                        # the blade's right end, before it is tipped


def tip(k, start):
    """Tips what was added since `start` about the blade's left end."""
    c, s = math.cos(ANGLE), math.sin(ANGLE)
    R = np.array([[c, 0, -s], [0, 1, 0], [s, 0, c]])
    P = np.array([LEFT, 0, LOW]) + np.array(k.o, float)
    turn = lambda p: R @ (p - P) + P
    for p in k.solids[start:]:
        box = np.array([turn(np.array([a, b, d])) for a in (p["lo"][0], p["hi"][0]) for b in (p["lo"][1], p["hi"][1]) for d in (p["lo"][2], p["hi"][2])])
        if "planes" in p:
            p["planes"] = [(R @ n, d - n @ P + (R @ n) @ P) for n, d in p["planes"]]
        if "c" in p:
            p["c"] = turn(p["c"])
        p["lo"], p["hi"] = box.min(0), box.max(0)


def draw(k):
    start = len(k.solids)
    k.box("metal", (LEFT + END) / 2, Y - .25, LOW - .26, END - LEFT, RD + .2, .26)
    k.poly("metal", [((0, 0, -1), -(LOW - .26)), ((0, 0, 1), LOW), ((0, -1, 0), -(Y - .25)), ((0, 1, 0), Y + RD - .05), ((1, 0, 0), LEFT),
                     ((-1, -.9, 0), -LEFT + .28 - .9 * (Y + .42)), ((-1, .9, 0), -LEFT + .28 + .9 * (Y + .42))],
           (LEFT - .34, Y - .25, LOW - .26), (LEFT, Y + RD - .05, LOW))
    for i in range(3):
        x = LEFT + (i + .5) * CW + .05
        B["sponge"](k, x, Y, LOW, CW, RD)
        k.box("red", x, Y - .04, LOW + .22, CW, .04, .34)
        k.box("white", x, Y - .04, LOW + .56, CW, .04, .2)
        I["ice"](k, x, Y, LOW + B["TALL"])
        if i:
            k.box("crust", x - CW / 2, Y - .13, LOW, .13, .12, B["TALL"] + .32)
            k.box("crust", x - CW / 2, Y - .1, LOW + B["TALL"] + .32, .13, RD + .1, .02)
    tip(k, start)
    # the neck and the handle, from the raised end
    c, s = math.cos(ANGLE), math.sin(ANGLE)
    x, z = LEFT + (END - LEFT) * c, LOW + (END - LEFT) * s - .15
    k.leaning("metal", x - .1, z, x + .2, z + .5, Y - .2, .3, .4)
    k.leaning("red", x + .1, z + .35, x + .42, z + 1.75, Y - .25, .55, .5)
