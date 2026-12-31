"""The second band, down to 2 and 6."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    B["arch"](k, "lamp", 2.95, 4.05, colour="#ffff66")
