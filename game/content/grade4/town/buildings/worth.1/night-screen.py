"""The brown board turns into a deep blue picture screen, so the five rods shine."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))

def draw(k):
    k.box("navy", 0, .81, B["Z"], 5.12, .04, B["H"] - .12)
