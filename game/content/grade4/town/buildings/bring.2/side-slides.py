"""The two side chutes grow into golden slides, just like the middle one."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    for (a, b), side in zip(B["SLIDES"][::2], (-1, 1)):
        slide(k, a, b, side)


def slide(k, a, b, side):
    """A golden slide with a cream rail each side, and two balls on their way: the same on every slide."""
    B["band"](k, "yellow", a, b, -.26, .5, clip=side, colour="#ffff64")
    for rail in (-.6, .6):
        B["band"](k, "white", a, b, -.3, .11, off=rail, clip=side)
    for z in (2.35, 3.45):
        k.ball("red", B["at_z"](a, b, z), -.55, z, .36)
