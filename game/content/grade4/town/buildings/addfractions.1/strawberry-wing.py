"""A wing of the house with a tall glass in halves, one half full of strawberry."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("smoothie.py")))


def draw(k):
    S["wing"](k, -1, 2, 3, S["BERRY"])
