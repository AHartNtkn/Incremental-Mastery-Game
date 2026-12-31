"""Too big, one less: a plain wooden toy chest that is a toy shop, and will not shut, because of one ball too many."""
import runpy
from pathlib import Path
s = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    W, H = s["W"], s["H"]
    k.box("lightwood", 0, 0, 0, W, 3, H)
    k.box("black", 0, .35, H, W - .6, 2.35, .03, colour="#4e2c2f")
    # its straps
    k.box("darkwood", 0, -.08, H - .4, W + .1, .14, .42)
    k.box("darkwood", 0, -.08, 0, W + .1, .14, .35)
    for side in (-1, 1):
        k.box("darkwood", side * (W / 2 - .22), -.06, 0, .46, .12, H - .35)
    k.door(0, 0)
    k.box("card", 0, -.07, 2.12, 2.1, .08, 1.0)    # the lintel over it
    for side in (-1, 1):
        k.window(side * 1.95, 0, .85, 1.4, 1.5)
    # four balls fit, level with the brim; one more does not
    for ball in s["BALLS"]:
        s["sphere"](k, "blue", *ball, near=0)
    s["sphere"](k, "yellow", *s["EXTRA"], near=0)
    # so the lid, hinged on the left, rests on it
    s["lid"](k, "wood")
    k.rod("darkwood", -3.4, 1.4, H + .35, .35, .8)
    # and its clasp hangs far above the lock
    k.box("metal", 2.85, .9, H + 1.55, .4, .2, 1.55)
    k.box("metal", 2.65, -.24, H - .65, .8, .12, .9)
    k.box("black", 2.65, -.3, H - .4, .25, .1, .4)
