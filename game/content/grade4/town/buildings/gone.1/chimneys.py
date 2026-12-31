"""A brick chimney, and on the other side the same chimney in chalk."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))



def draw(k):
    k.box("cream", -2.45, -.5, 6.2, .8, .7, 1.55)
    k.box(B["ROOF"], -2.45, -.55, 7.72, 1.0, .8, .28)
    stroke = B["stroke"]
    k.box("board", 2.45, -.47, 6.2, .8, .1, 1.52, no_shadow=True)       # its twin: the same shapes, all in chalk line
    for x in (2.14, 2.76):
        stroke(k, x, -.55, 6.2, .2, 1.55, .12)
    stroke(k, 2.45, -.55, 6.2, .8, .16, .12)
    k.box("board", 2.45, -.5, 7.72, 1.12, .5, .24, no_shadow=True)
    for y, z in ((-.57, 7.72), (-.08, 7.96)):
        stroke(k, 2.45, y, z, 1.16, .16, .12)
    for x in (1.95, 2.95):
        stroke(k, x, -.55, 7.72, .16, .4, .12)
        stroke(k, x, -.55, 7.96, .16, .12, .6)
