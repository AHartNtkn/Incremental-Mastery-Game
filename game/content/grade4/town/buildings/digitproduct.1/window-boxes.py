"""A box full of pink flowers under each window."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    for x in S["WINDOWS"]:
        k.box("terracotta", x, -.22, .66, 1.22, .2, .26)
        for dx, mat in ((-.36, "pink"), (0, "pink"), (.36, "pink")):
            k.ball("leaf", x + dx, -.2, .96, .23)
            k.ball(mat, x + dx, -.34, 1.02, .16)
