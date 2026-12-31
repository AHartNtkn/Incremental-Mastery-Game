"""A candy-striped valance along the eaves."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    Z0 = B["Z0"]
    for side in (-1, 1):
        for i in range(8):
            k.box("red" if i % 2 == 0 else "white", side * (1.5 + i * .6), -.24, 2.86, .6, .14, .22)
