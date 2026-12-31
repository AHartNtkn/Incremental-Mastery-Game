"""Two bunches of three balloons at the ends of the queue."""
import runpy
from pathlib import Path

W = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    for s in (-1, 1):
        x = s * 4.33
        k.box("darkwood", x, -1.7, 0, .3, .3, .2)
        for dx, z, mat in ((-.25, 1.15, "red"), (.25, 1.2, "blue"), (0, 1.9, "yellow")):
            k.rope(x, .2, x + dx, z, -1.5, "cream", r=.05)
            k.ball(mat, x + dx, -1.55 - abs(dx) * .1, z, .38, 1.3)
