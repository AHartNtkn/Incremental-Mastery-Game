"""A round-topped door as yellow as a yolk, in a white shell of an arch."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    P["arch"](k, "white", -.24, r=.84, z=1.05 + .2)
    k.box("cheese", 0, -.32, 0, 1.24, .06, 1.25)
    k.disc("cheese", 0, -.32, 1.25, .62, .06)
    k.ball("black", .32, -.38, .9, .13)
    k.on_ground(lambda: k.box("cream", 0, -.95, 0, 1.8, .6, .16))
