"""A sunny yellow roof with rows of tiles."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    half = P["HALF"] + .15
    k.box("yellow", 0, -.14, 3.83, 2 * half, 3.0, .04)
    for y in (.6, 1.4, 2.2):
        k.box("cheese", 0, y, 3.85, 2 * half, .15, .05)
