"""The ball too many turns into a giant beach ball."""
import math
import runpy
from pathlib import Path
s = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    x, y, z, r = s["EXTRA"]
    # six slices meeting at a button that faces us, a little up and to one side
    axis = (-.2, -.56, .8)
    size = math.hypot(*axis)
    a = [c / size for c in axis]
    u = (a[2], 0, -a[0])
    size = math.hypot(*u)
    u = [c / size for c in u]
    v = (a[1] * u[2] - a[2] * u[1], a[2] * u[0] - a[0] * u[2], a[0] * u[1] - a[1] * u[0])
    side = lambda t: [-math.sin(t) * u[i] + math.cos(t) * v[i] for i in range(3)]
    for i, mat in enumerate(("red", "white", "teal", "red", "white", "teal")):
        t0, t1 = i * math.pi / 3 + .3, (i + 1) * math.pi / 3 + .3
        s["sphere"](k, mat, x, y, z, r, [([-c for c in side(t0)], 0), (side(t1), 0)], near=.004)
    k.ball("yellow", x + a[0] * r, y + a[1] * r - .02, z + a[2] * r + .02, .26, colour=s["GOLD"])
