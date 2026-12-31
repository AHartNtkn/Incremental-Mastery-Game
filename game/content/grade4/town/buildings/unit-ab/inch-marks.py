"""Bold inch marks along the yardstick, and a brass cap at each end."""
import runpy
from pathlib import Path

b = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    top = b["TOP"]
    for foot in (-2.4, 0, 2.4):
        for i in (-2, -1, 0, 1, 2):
            long = .9 if i == 0 else .5
            k.box("darkwood", foot + i * .4, -.33, top - long, .2 if i == 0 else .1, .03, long, no_shadow=True)
    for x in (-3.4, 3.4):
        k.box("brass", x, -.36, b["H"], .4, .06, b["R"], no_shadow=True)
        k.box("black", x, -.38, b["H"] + .65, .2, .02, .2, no_shadow=True)
