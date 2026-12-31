"""A string of gumball lamps along the edge of the roof."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    half = P["HALF"] + .15
    k.box("white", 0, -.21, 3.42, 2 * half, .03, .43)
    for i in range(10):
        x = -half + .35 + i * (2 * half - .7) / 9
        k.ball(("yellow", "orange", "teal")[i % 3], x, -.45, 3.87, .14, no_shadow=True)
