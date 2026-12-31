"""The two folded points of a paper boat, one at each end."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    for s in (-1, 1):
        S["shape"](k, "red", [(s * 2.6, 2.95), (s * 3.9, 2.95), (s * 3.9, 4.12)], -.1, .4)
        S["shape"](k, "white", [(s * 3.28, 2.95), (s * 3.9, 2.95), (s * 3.9, 3.6)], -.14, .04, no_shadow=True)
