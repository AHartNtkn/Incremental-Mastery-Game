"""The window works: a cardboard workshop with a great round window in its gable. Two panes are in, and the third, the very
shape of the gap they leave in the whole turn, hangs over its place."""
import runpy
from pathlib import Path

H = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    R, CZ, S, LIFT, LEAD = H["R"], H["CZ"], H["S"], H["LIFT"], H["LEAD"]
    # the workshop, bare
    k.box("card", 0, 0, 0, 5.8, 2.6, 2.4)
    k.box("white", 0, -.08, 2.25, 5.9, .1, .18)
    k.door(0, 0, mat="red")
    k.windows((-2.0, 2.0), 0, .7, .9, 1.0)
    k.box("white", 0, -.06, 2.38, 5.9, .9, .08)
    # the hoist
    for x in (-1.5, 1.5):
        k.box("darkwood", x, 2.6, 2.4, .24, .3, 8.25, no_shadow=True)
    k.box("darkwood", 0, 2.6, 10.62, 3.3, .4, .34, no_shadow=True)
    # the gable and its window
    H["wall"](k, "card", R, -.14, .3)
    for a0, a1, sky, lift in H["PARTS"]:
        H["arc"](k, LEAD, a0, a1, 0, R, front=0 if not lift else 0, depth=.14, lift=lift)
        H["arc"](k, "white", a0, a1, 0, R - .2, inset=.1, front=.04, lift=lift, colour=sky, no_shadow=True)
        H["arc"](k, "yellow", a0, a1, 0, 1.2, front=.08, lift=lift, no_shadow=True)
    hook = CZ + LIFT + R * S
    k.box("black", 0, 2.2, hook - .15, .14, .14, 10.75 - hook + .15, no_shadow=True)
    k.ball("brass", 0, 2.0, hook - .05, .2, no_shadow=True)
