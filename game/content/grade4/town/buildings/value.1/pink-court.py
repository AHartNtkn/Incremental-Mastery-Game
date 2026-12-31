"""The pink court, round the blue one."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    S["court"](k, "pink", .35, 1.9, "pinkchalk", 4.35, 1.05, .28)
