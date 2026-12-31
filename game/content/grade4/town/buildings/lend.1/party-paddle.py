"""The paddle gets a red rim and a red grip."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    z = P["PADDLE_Z"]
    P["paddle"](k, "red", .25, z - .06, .3)
    k.leaning("red", 2.93, 5.5, 2.64, 6.5, 2.86, .55, .4, no_shadow=True)
