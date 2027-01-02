"""Night-purple paint with gold stars round the door."""
import runpy
from pathlib import Path
s = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    for side in s["SIDES"]:
        k.box("purple", side * 1.14, -.13, 0, .7, .03, 2.3, no_shadow=True)
        s["star"](k, side * 1.14, -.17, 1.6, .28)
        s["star"](k, side * 1.14, -.17, .7, .28)
