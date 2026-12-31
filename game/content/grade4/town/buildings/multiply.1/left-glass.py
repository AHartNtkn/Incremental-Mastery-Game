"""The big glasshouse: walls and a pitched roof of glass round the ten columns."""

from pathlib import Path
from runpy import run_path

P = run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    P["wing"](k, -4.93, .2, P["TEN"], .65, -1)
