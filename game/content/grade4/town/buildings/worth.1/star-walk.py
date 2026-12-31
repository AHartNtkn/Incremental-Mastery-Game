"""A walk of gold stars along the front."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))

def draw(k):
    k.box("pink", -.45, -1.4, 0, 3.6, 1.2, .06)
    for x in (-1.65, -.45, .75):
        for dx, dy, wx, dp in ((0, 0, .7, .26), (0, .26, .26, .3), (0, -.24, .5, .24)):
            k.box("yellow", x + dx, -.95 + dy, .06, wx, dp, .03, no_shadow=True)
