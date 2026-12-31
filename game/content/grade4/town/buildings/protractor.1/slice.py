"""A sky-blue arc from one arm to the other, marking the angle between them."""
import runpy
from pathlib import Path

W = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    at = W["at"]
    for t in range(W["T1"], W["T2"], 5):
        W["slab"](k, "white", [at(.98, t), at(W["IN"] - .08, t), at(W["IN"] - .08, t + 5), at(.98, t + 5)], -.1, .08, no_shadow=True, colour="#a0e0ff")
