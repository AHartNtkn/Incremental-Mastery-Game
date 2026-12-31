"""A pink scallop shell shades the front door."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    x = P["TOWER"]
    for side in (-.9, .9):                                 # the wall round the door, sea blue
        k.box("blue", x + side, .15, 0, .22, .05, 3.2)
    k.box("blue", x, .15, 2.0, 2.02, .05, 1.2)

    def dot(i, j, w, colour, out):
        k.box("pink", x + (i + w / 2) * .1, -out, 2.1 + j / 7, w * .1, .04, 1 / 7 + .001, colour=colour)

    for j, (i, w) in enumerate(((-2, 4), (-4, 8), (-5, 10), (-6, 12), (-7, 14), (-8, 16), (-8, 16))):
        dot(i, j, w, "#ffc4c4", .1)
    for i in (-7, -3, 1, 5):                               # the bumps of its edge
        dot(i, 7, 2, "#ffc4c4", .1)
    for j in range(1, 7):                                  # ribs fanning up from the hinge
        for slope in (-1.05, -.4, .4, 1.05):
            dot(int(round(slope * (j + .5) - .5)), j, 1, "#e16052", .12)
    dot(-3, -1, 6, "#ffeea2", .14)
