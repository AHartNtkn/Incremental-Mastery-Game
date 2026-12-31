"""A little trough of seedlings under the little wing."""

from pathlib import Path
from runpy import run_path

P = run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    P["trough"](k, 3.95, 1.6, 3)
