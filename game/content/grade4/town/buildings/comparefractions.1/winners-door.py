"""The winners' door: red, in a golden frame, with a round window."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    k.box("brass", 0, -.2, 0, 1.68, .06, 1.96, no_shadow=True)
    k.box("red", 0, -.26, 0, 1.3, .06, 1.76, no_shadow=True)
    # a bone for a knocker
    k.box("white", 0, -.32, 1.08, .6, .06, .2, no_shadow=True)
    for x in (-.32, .32):
        for z in (1.06, 1.3):
            k.ball("white", x, -.34, z, .14, no_shadow=True)
    k.ball("brass", .4, -.34, .6, .14, no_shadow=True)
