"""The shop painted deep teal, roof and all."""
import runpy
from pathlib import Path

b = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    k.box("teal", 0, -.01, 0, 6.8, 2.21, b["H"])
    k.box("teal", 0, .04, b["H"], 7.2, 2.16, b["R"] + .01)
    for x in (-1.2, 1.2):
        k.box("black", x, -.02, b["H"], .2, .03, .01)
    # what stood on the old roof stands on the new
    for x0 in b["BOOTS"]:
        k.box("darkwood", x0 + .42, b["Y"] - .06, b["TOP"], .84, b["D"] + .1, .57)
        k.box("darkwood", x0 + 1.5, b["Y"] - .06, b["TOP"] + .18, 1.4, b["D"] + .1, .39)
        b["upper"](k, x0, "crust")
        b["trim"](k, x0)
