"""Wavy Seaweed: a green bank of weed up each side of the sea."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    for side in (-1, 1):
        S["rect"](k, "teal", side, S["SIDE"] + .01, S["LOW"] + .01, S["EDGE"], S["HIGH"] - .06, .03, thick=.05)
        for i in range(7):
            S["oval"](k, "lightleaf", side, (S["SIDE"] + S["EDGE"]) / 2 + (.11 if i % 2 else -.11), S["LOW"] + .44 + i * .575, .16, .39, .06)
