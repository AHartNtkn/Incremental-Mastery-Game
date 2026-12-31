"""A golden crown on top of the post."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    k.box("yellow", 0, 1.95, 9.12, 1.5, .5, .45)
    for x in (-.6, 0, .6):
        k.cone("yellow", x, 2.2, 9.55, .26, .04, .6 if x else .8)
    k.ball("red", 0, 2.2, 10.42, .2)
    k.ball("red", 0, 1.9, 9.35, .18)
