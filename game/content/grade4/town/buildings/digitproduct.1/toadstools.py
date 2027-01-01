"""Two spotted toadstool seats beside the path, for bedtime stories."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    for side in (-1, 1):
        x = S["DOOR"] + side * 1.3
        k.cyl("cream", x, -1.45, 0, .26, .5)
        k.cyl("red", x, -1.45, .5, .55, .22)
        k.cyl("red", x, -1.45, .72, .34, .14)
        for dx, dy in ((-.28, -.2), (.22, -.3), (.1, .15)):
            k.ball("white", x + dx, -1.45 + dy, .82, .11)
