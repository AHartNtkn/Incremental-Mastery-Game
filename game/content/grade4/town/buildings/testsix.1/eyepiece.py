# A grand brass eyepiece to peep into.
from pathlib import Path
import runpy

B = runpy.run_path(str(Path(__file__).with_name("building.py")))



def draw(k):
    k.leaning("yellow", -.77, 10.26, -.9, 10.66, .7, 1.9, 1.15)
    k.leaning("black", -.9, 10.66, -1.05, 11.12, .75, 1.35, 1.0)
