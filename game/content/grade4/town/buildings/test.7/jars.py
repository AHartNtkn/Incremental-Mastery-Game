"""Eight jumbo jars, three gumballs in every one."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    for side in (-1, 1):
        for i, ((jx, v, y), _) in enumerate(P["ARMS"]):
            x, z = side * jx, v - y
            k.disc("white", x, y, z, .87, .2)
            k.box("orange", x, y - .05, z + .8, .8, .25, .36)
            for dx, dz, m in ((-.37, -.25, "orange"), (.37, -.25, "teal"), (0, .4, "yellow")):
                k.ball(m, x + dx, y - .3, z + dz, .36)
            low = .25 if i == 0 else .55   # the arm's tip, round the glass
            k.ball("purple", side * (jx - .62), y - .55, v - y - low, .3)
