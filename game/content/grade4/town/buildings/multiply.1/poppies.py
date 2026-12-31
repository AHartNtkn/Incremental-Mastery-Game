"""Twenty poppies: two rows of ten."""

from pathlib import Path
from runpy import run_path

P = run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    P["bed"](k, *P["TEN"], P["HIGH_ROWS"], 2, "red")
