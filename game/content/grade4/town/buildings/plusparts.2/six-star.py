"""A golden star with six points, one for every sixth, on top of the middle lolly."""
import math
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    z, R = S["TOP"] + .95, 1.0
    k.box("tape", 0, 1.3, S["TOP"] - .1, .3, .2, .5, colour="#f9cc69")
    for turn in (90, -90):                   # two triangles
        planes = [((0, -1, 0), -1.15), ((0, 1, 0), 1.4)]
        for i in range(3):
            a = math.radians(turn + 180 + 120 * i)
            n = (math.cos(a), 0, math.sin(a))
            planes.append((n, n[2] * z + R / 2))
        k.poly("white", planes, (-R, 1.15, z - R), (R, 1.4, z + R), colour="#ffeea2", no_shadow=True)
    k.ball("white", 0, 1.1, z, .26, colour="#ffffff", no_shadow=True)
