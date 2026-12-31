"""The finish: a chequered post at the end of a whole bun, for both lanes, with the winner's cup on top."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    x = 3.45
    for j in range(13):
        for i in range(2):
            k.box("black" if (i + j) % 2 else "white", x - .125 + i * .25, -.3, j * .45, .25, .3, .45, no_shadow=True)
    # the winner's cup on top
    k.cyl("brass", x, -.3, 5.85, .3, .18, no_shadow=True)
    k.cyl("brass", x, -.3, 6.0, .12, .3, no_shadow=True)
    k.cone("yellow", x, -.3, 6.28, .2, .42, .75, no_shadow=True)
    for s in (-1, 1):
        k.ball("brass", x + s * .38, -.3, 6.72, .14, no_shadow=True)
    k.box("cream", x - .08, -.82, 6.55, .14, .06, .36, no_shadow=True)
