"""A barrel of spare pencil arrows."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))



def draw(k):
    x, y = -2.82, -1.46
    k.cyl("red", x, y, 0, .5, .7)
    k.cyl("cream", x, y, .24, .53, .18)
    for dx, h in ((-.24, 1.15), (.04, 1.3), (.3, 1.05)):
        k.box("yellow", x + dx, y, .65, .18, .16, h - .65)
        k.box("blue", x + dx, y - .04, h - .1, .28, .16, .34)
