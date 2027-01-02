"""The rack gets its pointed roof, with a great big divide sign."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    k.box("cream", 0, .85, 9.45, 3.5, 1.8, .16)
    k.gable("purple", 0, .75, 9.6, 3.7, 2.0, 1.35)
    k.box("cream", 0, .5, 8.8, 2.0, .2, 2.2)
    k.box("navy", 0, .42, 9.73, 1.5, .1, .38)
    for z in (9.0, 10.46):
        k.box("navy", 0, .42, z, .46, .1, .36)
