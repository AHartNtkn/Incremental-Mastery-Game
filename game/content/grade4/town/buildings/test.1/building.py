"""The detective's house: a long number on its front, and a giant magnifying glass on the last digit."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    k.box("navy", -.6, 0, 0, 9.4, 3, 4.9)
    k.box("cream", -.6, -.12, 4.9, 9.8, 3.24, .3)
    k.gable("wood", -.6, 0, 5.2, 9.4, 3.1, 1.7, ridge="x")
    k.box("darkwood", -.6, 1.4, 6.85, 9.6, .3, .22)
    for c, x in P["DIGITS"]:
        P["digit"](k, c, x, -.1, 3.7, 2, "cream")
    k.door(-2.85, 0, 0, mat="lightwood")
    for x in (-4.55, -1.15):
        k.window(x, 0, .65, .7, 1.1)
    # the glass
    cx, cz, r = P["CX"], P["CZ"], P["R"]
    k.leaning("darkwood", 3.5, 2.1, 5.35, .15, -1.3, .85, .6)
    k.leaning("brass", 3.45, 2.15, 4.05, 1.52, -1.4, 1.0, .7)
    P["oval"](k, "metal", cx, -.85, cz, r, r * 10 / 7, .55)
    P["oval"](k, "glass", cx, -.95, cz, r - .42, (r - .42) * 10 / 7, .12, colour="#f6f3ea")
    P["digit"](k, "4", cx + .05, -1.05, cz, 7)
