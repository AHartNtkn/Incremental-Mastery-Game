"""A grand red door with a brass knob and a round window."""
import runpy
from pathlib import Path

b = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    k.box("red", 0, -.19, 0, 1.3, .03, 1.9, no_shadow=True)
    k.disc("brass", 0, -.24, 1.35, .36, .04, no_shadow=True)
    k.disc("window", 0, -.26, 1.35, .24, .03, no_shadow=True)
    k.box("brass", .4, -.24, .7, .2, .04, .2, no_shadow=True)
