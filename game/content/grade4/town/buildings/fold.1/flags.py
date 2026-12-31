"""Twin Flags: a flag on each top corner, both pointing to the fold."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    H, W = S["H"], S["W"]
    for side in (-1, 1):
        s = W - .2
        S["rect"](k, "black", side, s - .07, H, s + .07, H + 1.0, -.3)
        S["leaf"](k, "red", side, [(s - .07, H + 1.0), (s - .07, H + .1), (s - 1.3, H + .55)], -.32)
