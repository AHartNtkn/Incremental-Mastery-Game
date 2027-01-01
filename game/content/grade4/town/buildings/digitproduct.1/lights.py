"""A string of coloured bedtime lights."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    for a, b in ((-3.75, S["DOOR"] - 1.05), (S["DOOR"] + 1.05, 3.75)):
        k.box("black", (a + b) / 2, -.12, 2.72, b - a, .03, .08, no_shadow=True)
        n = int((b - a) / .42)
        for i in range(n):
            x = a + (i + .5) * (b - a) / n
            k.ball("lamp", x, -.16, 2.62, .15, no_shadow=True)
