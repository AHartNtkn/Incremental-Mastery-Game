"""One more frog, left of the ladybird: the round, backwards."""
import math
import runpy
from pathlib import Path

b = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    b["rider"](k, 0, b["frog"])
