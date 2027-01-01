"""A wing of the house with a tall glass in thirds, one third full of banana."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("smoothie.py")))


def draw(k):
    S["wing"](k, 1, 3, 2, S["MANGO"])
