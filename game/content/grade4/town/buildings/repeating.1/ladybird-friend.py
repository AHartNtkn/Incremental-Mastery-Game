"""One more ladybird, after the frog: the round starts again."""
import math
import runpy
from pathlib import Path

b = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    b["rider"](k, 4, b["ladybird"])
