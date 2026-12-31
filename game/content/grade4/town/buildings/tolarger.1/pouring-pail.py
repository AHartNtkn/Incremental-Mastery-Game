"""A red pail on a spade handle, pouring into the great one."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


import math


def draw(k):
    S["stand"](k, -1)
    x, z, tip = -S["SIDE"] - .1, S["TOPSHELF"] + .95, .8
    c, s = math.cos(tip), math.sin(tip)
    at = lambda u, v: (x + c * u + s * v, z - s * u + c * v)

    def face(nu, nv, u, v):
        nx, nz = c * nu + s * nv, -s * nu + c * nv
        px, pz = at(u, v)
        return ((nx, 0, nz), nx * px + nz * pz)

    def part(mat, sides, v0, v1, y, d):
        k.poly(mat, sides + [face(0, -1, 0, v0), face(0, 1, 0, v1), ((0, -1, 0), -y), ((0, 1, 0), y + d)],
               (x - .95, y, z - 1.05), (x + .95, y + d, z + 1.05))

    a, h = (S["PT"] - S["PL"]) / 2, S["PH"]
    n = math.hypot(h, a)
    part("red", [face(h / n, -a / n, S["PL"] / 2, -h / 2), face(-h / n, -a / n, -S["PL"] / 2, -h / 2)], -h / 2, h / 2, .25, .5)
    part("cream", [face(1, 0, .81, 0), face(-1, 0, -.81, 0)], h / 2, h / 2 + .17, .2, .6)
    for i in range(31):
        t = math.pi * i / 30
        px, pz = at(.73 * math.cos(t), -.1 - .0 + .55 * math.sin(t) - .75 * math.sin(t))
        k.ball("metal", px, .2, pz, .07, no_shadow=True)
    lip = at(.75, h / 2 + .1)
    k.leaning("bluechalk", lip[0] - .1, lip[1] + .1, -1.68, lip[1] + .05, .05, .34, .1, no_shadow=True)
    k.leaning("bluechalk", -1.75, lip[1] + .2, -1.56, S["HIGH"] + .36, .05, .32, .1, no_shadow=True)
