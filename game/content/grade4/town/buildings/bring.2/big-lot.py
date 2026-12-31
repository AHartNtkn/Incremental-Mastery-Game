"""The lift now brings down a great heaped crate of balls."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    B["lot"](k, 2.2, .7, ((.62, .1, 4), (1.0, .2, 3)))
