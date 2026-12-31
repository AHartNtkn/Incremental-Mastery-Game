"""An orange roof along the top, and on it the little loft where the next marbles wait their turn."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    T = B["TOP"]
    k.box("orange", 0, -.2, T, 7.1, 1.7, .3)
    k.box("white", 0, .1, T + .3, 2.7, .9, 1.1)
    k.gable("orange", 0, -.05, T + 1.4, 3.2, 1.15, 1.0)
    for x, mat in ((-.8, "blue"), (0, "yellow"), (.8, "green")):
        B["marble"](k, x, T + .85, .4, mat, y=-.1)
