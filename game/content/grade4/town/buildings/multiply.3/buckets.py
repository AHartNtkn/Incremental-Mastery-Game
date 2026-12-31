"""Tin buckets crammed with cut flowers."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    for x, h, heads in ((-4.35, .62, ("pink", "yellow", "red")), (-3.3, .55, ("white", "red", "white"))):
        k.cone("metal", x, -1.5, 0, .34, .48, h)
        for (dx, dz), mat in zip(((-.28, .28), (.28, .32), (0, .62)), heads):
            k.ball("leaf", x + dx * .6, -1.5, h + dz - .2, .28)
            k.ball(mat, x + dx, -1.6, h + dz, .26)
