"""A teal roof on the beam, with a round sound shell behind the golden note."""
import runpy
from pathlib import Path

W = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    top = W["TOP"] + .45
    k.box("teal", 0, .3, W["TOP"], 9.0, 1.5, .45)
    W["half_round"](k, "cream", 0, -.55, top, 2.0, .5)
    W["half_round"](k, "teal", 0, -.65, top, 1.65, .12)
