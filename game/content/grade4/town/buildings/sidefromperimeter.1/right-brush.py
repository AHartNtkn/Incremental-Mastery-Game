"""A giant paintbrush stands guard on the right."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))
shape, flat, round_ = B["shape"], B["flat"], B["round_"]


def draw(k):
    x = 1 * 3.52
    k.cyl("cream", x, .2, 0, .4, .3)
    k.cyl("purple", x, .2, .3, .3, 3.9)
    k.cyl("metal", x, .2, 4.2, .4, .8)
    for z in (4.35, 4.75):
        k.cyl("white", x, .2, z, .42, .1)
    k.ball("yellow", x, .2, 5.55, .42, 1.5)
    k.cone("yellow", x, .2, 5.8, .36, .03, 1.0)
