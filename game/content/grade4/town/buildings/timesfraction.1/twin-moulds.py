"""The two giant moulds at the sides."""
from pathlib import Path
import runpy

J = runpy.run_path(str(Path(__file__).with_name("_jelly.py")))


def draw(k):
    for side in (-1, 1):
        J["big"](k, side * 3.5, side * .14)
