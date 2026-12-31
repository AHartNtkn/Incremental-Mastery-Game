"""The six on the right, new and long."""
import runpy
from pathlib import Path

p = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    p["standing"](k, range(6, 12), p["TALL"])
