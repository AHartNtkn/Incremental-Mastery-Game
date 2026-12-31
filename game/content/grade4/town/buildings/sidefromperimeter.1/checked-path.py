"""A checked path to the door."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))
shape, flat, round_ = B["shape"], B["flat"], B["round_"]


def draw(k):
    for i in range(7):
        for j in range(2):
            k.box("cream" if (i + j) % 2 else "orange", -1.98 + i * .66, -2.0 + j * .7, 0, .66, .7, .07)
