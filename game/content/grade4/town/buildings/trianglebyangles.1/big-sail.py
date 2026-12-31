"""The great mainsail, its square corner patched."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    S["sail"](k, [(.22, 3.4), (3.6, 3.4), (.22, 8.4)], 0, 1.45, .55)
