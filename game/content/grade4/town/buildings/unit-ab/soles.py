"""A yellow welt along every sole, stitched all the way."""
import runpy
from pathlib import Path

b = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    for x0 in b["BOOTS"]:
        k.box("lamp", x0 + 1.11, b["Y"] - .08, b["TOP"] + .26, 2.2, .03, .34, no_shadow=True)
        for i in range(5):
            k.box("darkwood", x0 + .25 + i * .42, b["Y"] - .1, b["TOP"] + .4, .14, .02, .1, no_shadow=True)
