"""A white crest of pickets: a fence behind the beds, and the crest of the roofs once the glass is up."""

from pathlib import Path
from runpy import run_path

P = run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    back = P["Z0"] - .3 + 58 / P["PER"]
    for x0, x1 in ((-3.95, 0.0), (3.3, 4.5)):
        k.box("white", (x0 + x1) / 2, back + .05, .55, x1 - x0, .1, .15, no_shadow=True)
        n = round((x1 - x0) / .65)
        for i in range(n + 1):
            x = x0 + .1 + i * (x1 - x0 - .2) / n
            k.box("white", x, back, .3, .18, .18, .65, no_shadow=True)
            k.ball("terracotta", x, back + .09, 1.05, .16, no_shadow=True)
