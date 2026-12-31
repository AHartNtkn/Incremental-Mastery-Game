"""A row of show-time bulbs over the door."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    k.box("darkwood", 0, -.16, 2.9, 3.5, .06, .26)
    for i in range(7):
        k.ball("lamp", -1.5 + i * .5, -.22, 3.02, .15, no_shadow=True, colour="#ffe28a")
