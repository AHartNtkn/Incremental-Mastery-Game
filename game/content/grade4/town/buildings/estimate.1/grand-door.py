"""A red door with a gold knob, and the lanterns beside it lit."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    k.door(0, -.02, 0, mat="red", step=False)
    k.ball("brass", .32, -.26, .85, .13)
    P["lanterns"](k, "lamp", .02)
