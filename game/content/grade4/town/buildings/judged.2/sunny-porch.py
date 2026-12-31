"""A striped awning over a bright blue door."""
import runpy
from pathlib import Path
s = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    k.box("blue", 0, -.172, .012, 1.2, .12, 1.8)
    k.box("yellow", .36, -.19, .85, .18, .02, .25, colour=s["GOLD"])
    x, y, z, w, d = 0, 0, 3.15, 2.1, .55
    for i in range(3):
        left, part = x - w / 2 + i * w / 3, w / 3
        k.poly("white" if i % 2 else "teal", [((0, -.6, .8), -.6 * (y - d) + .8 * (z - .75 * d)), ((0, 1, 0), y), ((0, 0, -1), .95 * d - z), ((-1, 0, 0), -left), ((1, 0, 0), left + part)],
               (left, y - d, z - .95 * d), (left + part, y, z))
