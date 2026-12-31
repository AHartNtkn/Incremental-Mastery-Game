"""The jelly works on its first day: a plain cardboard workshop with three small moulds on its roof, each three quarters full."""
from pathlib import Path
import runpy

J = runpy.run_path(str(Path(__file__).with_name("_jelly.py")))


def draw(k):
    H, ROOF = J["H"], J["ROOF"]
    k.box("card", 0, 0, 0, 10, 2.8, H)
    k.box("lightwood", 0, -.14, H, 10.4, 3.04, J["EAVE"])
    for x, lean in ((-3.5, -.07), (0, .07), (3.5, .07)):
        k.box("white", x, .95, ROOF, 1.9, .65, .16)
        J["jelly"](k, x, 1.08, ROOF + .16, .8, .55, 3, lean, swell=.15)
    k.door(0)
    for x in (-3.7, -2.3, 2.3, 3.7):
        k.window(x, 0, 1.15, .9, 1.1)
