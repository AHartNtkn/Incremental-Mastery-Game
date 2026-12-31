"""The funnel grows wide, with five marbles big enough to count from the street."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    B["funnel"](k, 6.95, 1.75, .38, ((-.9, 5.65), (0, 5.65), (.9, 5.65), (-.46, 6.52), (.46, 6.52)))
