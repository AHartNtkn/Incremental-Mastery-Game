"""Half an orange slice over the door."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    for i in range(3):
        B["wedge"](k, 0, 2.3, -.45, 60 * i, 60 * i + 60, r=.95, gap=.06, deep=.35)
