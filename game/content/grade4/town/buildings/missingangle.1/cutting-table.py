"""The cutting table, strewn with bright pieces of glass."""
import runpy
from pathlib import Path

H = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    x = 3.95
    for side in (-.75, .75):
        k.box("darkwood", x + side, -1.85, 0, .18, .7, .55)
    k.box("lightwood", x, -1.98, .55, 1.9, .9, .18)
    for dx, dy, mat, a in ((-.5, -1.55, "teal", .3), (.1, -1.45, "pink", -.4), (.45, -1.6, "blue", .15), (-.1, -1.65, "yellow", .7), (.55, -1.45, "red", .9)):
        k.turned(mat, x + dx, dy, .73, .5, .34, .1, a)
