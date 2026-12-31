"""The giant funnel, heaped with nine scoops."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    front = P["front"]
    front(k, "teal", .65, .9, 7.5, 7.9, .5, .5)
    front(k, "teal", .65, .9, 7.9, 8.6, .55, 1.66)
    front(k, "teal", .65, .9, 8.5, 10.6, 1.66, 1.66)
    k.box("teal", 0, .55, 8.45, 3.32, .12, 2.2, text="423", ink="white", letter=3)
    k.box("white", 0, .6, 10.6, 3.32, .35, .15)
    for x, mat in zip((-.99, -.33, .33, .99), ("cocoa", "pink", "cream", "cocoa")):
        k.ball(mat, x, 2.35, 10.58, .42)
    for x, mat in zip((-1.24, -.62, 0, .62, 1.24), ("pink", "cream", "cocoa", "pink", "cream")):
        k.ball(mat, x, 1.45, 10.56, .42)
