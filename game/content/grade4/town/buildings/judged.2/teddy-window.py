"""A big teddy bear looking out of the right window."""
import runpy
from pathlib import Path
s = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    s["sill"](k, 1.95)
    k.ball("card", 1.95, -.3, 1.3, .55)
    for dx in (-.45, .45):
        k.ball("card", 1.95 + dx, -.3, 1.85, .24)
    k.ball("cream", 1.95, -.76, 1.42, .23)
    k.ball("black", 1.95, -.98, 1.53, .1)
    for dx in (-.21, .21):
        k.ball("black", 1.95 + dx, -.76, 1.8, .1)
