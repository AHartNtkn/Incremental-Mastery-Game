"""Do both sides match: a studio that is a great sheet of paper, folded down the middle and stood open, with one fish
painted on each half, as far from the fold as the other, so that shutting it would make them kiss."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    leaf, rect, oval, W, H = S["leaf"], S["rect"], S["oval"], S["W"], S["H"]
    s, z = S["FISH"]
    for side in (-1, 1):
        rect(k, "white", side, 0, 0, W, H, 0, thick=.45)
        S["tail"](k, "orange", side, .26)
        S["topfin"](k, "orange", side, .28)
        oval(k, "orange", side, s, z, .92, 1.08, .3)
        oval(k, "white", side, s - .38, z + .3, .34, .34, .46)
        oval(k, "black", side, s - .46, z + .3, .18, .2, .52)
        leaf(k, "red", side, [(s - .9, z - .18), (s - .42, z - .4), (s - .8, z - .62)], .46)
        S["window"](k, side, "cream", .3)
        rect(k, "mat", side, 0, 0, .09, H, .2)        # the fold, pressed hard
    for i in range(6):                                 # and dashed, where to fold
        k.box("white", 0, S["YC"] - .5, 2.35 + i * .8, .14, .2, .42, no_shadow=True)
    S["porch"](k, "cream")
    k.door(0, 1.15)
