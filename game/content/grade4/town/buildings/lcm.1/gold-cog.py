"""The big cog of twelve teeth, gilded."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    P["cog"](k, P["BIG"], "yellow", -.5001, colour="#ffd65c")
