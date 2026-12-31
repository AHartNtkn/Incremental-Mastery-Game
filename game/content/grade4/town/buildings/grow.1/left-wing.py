"""A little pot house on the left, with its own young plant."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    P["wing"](k, -1)
