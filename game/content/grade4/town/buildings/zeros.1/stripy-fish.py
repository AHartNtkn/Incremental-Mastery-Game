"""Three striped angelfish move into the second tank."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    P["shoal"](k, 1, "angel")
