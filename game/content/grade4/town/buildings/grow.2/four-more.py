"""Four rabbits move in on the third row."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    P["rabbits"](k, P["ROWS"][2], P["places"](4))
