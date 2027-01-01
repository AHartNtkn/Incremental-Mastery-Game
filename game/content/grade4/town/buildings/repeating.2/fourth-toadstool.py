"""The next one: the biggest toadstool, and a giant paintbrush dabbing its fourth spot."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    P["toadstool"](k, 3, (0, 1, 3))
    x, r, z, CY = P["XS"][3], P["RS"][3], P["ZS"][3], P["CY"]
    a, b = P["FACES"][4][2]
    du = (.17 + b) * r
    y = .75
    # where the dab is, as we see it: across, and up in screen units
    sx, su = x + a * r, (CY + z) * .7 + du

    def stroke(mat, d0, d1, thick, depth=0.0):
        """A piece of the brush, from d0 to d1 along its length up and to the left of the dab."""
        ux, uu = -.92, .39
        p, q = [(sx + ux * d, (su + uu * d) / .7 - (y - depth)) for d in (d0, d1)]
        k.leaning(mat, p[0], p[1], q[0], q[1], y - depth, thick, .2, no_shadow=True)

    P["spot"](k, x, r, z, a * r, du, .3)
    stroke("white", -.1, .42, .95, .03)
    stroke("crust", .42, .85, .95)
    stroke("metal", .85, 1.4, .8, .02)
    stroke("yellow", 1.4, 2.5, .42)
    stroke("blue", 2.5, 2.85, .55, .01)
    # a drop of white falling from the bristles
    for dz, rad in ((0, .32), (.3, .2), (.52, .11)):
        k.ball("white", sx - .2, y - .2, (su - 1.0) / .7 - y + .2 + dz, rad, no_shadow=True)
