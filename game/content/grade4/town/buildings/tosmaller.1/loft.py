"""The counting loft: an upper room round the foot of the post."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    k.box("purple", 0, .1, 2.62, 2.8, 2.0, 2.0)
    k.box("cream", 0, .04, 4.55, 3.1, 2.12, .22)
    k.box("purple", 0, .25, 4.77, 2.7, 1.7, .08)
    for x in (-.65, .65):
        k.window(x, .1, 3.15, .75, .95)
