"""A golden ledge along the whole front, under the first case."""
import runpy
from pathlib import Path

m = runpy.run_path(str(Path(__file__).with_name("parts.py")))
P = m["P"]


def draw(k):
    k.box("white", 0, -.16, P(m["GROUND"]), 7.9, .08, P(3), colour="#f9cc69", no_shadow=True)
    for i in range(13):
        k.box("white", -3.6 + i * .6, -.19, P(m["GROUND"] + 1), .2, .03, P(1), colour="#9e3443", no_shadow=True)
