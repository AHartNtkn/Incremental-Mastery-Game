"""The bare boards downstairs painted gold."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    P["house"](k, "yellow", 0, 2.6, colour=P["LIGHT"])
