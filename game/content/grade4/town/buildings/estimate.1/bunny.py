"""Somebody peeps out of the hat, which gets its red ribbon."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    k.cyl("red", 0, 1.1, 7.6, 1.24, .45, no_shadow=True)
    k.ball("white", 0, .9, 9.25, .8, no_shadow=True)
    for x in (-.45, .45):
        k.ball("white", x, 1.25, 10.1, .32, 2.7, no_shadow=True)
        k.ball("pink", x, .97, 10.1, .15, 3.8, no_shadow=True)
        k.ball("black", x * .8, .12, 9.5, .14, no_shadow=True)
