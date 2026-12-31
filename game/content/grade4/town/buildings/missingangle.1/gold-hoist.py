"""The golden hoist: the crane that lets the last pane down, gilded from beam to knobs."""
import runpy
from pathlib import Path

H = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    for x in (-1.5, 1.5):
        k.box("yellow", x, 2.56, 6.6, .3, .3, 4.05, no_shadow=True)
        for z in (7.6, 8.8, 10.0):
            k.box("red", x, 2.54, z, .32, .3, .4, no_shadow=True)
        k.ball("brass", x, 2.5, 10.8, .16, no_shadow=True)
    k.box("yellow", 0, 2.55, 10.62, 2.9, .4, .36, no_shadow=True)
