"""A long trough of seedlings under the big wing."""

from pathlib import Path
from runpy import run_path

P = run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    P["trough"](k, -2.2, 3.8, 6)
