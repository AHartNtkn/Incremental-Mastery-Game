"""Tangerine Porch Roof: the doorway gets an orange roof and posts, a red door and a little round window."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    S["porch"](k, "orange", .02)
    k.box("door", 0, .985, 0, 1.2, .12, 1.8, colour="#c8423a")
    for side in (-1, 1):
        k.box("orange", side * .74, 1.12, .2, .22, .1, 1.95)
    k.disc("cream", 0, .93, 2.42, .2, .1)
    k.disc("window", 0, .9, 2.42, .12, .1)
