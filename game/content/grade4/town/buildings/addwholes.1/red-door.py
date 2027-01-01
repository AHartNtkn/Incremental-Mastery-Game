"""A red front door with a round brass knob."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    k.box("red", 0, -.2, 0, 1.2, .1, 1.8)
    k.disc("cream", 0, -.26, 1.3, .3, .08)
    k.disc("window", 0, -.3, 1.3, .18, .08)
    k.ball("brass", .32, -.28, .75, .16)
