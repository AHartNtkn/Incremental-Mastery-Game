"""A brick chimney, and on the other side the same chimney in chalk."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))



def draw(k):
    k.box("cream", -2.45, -.5, 6.2, .8, .7, 1.55)
    k.box(B["ROOF"], -2.45, -.55, 7.72, 1.0, .8, .28)
    B["drawn"](k, 2.45, -.55, 6.2, .8, 1.66, .16)
    B["drawn"](k, 2.45, -.6, 7.72, 1.04, .3, .1)
