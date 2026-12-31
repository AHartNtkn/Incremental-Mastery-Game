"""The workshop painted teal, with round windows and a sunny striped awning."""
from pathlib import Path
import runpy

doll = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    k.box("teal", 0, -.03, .03, 2.86, .1, 2.37)
    for s in (-1, 1):
        k.disc("cream", s * 1.13, -.1, 1.05, .3, .1, no_shadow=True)
        k.disc("window", s * 1.13, -.14, 1.05, .2, .1, no_shadow=True)
    k.awning(0, -.12, 2.42, 2.86, a="yellow", b="white", d=.2)
