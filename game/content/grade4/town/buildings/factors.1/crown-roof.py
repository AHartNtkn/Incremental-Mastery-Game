"""A pointed orange roof on the very top."""
import runpy
from pathlib import Path

m = runpy.run_path(str(Path(__file__).with_name("parts.py")))
P = m["P"]


def draw(k):
    m["roof"](k, 2, "#f4964c", front=-.18, lift=.04)
    k.gable("orange", 0, -.18, P(m["TOP"]), 2.66, 1.1, .6, no_shadow=True)
