"""One more lane on the left: pink walls, its own end post and lamps, and another pin standing."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))
SIDE = -1


def wing(k, side):
    BEAM, ROOF, EDGE, SEAM = B["BEAM"], B["ROOF"], B["EDGE"], B["SEAM"]
    mid = side * (EDGE + .7)
    k.box("pink", mid, 0, 0, 1.4, 3.0, 2.7)
    k.box("teal", mid, -.03, 0, 1.4, .06, .55)
    for i in range(3):
        k.box("white", mid - .46 + .46 * i, -.06, .16, .22, .04, .24)
    k.box("teal", side * (SEAM + .12), -.1, 0, .24, .1, 2.7)
    k.window(side * 2.9, 0, .75, .5, .9)
    k.box("teal", side * (SEAM + 3.8) / 2, -.12, 2.7, 3.8 - SEAM, 3.2, ROOF - 2.7)
    k.box("lightwood", side * (SEAM + 3.6) / 2, .1, ROOF, 3.6 - SEAM, 2.85, .03)
    k.box("teal", side * 3.6, 1.35, ROOF, .4, .4, BEAM - ROOF)
    B["beam"](k, *sorted((side * SEAM, side * 3.9)), "teal")
    B["lamps"](k, (side * 2.7, side * 3.6))


def draw(k):
    wing(k, SIDE)
    B["pin"](k, -2.87, 1.2, B["ROOF"] + .03)
