"""Big round portholes, to watch the swimmers through."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    for x in S["WINDOWS"]:
        k.disc("white", x, -.22, 1.15, .55, .1)
        k.disc("window", x, -.28, 1.15, .38, .1)
