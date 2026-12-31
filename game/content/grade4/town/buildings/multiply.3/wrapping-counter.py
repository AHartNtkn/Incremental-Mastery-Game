"""A counter with rolls of paper and a finished bunch."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    k.box("lightwood", 3.85, -1.85, 0, 2.1, .7, .75)
    k.box("cream", 3.85, -1.9, .75, 2.25, .8, .14)
    for x, mat in ((3.15, "teal"), (3.55, "pink")):
        k.cyl(mat, x, -1.55, .89, .17, .45)
    k.leaning("white", 4.15, 1.0, 4.75, 1.25, -1.8, .4, .3)
    for x, z, mat in ((4.7, 1.4, "red"), (4.78, 1.12, "yellow")):
        k.ball(mat, x, -1.75, z, .2)
