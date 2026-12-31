"""The loft's tall pointed roof and its pink knob."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    x = B["LOFT"]
    k.gable("teal", x, -.1, B["TOP"], 2.3, 2.55, 1.9)
    k.box("cream", x, -.14, B["TOP"], 2.3, .08, .14)
