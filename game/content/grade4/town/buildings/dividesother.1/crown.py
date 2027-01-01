"""A gold crown for the target the arrows are after."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))



def draw(k):
    x, r, foot = B["TARGETS"][5]
    z = foot + 2 * r + .05
    k.box("brass", x, B["Y"], z, 1.2, .3, .35)
    for dx, h in ((-.46, .5), (0, .7), (.46, .5)):
        k.cone("yellow", x + dx, B["Y"] + .15, z + .3, .22, .04, h)
        k.ball("red", x + dx, B["Y"] + .15, z + .3 + h, .13)
