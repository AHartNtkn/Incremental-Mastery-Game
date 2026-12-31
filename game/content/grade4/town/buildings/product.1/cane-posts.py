"""Two candy canes either side of the door."""
import math
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    for s in (-1, 1):
        x = .72 * s
        for i in range(6):
            k.cyl("white" if i % 2 else "red", x, -.34, i * .26, .13, .26)
        k.ball("red", x, -.34, 1.6, .17)
