"""A striped paper napkin round every cone."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    front = P["front"]
    half = lambda z: .06 + (z - 2.4) * .86 / 2 - .03
    for x, _, _ in P["CONES"]:
        k.at(x, 0)
        front(k, "white", -.77, .02, 2.8, 3.6, half(2.8), half(3.6))
        for z in (2.95, 3.3):
            front(k, "red", -.78, .01, z, z + .18, half(z), half(z + .18))
    k.at(0, 0)
