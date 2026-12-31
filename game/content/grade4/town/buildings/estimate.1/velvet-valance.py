"""Scalloped velvet across the top of the stage, under a gold rail."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    for i in range(10):
        x = -3.6 + i * .8
        c = P["RED"] if i % 2 == 0 else P["DEEP"]
        k.box("red", x, -.4, 6.4, .8, .12, .45, colour=c, no_shadow=True)
        k.disc("red", x, -.4, 6.42, .36, .12, colour=c, no_shadow=True)
    k.box("brass", 0, -.45, 6.75, 8.0, .15, .2)
