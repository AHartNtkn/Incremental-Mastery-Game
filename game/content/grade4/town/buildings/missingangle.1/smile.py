"""The sun wakes up: two small round eyes, rosy cheeks and a friendly smile."""
import runpy
from pathlib import Path

H = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    CZ, S = H["CZ"], H["S"]
    for side in (-1, 1):
        H["spot"](k, "black", side * .48, CZ - .22 * S, .13, .16, no_shadow=True)
        H["spot"](k, "pink", side * .74, CZ - .52 * S, .16, .16, no_shadow=True)
    H["arc"](k, "black", 232, 308, .8, .9, front=.16, no_shadow=True)
