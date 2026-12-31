"""Paint the Sea: the deep teal water behind the fish, on both halves alike."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    for side in (-1, 1):
        S["rect"](k, "teal", side, 0, S["LOW"], S["SIDE"] - .03, S["HIGH"] - .08, .03, thick=.05)
