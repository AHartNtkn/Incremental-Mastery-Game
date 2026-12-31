"""The young tuft grows into a great feathery top."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    P["sprite"](k, P["leaves"](((-19, 11), (19, 11), (-14, 24), (14, 24), (0, 31)), 34, 67, 1.15), 3.55)
