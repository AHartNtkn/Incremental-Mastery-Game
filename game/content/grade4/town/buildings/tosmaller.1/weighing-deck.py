"""The plank deck people queue on."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    k.box("lightwood", 0, -1.55, 0, 5.0, 1.4, .14)
    for x in (-2.3, 2.3):
        k.box("darkwood", x, -1.55, .14, .2, 1.4, .02)
