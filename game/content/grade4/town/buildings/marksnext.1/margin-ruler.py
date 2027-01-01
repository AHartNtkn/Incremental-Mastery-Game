"""The brass margin ruler under the roller, with its pointer on the next place."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    k.box("brass", 0, 2.64, 3.85, 5.4, .06, .65)
    for i in range(-4, 5):
        if i:
            k.box("black", i * .6, 2.6, 4.2, .1, .04, .3, no_shadow=True)
    for i, w in enumerate((.7, .5, .3, .1)):   # the pointer, on the next place
        k.box("black", 0, 2.6, 4.35 - i * .14, w, .04, .15, no_shadow=True)
