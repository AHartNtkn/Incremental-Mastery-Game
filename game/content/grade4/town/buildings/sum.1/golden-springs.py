"""The middle trampoline gets its yellow pad and springs."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    B["springs"](k, 0, B["B"] + .25)
