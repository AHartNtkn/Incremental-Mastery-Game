"""The count from 30 to 40 laid before the door, green to red, the halfway block yellow."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    w = 1.05
    k.box("cream", 0, -1.75, 0, 11 * w + .2, 1.35, .08)
    for i in range(-5, 6):
        mat = "green" if i < 0 else "red" if i > 0 else "lamp"
        k.box(mat, i * w, -1.65, .06, w - .12, 1.15, .08)
