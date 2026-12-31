"""The two grey tubes are painted teal."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    y = B["SIDE"] - .2
    for s in (-1, 1):
        k.box("teal", s * 3.0, y, 7.5, .36, .36, .8)
        k.box("teal", s * 2.37, y, 7.94, 1.62, .36, .36)
        k.box("teal", s * 1.74, y, 7.05, .36, .36, 1.2)
