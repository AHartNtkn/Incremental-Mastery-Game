"""The hall of mirrors: a great looking-glass on a plain purple house, a circle and a triangle looking into it, and the same two, the other way round, looking back."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    H, R, LOW, HIGH = (S[n] for n in ("H", "R", "LOW", "HIGH"))
    k.box("purple", 0, 0, 0, 2 * S["HALF"], 1.6, H)
    k.box("purple", 0, -.4, 0, 2.5, 2.0, H)
    k.door(0, -.4, 0)
    k.windows([side * x for side in (-1, 1) for x, _ in S["WINDOWS"]], 0, .6, .75, .95)
    for side in (-1, 1):
        S["circle"](k, side)
        S["triangle"](k, side)
    k.box("red", 0, .05, H, 1.5, .5, .35)
    for mat, r, y, t, paint in (("yellow", R, -.1, .4, {"colour": "#ffe000"}), ("bluechalk", R - .28, -.2, .1, {})):
        k.disc(mat, 0, y, LOW, r, t, **paint)
        k.disc(mat, 0, y, HIGH, r, t, **paint)
        k.box(mat, 0, y, LOW, 2 * r, t, HIGH - LOW, **paint)
    for x0, z0, x1, z1, t in ((-.4, 5.4, .2, 7.0, .26), (-.1, 4.7, .4, 6.0, .14)):
        k.leaning("white", x0, z0, x1, z1, -.24, t, .04)
