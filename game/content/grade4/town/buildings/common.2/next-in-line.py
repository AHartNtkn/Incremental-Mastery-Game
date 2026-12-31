"""Two more pencils, waiting their turn in the other half of the bottom bunk."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    P["waiting"](k, 1)
