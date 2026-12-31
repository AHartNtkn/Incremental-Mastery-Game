"""The right half of the front: painted, with a window holding the one quarter left over."""
from pathlib import Path
import runpy

J = runpy.run_path(str(Path(__file__).with_name("_jelly.py")))


def draw(k):
    J["window"](k, 1)
    k.box("white", 3.03, -.3, .84, .34, .1, .42)
    k.box("white", 3.03, -.44, 1.22, 2.0, .22, .14)
    J["jelly"](k, 3.03, -.46, 1.36, .85, .42, 1, bands=1, swell=.13)
