"""The dance floor's boards, folded down the middle, with a bare place each side where a dancer will stand."""
import math
import runpy
from pathlib import Path

W = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    def boards():
        inner, (cx, cy, a, b) = W["hull"](W["INNER"]), W["SPOT"]
        step = .04
        for i in range(round((1.6 - .3) / step + .49)):
            y0, y1 = -1.6 + i * step, min(-.3, -1.6 + (i + 1) * step)
            mid = (y0 + y1) / 2
            left, right = W["span"](inner, mid)
            q = 1 - ((mid - cy) / (b + .12)) ** 2
            parts = [(left, right - .13)] if q <= 0 else [(left, cx - (a + .12) * math.sqrt(q)), (cx + (a + .12) * math.sqrt(q), right - .13)]
            for p, r in parts:
                for side in (-1, 1):
                    W["flat"](k, "bread", [(side * p, y0), (side * r, y0), (side * r, y1), (side * p, y1)], 0, .1)
        for i in range(3):
            k.box("purple", 0, -1.52 + i * .46, .11, .28, .3, .05)
    k.on_ground(boards)
