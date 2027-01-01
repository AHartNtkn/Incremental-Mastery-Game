"""A giant cherry on the lid."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("smoothie.py")))


def draw(k):
    z = S["TOP"] + .83
    k.ball("red", 0, .6, z + .45, .6, no_shadow=True)
    k.ball("white", -.25, .05, z + .68, .13, no_shadow=True)
    k.leaning("leaf", .05, z + .9, .2, z + 1.7, .5, .18, .15, no_shadow=True)
    k.leaning("leaf", .2, z + 1.65, .8, z + 2.0, .5, .18, .15, no_shadow=True)
    k.ball("lightleaf", .95, .5, z + 1.95, .28, .6, no_shadow=True)
