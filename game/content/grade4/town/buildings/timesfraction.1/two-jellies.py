"""The left half of the front: painted, with a window holding two whole jellies."""
from pathlib import Path
import runpy

J = runpy.run_path(str(Path(__file__).with_name("_jelly.py")))


def draw(k):
    J["window"](k, -1)
    for x in (-3.83, -2.22):
        J["whole_jelly"](k, x)
