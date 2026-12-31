"""Golden Fins: a golden tail and a flapping fin for each fish."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    s, z = S["FISH"]
    for side in (-1, 1):
        S["tail"](k, "yellow", side, .265)
        S["topfin"](k, "yellow", side, .285)
        S["leaf"](k, "yellow", side, [(s - .2, z - .3), (s + .2, z - .1), (s + .25, z - .8)], .31)
