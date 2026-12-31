"""A sandcastle porch round the door."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    k.box("bread", 0, -.45, 2.05, 1.8, .45, .32)
    for x in (-.4, 0, .4):
        k.box("bread", x, -.45, 2.37, .22, .2, .22)
    for x in (-.92, .92):
        k.cyl("bread", x, -.3, 2.05, .24, .6)
        k.cone("red", x, -.3, 2.65, .25, .02, .3)
    k.ball("orange", 0, -.5, 2.2, .14)
