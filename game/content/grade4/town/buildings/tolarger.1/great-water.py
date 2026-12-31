"""The great bucket full of water."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    k.box("blue", 0, .06, S["HIGH"] + .25, S["TOP_W"] - .85, 1.04, .06)
    for x, y in ((-.7, .35), (.35, .75), (.9, .3)):
        k.box("bluechalk", x, y, S["HIGH"] + .31, .45, .14, .02, no_shadow=True)
