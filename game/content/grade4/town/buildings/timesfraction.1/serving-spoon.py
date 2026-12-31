"""A serving spoon as tall as the walls, leaning on the left end."""
from pathlib import Path
import runpy

J = runpy.run_path(str(Path(__file__).with_name("_jelly.py")))


def draw(k):
    x = -5.58
    k.cyl("metal", x, -.1, 0, .17, 3.0)
    k.ball("metal", x, -.1, .2, .27)
    k.ball("metal", x, -.1, 3.75, .4, 1.9)
    k.ball("metal", x, -.4, 3.75, .24, 2.0, colour="#745f99")
    k.box("white", x - .16, -.72, 3.6, .12, .06, .55, colour="#ffffff", no_shadow=True)
