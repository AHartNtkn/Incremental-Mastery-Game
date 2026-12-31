"""The circle painter's first day: a cardboard house, a canvas on its roof, and a giant brush that has swung three quarters of
the way round from the top, leaving a thin red line behind it."""
import runpy
from pathlib import Path

H = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    k.at(0, -H["FWD"])
    CZ, R, prism, ring, disc = H["CZ"], H["R"], H["prism"], H["ring"], H["disc"]
    k.box("card", 0, 0, 0, 6.2, 2.3, 2.8)
    k.door(0, 0, step=False)
    k.windows((-2.2, 2.2), 0, 1.15, .8, .9)

    # the round canvas
    disc(k, "white", R, -.38, d=.38)
    disc(k, "cream", 2.5, -.39, colour=H["CANVAS"])
    ring(k, "red", 1.95, 2.18, 0, 270, -.43)

    # the brush, swung round to nine o'clock: a long handle, a narrow collar, broad bristles dripping red
    k.box("wood", -.76, -.8, CZ - .28, 1.52, .22, .56)
    k.disc("wood", 0, -.8, CZ, .22, .22)
    k.box("metal", -1.69, -.86, CZ - .72, .36, .28, 1.44)
    prism(k, "bread", [(-1.85, CZ - .78), (-1.85, CZ + .78), (-2.52, CZ + 1.3), (-2.52, CZ - 1.3)], -.84, .24)
    prism(k, "red", [(-2.52, CZ - 1.3), (-2.52, CZ + 1.3), (-2.97, CZ + 1.3), (-3.33, CZ + .8), (-3.33, CZ - .9), (-2.97, CZ - 1.3)], -.86, .26)
    for dz in (-.45, .4):   # its hairs
        prism(k, "card", [(-1.85, CZ + dz * .5 - .07), (-1.85, CZ + dz * .5 + .07), (-2.52, CZ + dz + .07), (-2.52, CZ + dz - .07)], -.88, .08, no_shadow=True)
    for x, long in ((-3.17, .8), (-2.75, 1.45)):   # dripping
        z = CZ - 1.15 - long
        k.box("red", x, -.87, z, .24, .2, long + .2, no_shadow=True)
        k.disc("red", x, -.87, z, .17, .2, no_shadow=True)
    k.disc("brass", 0, -1.0, CZ, .14, .14)
