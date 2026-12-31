"""A red front door with a round peephole and a glowing lamp over it."""
import runpy
from pathlib import Path

s = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    k.door(0, -.004, 0, mat="red", step=False)
    k.disc("cream", 0, -.19, 1.3, .34, .03)
    k.disc("window", 0, -.21, 1.3, .22, .03)
    k.box("yellow", .35, -.2, .65, .2, .04, .25)
    k.ball("lamp", 0, -.253, 2.17, .28, no_shadow=True)
