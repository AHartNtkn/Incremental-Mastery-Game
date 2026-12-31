"""A little pizzeria. Its baker's giant paddle lifts one whole pizza and one quarter off the roof, where one whole and two quarters stay."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    H = P["H"]
    k.box("green", 0, 0, 0, 2 * H, 3.05, 1.25)
    k.box("lightwood", 0, 0, 1.25, 2 * H, 3.05, 2.35)
    k.box("card", 0, -.1, 3.6, 6.3, 3.25, .25)
    for x in (-2.0, 2.0):
        k.window(x, 0, 1.3, 1.3, .9)
    k.door(0, 0, 0, 1.2, 1.8, mat="darkwood")
    # the little brick oven, round-topped, a fire in its arch
    k.box("terracotta", -3.6, .1, 0, .76, 1.2, .95, no_shadow=True)
    k.disc("terracotta", -3.6, .1, .95, .38, 1.2, no_shadow=True)
    k.disc("cream", -3.6, .06, .85, .34, .04, no_shadow=True)
    k.box("cream", -3.6, .06, .2, .68, .04, .65, no_shadow=True)
    k.disc("black", -3.6, .02, .85, .24, .04, no_shadow=True)
    k.box("black", -3.6, .02, .3, .48, .04, .55, no_shadow=True)
    k.box("orange", -3.6, -.02, .3, .38, .04, .38, no_shadow=True)
    k.box("yellow", -3.6, -.06, .3, .18, .04, .26, no_shadow=True)
    # the plates, the pizzas, and the paddle carrying its share away
    for x in (-1.4, 1.4):
        P["slab"](k, "white", x, P["ROOF_Y"], 3.9, 1.29, .15)
    z = P["PADDLE_Z"]
    k.leaning("wood", 3.0, 3.9, 2.2, z + .1, 2.4, .45, .35, no_shadow=True)
    P["paddle"](k, "lightwood", 0, z, .3)
    P["dough"](k)
