"""A hopping mat on the ground, one square for each column."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    k.on_ground(lambda: k.box("cream", 0, -2.0, 0, 7.8, 1.0, .08))
    for x, mat in zip(B["X"], ("red", "yellow", "green")):
        k.on_ground(lambda: k.box(mat, x, -1.9, 0, 2.3, .8, .12))
