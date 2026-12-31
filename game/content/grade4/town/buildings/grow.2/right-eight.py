"""Four rabbits move into the right half of the top row."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    P["rabbits"](k, P["ROWS"][3], P["places"](8)[4:8])
