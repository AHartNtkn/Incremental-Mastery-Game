"""The little glasshouse: walls and a pitched roof of glass round the three columns."""

from pathlib import Path
from runpy import run_path

P = run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    P["wing"](k, 3.1, 4.93, P["ONE"], .2, 1)
