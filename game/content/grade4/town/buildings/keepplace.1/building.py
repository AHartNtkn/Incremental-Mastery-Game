"""Test the top: a bunk-bed sleepover house. The top bunk is tried first: six sleepy pencils go two to a blanket with none over.
The bottom bunk's pencils are still waiting, wide awake."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    # the bottom bunk, two halves with the front door between them
    k.box("navy", 0, 1.7, 0, 5.9, .3, 3.2)
    for s in (-1, 1):
        k.box("cream", s * 1.9, -.28, 0, 2.1, 1.98, .7)
    P["waiting"](k, -1)
    k.box("wood", 0, 0, 0, 1.7, 1.7, 3.2)
    k.door(0, 0, w=1.2, h=1.8, mat="darkwood")
    # the top bunk
    k.box("wood", 0, -.3, 3.2, 6.0, 2.9, .55)
    k.box("cream", 0, -.22, 3.75, 5.9, 2.5, .2)
    k.box("wood", 0, 1.9, 3.95, 5.9, .3, 1.65)
    k.box("lightwood", 0, 1.85, 5.6, 5.9, .4, .2)
    for x in P["SLEEPERS"]:
        P["pencil"](k, x, .75, P["BED"], 1.45, False)
    for c in P["PAIRS"]:
        k.box("bluechalk", c, -.3, 3.95, 1.6, .7, .75)
    # four posts
    for x in (-P["POST"], P["POST"]):
        k.box("wood", x, -.4, 0, .36, .45, 4.45)
        k.box("lightwood", x, -.42, 4.45, .44, .5, .18)
        k.box("wood", x, 2.15, 0, .36, .45, 5.6)
