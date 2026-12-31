"""The doorway: painted, with a cream frame, a striped awning and a doorstep."""
from pathlib import Path
import runpy

J = runpy.run_path(str(Path(__file__).with_name("_jelly.py")))


def draw(k):
    k.box("purple", 0, -.08, 0, 2.1, .06, 2.6)
    k.door(0)
    k.awning(0, -.06, 2.5, 2.05, "red", "white", d=.5)
