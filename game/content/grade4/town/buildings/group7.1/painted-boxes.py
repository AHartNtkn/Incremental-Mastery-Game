"""Both egg boxes painted teal across the front, each with a big white egg for a badge."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    k.at(0, 0, .5)
    for x in P["BOXES"]:
        k.box("teal", x, -.24, 2.96, 2.55, .04, .72)
        for w, z in ((.2, 3.6), (.4, 3.46), (.58, 3.18), (.4, 3.06)):   # the badge, an egg
            k.box("white", x, -.27, z, w, .03, .28 if z == 3.18 else .14, no_shadow=True)
