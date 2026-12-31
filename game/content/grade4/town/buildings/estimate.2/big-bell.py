"""A great round shiny bell, ringing."""
import runpy
from pathlib import Path
s = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    z = s["PUCK"] + 1.5
    s["bell"](k, z, .74, no_shadow=True)
    for side in s["SIDES"]:
        for x0, x1, z0, z1 in ((.92, 1.16, 1.3, 1.65), (1.0, 1.18, .65, .65)):
            k.leaning("yellow", side * x0, z + z0, side * x1, z + z1, .5, .24, .1, colour=s["GOLD"], no_shadow=True)
