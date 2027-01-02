"""Three spotted pufferfish move into the third tank."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    P["shoal"](k, 2, "puffer")
