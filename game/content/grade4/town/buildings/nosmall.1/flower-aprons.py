"""A flower on all six aprons."""
from pathlib import Path
import runpy

doll = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    for s, mat in zip(doll["SIDES"], ("red", "blue")):
        for place, R, little in ((doll["BIGS"], doll["BIG"], False), (doll["MIDS"], doll["MID"], True), (doll["SMALLS"], doll["SMALL"], True)):
            x, y, z, r = doll["apron_at"](s * place[0], place[1], place[2], R, little)
            f = max(.1, r * .3)
            for dx, dz in ((-1, 0), (1, 0), (0, 1), (0, -1)):
                k.disc(mat, x + dx * f, y - .07, z + dz * f, f * .85, .1, no_shadow=True)
            k.disc("yellow", x, y - .11, z, f * .8, .1, no_shadow=True)
