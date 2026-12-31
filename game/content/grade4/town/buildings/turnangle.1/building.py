"""The circle painter's first day: a cardboard house, a canvas on its roof, and a giant brush that has swung three quarters of
the way round from the top, leaving a thin red line behind it."""
import runpy
from pathlib import Path

H = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    CZ, R, prism, ring, disc = H["CZ"], H["R"], H["prism"], H["ring"], H["disc"]
    k.box("card", 0, 0, 0, 6.2, 3.0, 2.8)
    k.door(0, 0, step=False)
    k.windows((-2.2, 2.2), 0, 1.15, .8, .9)

    # the round canvas
    disc(k, "white", R, -.38, d=.38)
    disc(k, "cream", 2.78, -.39, colour=H["CANVAS"])
    ring(k, "red", 2.16, 2.42, 0, 270, -.43)

    # the brush, swung round to nine o'clock: a long handle, a narrow collar, broad bristles dripping red
    k.box("wood", -.85, -.8, CZ - .35, 1.7, .22, .7)
    k.disc("wood", 0, -.8, CZ, .28, .22)
    k.box("metal", -1.88, -.86, CZ - .72, .36, .28, 1.44)
    prism(k, "bread", [(-2.06, CZ - .78), (-2.06, CZ + .78), (-2.8, CZ + 1.3), (-2.8, CZ - 1.3)], -.84, .24)
    prism(k, "red", [(-2.8, CZ - 1.3), (-2.8, CZ + 1.3), (-3.3, CZ + 1.3), (-3.7, CZ + .8), (-3.7, CZ - .9), (-3.3, CZ - 1.3)], -.86, .26)
    for dz in (-.45, .4):   # its hairs
        prism(k, "card", [(-2.06, CZ + dz * .5 - .07), (-2.06, CZ + dz * .5 + .07), (-2.8, CZ + dz + .07), (-2.8, CZ + dz - .07)], -.88, .08, no_shadow=True)
    for x, long in ((-3.52, .85), (-3.05, 1.6)):   # dripping
        z = CZ - 1.15 - long
        k.box("red", x, -.87, z, .24, .2, long + .2, no_shadow=True)
        k.disc("red", x, -.87, z, .17, .2, no_shadow=True)
    k.disc("brass", 0, -1.0, CZ, .14, .14)
