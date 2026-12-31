"""The sun wakes up: two eyes, rosy cheeks and a wide smile."""
import runpy
from pathlib import Path

H = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    CZ, S = H["CZ"], H["S"]
    for side in (-1, 1):
        H["spot"](k, "black", side * .48, CZ - .22 * S, .17, .16, no_shadow=True)
        H["spot"](k, "pink", side * .72, CZ - .56 * S, .17, .16, no_shadow=True)
    H["arc"](k, "black", 242, 298, .7, .9, front=.16, no_shadow=True)
    for side in (-1, 1):
        H["spot"](k, "black", side * .4, CZ - .68 * S, .09, .17, no_shadow=True)
