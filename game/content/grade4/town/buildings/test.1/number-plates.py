"""A white plate for each little digit, with a brass lamp over it."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    for c, x in P["DIGITS"]:
        k.box("cream", x, -.14, 2.75, 1.15, .14, 1.9)
        P["digit"](k, c, x, -.22, 3.7, 2)
        k.box("brass", x, -.45, 4.65, .6, .35, .18)
