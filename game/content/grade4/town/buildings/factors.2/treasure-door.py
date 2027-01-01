"""A golden door, with sunken treasure heaped behind its round window."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    x = P["TOWER"]
    k.box("red", x, -.2, 0, 1.4, .04, 1.9, colour="#9e3443")
    k.disc("brass", x, -.22, 1.08, .7, .02)                         # a round window, rimmed
    k.disc("navy", x, -.26, 1.08, .6, .02)
    for j, (i, w) in enumerate(((-4, 8), (-6, 12), (-5, 9), (-3, 6), (-2, 3))):   # a mound of gold in the bottom of it
        k.box("yellow", x + (i + w / 2) * .1, -.3, .53 + j / 7, w * .1, .02, 1 / 7 + .001, colour="#ffeea2")
    for i, j in ((-4, 0), (-1, 1), (2, 0), (-3, 2), (1, 2), (0, 3), (4, 1)):      # the edges of the coins
        k.box("yellow", x + (i + .5) * .1, -.32, .53 + j / 7, .1, .02, 1 / 7, colour="#e3b347")
    for dx, z, mat in ((-.3, 1.3, "red"), (.25, 1.15, "teal")):                   # jewels
        k.box(mat, x + dx, -.34, z, .2, .02, 1 / 7)
    for i, j in ((2, 5), (1, 6), (2, 6), (3, 6), (2, 7)):                           # a glint
        k.box("white", x + (i + .5) * .1, -.34, .53 + j / 7, .1, .02, 1 / 7, colour="#ffffff")
    for side in (-.62, .62):
        k.box("brass", x + side, -.24, 0, .12, .04, 1.9)
