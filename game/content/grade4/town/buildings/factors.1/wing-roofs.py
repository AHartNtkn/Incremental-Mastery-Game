"""The long bottom roof in orange tiles."""
import runpy
from pathlib import Path

m = runpy.run_path(str(Path(__file__).with_name("parts.py")))
P = m["P"]


def draw(k):
    m["roof"](k, 0, "#f4964c", front=-.18, lift=.04)
