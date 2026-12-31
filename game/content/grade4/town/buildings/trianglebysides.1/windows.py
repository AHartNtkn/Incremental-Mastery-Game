"""The four shutters open onto lit windows, and flowers come up in the wings' boxes."""
import runpy
from pathlib import Path

T = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    T["repaint"](k, "shutter", "window")
    for side in (-1, 1):
        for i in range(3):
            k.ball("red" if i % 2 == 0 else "lamp", 3.55 * side - .42 + .42 * i, .22, .5, .18)
