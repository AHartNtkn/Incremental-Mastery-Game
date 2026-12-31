"""A cherry-striped skirting along the foot of the front."""
from pathlib import Path
import runpy

J = runpy.run_path(str(Path(__file__).with_name("_jelly.py")))


def draw(k):
    for side in (-1, 1):
        for i in range(10):
            k.box("red" if i % 2 == 0 else "white", side * (1.05 + .395 * (i + .5)), -.12, 0, .395, .1, .36)
