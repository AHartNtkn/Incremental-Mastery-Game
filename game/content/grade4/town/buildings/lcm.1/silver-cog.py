"""The little cog of eight teeth, silvered."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    P["cog"](k, P["SMALL"], "white", -.4701)
