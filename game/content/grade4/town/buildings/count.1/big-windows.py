"""Wide shop windows to watch the ducks from."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    k.windows(P["WINDOWS"], 0, .8, 1.15, 1.15)
