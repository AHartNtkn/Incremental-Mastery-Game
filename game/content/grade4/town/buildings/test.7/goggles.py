"""A professor's goggles, pushed up on its forehead."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    face = P["face"]
    for i in range(41):
        x = -1.75 + 3.5 * i / 40
        face(k, "black", x, .98 - .1 * (x / 1.75) ** 2, .14)
    for s in (-1, 1):
        face(k, "brass", s * .62, 1.0, .48, -.05)
        face(k, "window", s * .62, 1.0, .33, .27)
        face(k, "white", s * .62 - .1, 1.1, .1, .5)
