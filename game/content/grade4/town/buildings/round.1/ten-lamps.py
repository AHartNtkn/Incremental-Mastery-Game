"""Ten Lamps under the track: five green, then five red."""
import runpy
from pathlib import Path
B = runpy.run_path(str(Path(__file__).with_name("building.py")))
top, DEEP, LOW = B["top"], B["DEEP"], B["LOW"]

LIFE = dict(does="dance", at=(.3, -.95, 0), face="front")


def draw(k):
    for i, x in enumerate((-1.8, -1.45, -1.1, -.75, -.4, .4, .75, 1.1, 1.45, 1.8)):
        k.ball("lamp" if i % 2 else "cream", x, -.3, top(x) - .42, .19)
