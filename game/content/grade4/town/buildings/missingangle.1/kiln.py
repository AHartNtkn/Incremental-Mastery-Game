"""The glowing kiln: a brick wing where the glass is melted, with its chimney."""
import runpy
from pathlib import Path

H = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    x = 3.95
    k.box("terracotta", x, 0, 0, 1.7, 2.2, 2.3)
    k.box("terracotta", x + .42, 1.0, 2.3, .6, .6, 2.3)
    k.box("black", x + .42, .95, 4.6, .76, .7, .22, no_shadow=True)
    k.gable(H["ROOF"], x, -.2, 2.3, 1.95, 2.4, 1.1)
    k.box("white", x, -.24, 2.25, 1.95, .1, .16, no_shadow=True)
    k.disc("white", x, -.08, .95, .72, .1, no_shadow=True)
    k.box("white", x, -.08, .2, 1.44, .1, .75, no_shadow=True)
    k.disc("black", x, -.14, .95, .52, .1, no_shadow=True)
    k.box("black", x, -.14, .35, 1.04, .1, .6, no_shadow=True)
    for dx, mat, r, z in ((-.22, "orange", .26, .62), (.2, "orange", .3, .66), (0, "yellow", .26, .58)):
        k.ball(mat, x + dx, -.18, z, r, 1.3, no_shadow=True)
