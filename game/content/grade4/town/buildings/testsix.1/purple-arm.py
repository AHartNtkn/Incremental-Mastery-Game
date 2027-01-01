# A purple coat for the great arm, and the big brass wheel that brings things into focus.
from pathlib import Path
import runpy

B = runpy.run_path(str(Path(__file__).with_name("building.py")))



def draw(k):
    B["bar"](k, "purple", [(2.91, 2.4)] + B["ARM"][1:-1] + [(-.05, 8.93)], 1.295, 1.155, 1.015)
    k.disc("yellow", 3.9, .55, 4.5, .8, .6)
    k.disc("black", 3.9, .45, 4.5, .3, .2)
