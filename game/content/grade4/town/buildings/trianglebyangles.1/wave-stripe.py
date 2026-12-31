"""A cherry-red wave painted along the bottom of the hull."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    for s in (-1, 1):
        S["shape"](k, "red", [(s * .82, .13), (s * 2.82, .13), (s * 2.92, .5), (s * .82, .5)], -.06, .08)
        for x in (1.1, 1.66, 2.22, 2.7):
            k.disc("red", s * x, -.065, .41, .21, .05)
