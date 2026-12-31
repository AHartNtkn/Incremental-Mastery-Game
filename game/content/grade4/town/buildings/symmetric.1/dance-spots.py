"""Two big round spots, one each side of the fold, where the mirror dancers stand."""
import runpy
from pathlib import Path

W = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    def spots():
        cx, cy, a, b = W["SPOT"]
        for side in (-1, 1):
            W["flat"](k, "orange", W["oval"](side * cx, cy, a, b, n=40), 0, .09)
            W["flat"](k, "cream", W["oval"](side * cx, cy, a * .72, b * .68, n=32), .09, .02)
            W["flat"](k, "teal", W["oval"](side * cx, cy, a * .42, b * .4, n=24), .11, .02)
    k.on_ground(spots)
