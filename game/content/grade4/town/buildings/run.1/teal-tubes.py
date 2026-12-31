"""The two grey tubes are painted teal."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    y = B["SIDE"] - .2
    for s in (-1, 1):
        k.box("teal", s * 3.0, y, 6.65, .36, .36, .9)
        k.box("teal", s * 2.23, y, 7.2, 1.9, .36, .36)
