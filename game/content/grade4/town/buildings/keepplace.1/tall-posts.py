"""The back posts grow tall and get brass knobs."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    for x in (-P["POST"], P["POST"]):
        k.box("wood", x, 2.14, 1.8, .36, .46, 5.0)
        k.box("lightwood", x, 2.12, 6.8, .42, .5, .18)
        k.ball("brass", x, 2.37, 7.27, .32)
