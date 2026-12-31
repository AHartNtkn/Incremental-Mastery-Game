"""The bare frame painted bright white."""
import runpy
from pathlib import Path

W = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    W["frame"](k, "cream", lift=.01)
