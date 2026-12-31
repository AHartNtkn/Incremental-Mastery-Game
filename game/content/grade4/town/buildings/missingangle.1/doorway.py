"""The grand doorway: white pillars, double doors and a striped awning."""
import runpy
from pathlib import Path

H = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    for x in (-.93, .93):
        k.box("white", x, -.3, 0, .34, .2, 2.0)
        k.box("brass", x, -.34, 1.75, .44, .25, .2, no_shadow=True)
    k.box("yellow", 0, -.2, 0, 1.4, .08, 1.9, no_shadow=True)
    for x in (-.32, .32):
        k.box("red", x, -.24, 0, .56, .08, 1.8, no_shadow=True)
        k.ball("brass", x * .35, -.3, .9, .11, no_shadow=True)
    k.awning(0, -.04, 2.3, 2.3, H["ROOF"], "white", .5)
