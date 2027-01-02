"""The aquarium on its first day: four glass tanks one on another, three clownfish in the bottom one, and a plain white entrance."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    cx, sway, x = P["CX"], P["SWAY"], P["TOWER"]
    k.box("lightwood", cx, -.1, 0, 4.5, 2.3, .3)
    for row, z in enumerate(P["FOOT"]):
        k.box("water", cx + .1, .02, z, 5.2, 1.9, 1.6, colour=P["WATER"])
        for dx, dz, w in ((-2.3, 1.1, .14), (-2.15, 1.25, .3)):          # a glint: they are glass
            k.box("white", cx + dx, -.06, z + dz, w, .02, .15, colour="#ffffff")
        if row < 3:
            k.box("white", cx + sway[row] / 2, -.08, z + 1.6, 4.2, 2.1, .25)
    P["shoal"](k, 0, "clown")
    for z in P["FOOT"][1:]:                                 # the other tanks wait with their bubbles
        for dx, dz, w in ((-1.9, .35, .2), (-1.7, .75, .1), (-.1, .55, .2), (.1, .95, .1), (1.6, .35, .2)):
            k.box("white", cx + dx, -.02, z + dz, w, .02, w * 1.3, colour="#b0d3db")
    k.box("white", x, .2, 0, 2.0, 2.0, 5.0)
    k.door(x, .2)
