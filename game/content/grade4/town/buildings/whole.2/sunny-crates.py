"""Every crate, on the roof and in the air, painted sunshine yellow."""
from pathlib import Path
import runpy
B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    B["crates"](k, "yellow", .03)
