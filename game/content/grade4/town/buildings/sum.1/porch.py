"""A stripy porch over the door, with a green double door under it."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    k.door(0, -.1, w=1.5, h=1.75, mat="green", step=False)
    k.box("cream", 0, -.3, 0, .1, .06, 1.75)
    for side in (-.22, .22):
        k.ball("yellow", side, -.34, .9, .13)
    k.awning(0, -.1, 2.5, 2.1, "yellow", "white", d=.45)
