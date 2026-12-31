"""A great sheet of paper in front of the door, scribbled all over."""
import runpy
from pathlib import Path

p = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    k.box("white", .15, -1.95, 0, 5.9, 1.35, .06)
    for mat, x0, y, n in (("red", -2.55, -1.45, 5), ("teal", .75, -1.2, 5), ("purple", -1.0, -1.75, 5)):
        for i in range(n):
            k.turned(mat, x0 + i * .42, y + (i % 2) * .22, .06, .58, .2, .03, .5 if i % 2 == 0 else -.5, no_shadow=True)
