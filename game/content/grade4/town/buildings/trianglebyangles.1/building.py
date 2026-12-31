"""Name a triangle by its angles: a little folded boat that is a house, one red sail on its tall mast, the widest corner
of the sail patched yellow. It is a square corner, so this is a right triangle."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    hull = [(-2.8, 0), (2.8, 0), (3.6, 2.6), (-3.6, 2.6)]
    S["shape"](k, "navy", hull, 0, 1.7)
    k.box("darkwood", 0, .05, 2.5, 6.9, 1.6, .12)
    S["shape"](k, "darkwood", [(-3.6, 2.3), (3.6, 2.3), (3.72, 2.7), (-3.72, 2.7)], -.06, .14)   # the gunwale
    S["shape"](k, "darkwood", [(-2.8, 0), (2.8, 0), (2.93, .42), (-2.93, .42)], -.03, .06)        # the keel
    k.door(0, 0, 0, step=False)
    for x in (-1.55, 1.55):
        k.window(x, 0, 1.0, .55, .55)
    S["shape"](k, "darkwood", [(-.19, 2.6), (.19, 2.6), (.19, 9.5), (-.19, 9.5)], .66, .2, S["LEAN"], no_shadow=True)
    S["sail"](k, [(.22, 3.4), (2.3, 3.4), (.22, 6.5)], 0, .8, .6)
