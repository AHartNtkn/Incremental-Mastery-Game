"""The side jars grow big: three red marbles and two blue."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    B["jar"](k, -3.0, B["SIDE"], 4.85, .98, 2.0, "red", .39, ((-.48, .46), (.48, .46), (0, 1.43)))
    B["jar"](k, 3.0, B["SIDE"], 4.85, .98, 2.0, "blue", .43, ((-.5, .9), (.5, .9)))
