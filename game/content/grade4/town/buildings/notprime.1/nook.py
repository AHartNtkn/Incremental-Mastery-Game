"""A marble shop built on at the right side."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    x = 4.15
    k.box("white", x, -.3, 0, 1.5, 1.0, 1.5)
    k.gable("orange", x, -.4, 1.5, 1.6, .5, .8)
    k.disc("navy", x, -.34, .75, .5, .04)
    k.disc("window", x, -.38, .75, .36, .04)
