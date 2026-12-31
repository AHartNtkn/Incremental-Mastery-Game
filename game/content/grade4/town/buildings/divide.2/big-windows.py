"""Two big shop windows in place of the little ones."""
import runpy
from pathlib import Path

p = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    k.windows((-2.35, 2.35), 0, 1.15, 1.3, 1.15)
