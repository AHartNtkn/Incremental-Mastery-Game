"""Clownfish Stripes: two white bands on each fish."""
import math
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    s, z = S["FISH"]
    for side in (-1, 1):
        # cut to the fish's own round outline, so that they never touch the sea
        for a, b in ((.28, .6),):
            tall = lambda u: 1.06 * math.sqrt(1 - (u / .92) ** 2)
            S["leaf"](k, "white", side, [(s + a, z - tall(a)), (s + b, z - tall(b)), (s + b, z + tall(b)), (s + a, z + tall(a))], .31)
