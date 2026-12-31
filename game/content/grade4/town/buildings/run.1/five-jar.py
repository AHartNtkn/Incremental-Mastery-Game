"""The middle jar grows big enough to count its five marbles from the street."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    B["jar"](k, 0, B["CY"], 7.1, 1.32, 2.0, "yellow", .39, ((-.92, .48), (0, .48), (.92, .48), (-.47, 1.43), (.47, 1.43)))
