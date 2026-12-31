"""The right jar grows big: two blue marbles."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    B["jar"](k, 3.0, B["SIDE"], B["SHELF"] + .25, .98, 2.0, "blue", .43, ((-.5, .9), (.5, .9)))
