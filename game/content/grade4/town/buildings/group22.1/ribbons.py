"""Every parcel tied with a red ribbon and a bow."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def bow(k, x, y, z):
    k.box("red", x, y, z, .26, .06, 1.0)
    for side in (-.26, .26):
        k.ball("red", x + side, y - .06, z + .82, .15)


def draw(k):
    for x, z in B["PARCELS"]:
        bow(k, x, -.68, z)
    bow(k, 2.95, -1.66, .1)
