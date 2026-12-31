"""The front sail, with one wide corner patched."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    S["sail"](k, [(-.22, 8.4), (-3.7, 3.4), (-.22, 5.7)], 2, 1.45, .6)
