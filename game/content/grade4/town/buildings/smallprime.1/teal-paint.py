"""The walls painted duck-pond teal, fitting round the door and the windows."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    for i in range(80):
        x = -3.95 + .1 * i
        for a, b in P["wall_above"](x):
            k.box("teal", x, -.035, a, .1, .035, b - a)
