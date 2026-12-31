"""Two round spots, one each side of the fold, where the mirror dancers stand."""
import runpy
from pathlib import Path

W = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    def spots():
        cx, cy, a, b = W["SPOT"]
        for side in (-1, 1):
            W["flat"](k, "orange", W["oval"](side * cx, cy, a, b, n=32), 0, .1)
            W["flat"](k, "teal", W["oval"](side * cx, cy, a * .6, b * .56, n=24), .1, .03)
    k.on_ground(spots)
