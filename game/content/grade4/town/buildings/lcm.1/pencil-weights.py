"""The clock's two weights: pencil ends on chains, points down."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    for x, foot, mat in ((-4.62, .9, "yellow"), (4.62, 1.6, "red")):
        for i in range(int((4.45 - foot - 1.9) / .3) + 1):
            k.box("metal", x, -.4, foot + 1.9 + i * .3, .14, .1, .2)
        k.cone("black", x, -.4, foot, 0, .14, .22)
        k.cone("bread", x, -.4, foot + .22, .14, .36, .42)
        k.cyl(mat, x, -.4, foot + .64, .36, .85)
        k.cyl("metal", x, -.4, foot + 1.49, .37, .22)
        k.cyl("pink", x, -.4, foot + 1.71, .34, .28)
