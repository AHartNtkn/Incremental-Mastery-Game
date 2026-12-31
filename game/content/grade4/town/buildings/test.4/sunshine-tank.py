"""The tall tank with four yellow bands."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    P["tank"](k, -P["TANK"], 4, "yellow", "#ffc21f")
