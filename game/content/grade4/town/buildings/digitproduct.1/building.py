"""The sleeping hedgehog's house: three pots on the top step, and on the lower one the same three, each one place along,
because a small hedgehog has gone to sleep in the first place."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    W = 7.6
    k.box("tape", 0, 0, 0, W, 3.4, 3.0)
    k.box("lightwood", 0, -.1, 3.0, W + .2, 3.55, .25)
    k.door(S["DOOR"], 0)
    for x in S["WINDOWS"]:
        k.window(x, 0, .9, 1.0, 1.2)
    # two steps, a tile for each of the four places
    k.box("lightwood", 0, .25, 3.25, W, 1.5, .25)
    k.box("blue", 0, 1.9, 3.25, W, 1.45, 1.8)
    k.box("lightwood", 0, 1.8, 5.05, W + .2, 1.6, .2)
    for x in S["COLS"]:
        k.box("cream", x, .4, 3.5, 1.5, 1.0, .04)
        k.box("cream", x, 2.0, 5.25, 1.5, 1.0, .04)
    for p in S["UPPER"] + S["LOWER"]:
        S["sprout"](k, *p)
    # the little hedgehog, asleep in the first place
    x = S["COLS"][0]
    S["spines"](k, x, .95, 3.54, .66)
    S["face"](k, S["SMALL"], x, .25, 3.6)
