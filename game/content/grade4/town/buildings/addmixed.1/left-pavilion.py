"""The left pavilion, with three quarters of a pie."""
import runpy
from pathlib import Path

C = runpy.run_path(str(Path(__file__).with_name("common.py")))


def draw(k):
    C["pavilion"](k, -3.62, (0, 1, 3))
