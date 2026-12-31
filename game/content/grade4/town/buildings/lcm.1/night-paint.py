"""The walls painted midnight blue above the wainscot, with a cream line under the eaves."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    half, wall, peak = P["HALF"], P["WALL"], P["PEAK"]
    k.box("navy", 0, -.04, 1.94, 2 * half, .03, wall - 1.94, no_shadow=True)
    k.gable("navy", 0, -.04, wall, 2 * half, .03, peak - wall - .2, no_shadow=True)
    for side in (-1, 1):
        rise = (peak - .68) - (wall - .5)
        end, start = .95, half - .15
        k.leaning("cream", side * start, wall - .5, side * end, wall - .5 + rise * (1 - end / start), -.09, .2, .04, no_shadow=True)
