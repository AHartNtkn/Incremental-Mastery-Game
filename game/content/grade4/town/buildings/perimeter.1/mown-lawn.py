"""The middle of the lawn, from bed to bed, mown in stripes of its own two greens."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    H, D = B["H"], B["D"]
    for i in range(7):
        k.box("lightleaf", -1.2 + i * .4, 1.1, H, .4, D - 2.4, .09, colour="#98ca6c" if i % 2 == 0 else "#72a759")
