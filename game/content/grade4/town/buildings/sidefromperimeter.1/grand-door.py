"""A pointed porch with two lanterns over the door."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))
shape, flat, round_ = B["shape"], B["flat"], B["round_"]


def draw(k):
    for x in (-.95, .95):
        k.box("white", x, -.5, 0, .22, .2, 2.0)
        k.ball("lamp", x, -.66, 1.45, .22)
    k.gable("red", 0, -.6, 1.95, 2.2, .6, .45)
    k.box("cream", 0, -.64, 1.92, 2.2, .08, .1)
