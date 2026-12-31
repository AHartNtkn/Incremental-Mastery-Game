"""A red front door with a round window."""
import runpy
from pathlib import Path

p = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    k.box("red", 0, -.24, 0, 1.2, .12, 1.8)
    k.disc("cream", 0, -.3, 1.25, .34, .06)
    k.disc("window", 0, -.34, 1.25, .22, .06)
    k.ball("yellow", .36, -.32, .75, .13)
