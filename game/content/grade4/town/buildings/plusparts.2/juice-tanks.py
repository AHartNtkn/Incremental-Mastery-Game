"""Two tanks of juice, strawberry and lime, for filling lollies."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    x, y = 2.0, -1.45
    k.box("navy", x, y - .4, 0, 1.3, .8, .22)
    for side, c in ((-.36, S["STRAW"]), (.36, S["LIME"])):
        k.cyl("white", x + side, y, .22, .26, .55, colour=c)
        k.cyl("metal", x + side, y, .77, .28, .12)
        k.box("metal", x + side, y - .45, .24, .16, .16, .18)
