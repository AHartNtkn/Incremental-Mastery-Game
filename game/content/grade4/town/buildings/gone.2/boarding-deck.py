"""A wide wooden deck under the wheel."""
import runpy
from pathlib import Path

W = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    for s in (-1, 1):
        x = s * 2.6
        k.box("lightwood", x, -.75, 0, 2.1, 1.7, .26)
        for i in range(5):
            k.box("red" if i % 2 == 0 else "cream", x - .84 + .42 * i, -.8, 0, .42, .1, .2)
