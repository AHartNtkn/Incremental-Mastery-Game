"""Wide shop windows with striped awnings."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    for x in (-1.52, 1.52):
        k.window(x, -.08, .4, .9, 1.15)
        k.awning(x, -.06, 1.88, 1.2, "red", "cream", d=.45)
