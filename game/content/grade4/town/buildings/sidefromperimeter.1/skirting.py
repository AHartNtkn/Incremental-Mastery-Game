"""Blue and white tiles along the foot of the walls."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))
shape, flat, round_ = B["shape"], B["flat"], B["round_"]


def draw(k):
    for s in (-1, 1):
        for i in range(5):
            k.box("white" if i % 2 else "blue", s * (1.35 + i * .37), -.08, 0, .37, .08, .36)
