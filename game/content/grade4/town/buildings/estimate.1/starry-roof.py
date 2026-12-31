"""The card roof painted night purple and strewn with stars."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    P["roof"](k, "purple", .02)
    for x, y in ((-3.1, .6), (-2.3, 1.9), (3.1, .6), (2.3, 1.9)):
        k.turned("yellow", x, y, 7.32, .6, .6, .06, .785, colour=P["GOLD"], no_shadow=True)
