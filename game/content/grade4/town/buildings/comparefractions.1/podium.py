"""The winners' podium: gold in the middle, silver and bronze beside it."""
import runpy
from pathlib import Path


def draw(k):
    for x, h, colour, stone in ((1.3, .62, "#3f78c9", "blue"), (2.08, .9, "#f2bd3a", "yellow"), (2.86, .42, "#ea8a3c", "orange")):
        k.box(stone, x, -1.45, 0, .74, .5, h, colour=colour, no_shadow=True)
        k.disc("white", x, -1.49, h - .24, .13, .04, no_shadow=True)
