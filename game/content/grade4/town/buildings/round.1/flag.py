"""A great yellow flag at halfway, flying toward 40."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    z = B["HIGH"] + 3.45
    k.box("darkwood", 0, .6, z, .2, .16, 1.35, no_shadow=True)
    k.poly("yellow", [((-1, 0, 0), -.1), ((.3, 0, .95), .3 * 1.9 + .95 * (z + .8)), ((.3, 0, -.95), .3 * 1.9 - .95 * (z + .8)),
                      ((0, -1, 0), -.6), ((0, 1, 0), .74)], (.1, .6, z + .2), (1.9, .74, z + 1.4), colour=B["YELLOW"], no_shadow=True)
    k.ball("cream", 0, .65, z + 1.45, .2, no_shadow=True)
