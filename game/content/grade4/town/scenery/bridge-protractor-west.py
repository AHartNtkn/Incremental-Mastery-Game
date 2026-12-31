"""The west half of a bridge's near side (bridges.py)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import bridges   # noqa: E402


def draw(k):
    bridges.draw_near(k, "protractor", -1)
