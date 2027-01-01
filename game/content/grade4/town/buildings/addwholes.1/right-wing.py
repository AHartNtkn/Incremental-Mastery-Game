"""The wing where the sixth left over waits on its plate."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


W = runpy.run_path(str(Path(__file__).with_name("wings.py")))["wing"]


def draw(k):
    W(k, B, 1)
    top = B["SIDE"] + .47
    k.cyl("white", 3.2, .8, top, .85, .18)
    B["wedge"](k, 3.2, top + .16, .4, 60, 120, r=1.9)
