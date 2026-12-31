"""The tall tank with five green bands."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    P["tank"](k, P["TANK"], 5, "teal", "#4fd6b8")
