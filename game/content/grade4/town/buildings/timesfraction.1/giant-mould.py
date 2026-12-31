"""The giant mould in the middle."""
from pathlib import Path
import runpy

J = runpy.run_path(str(Path(__file__).with_name("_jelly.py")))


def draw(k):
    J["big"](k, 0, .14)
