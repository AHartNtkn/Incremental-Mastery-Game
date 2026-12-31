"""Two more lots wait their turn on the cat's shelf."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    B["crate"](k, -.65, 1.15, 6.0, 1.2, .75)
    B["crate"](k, -.65, 1.2, 6.75, .95, .42)
