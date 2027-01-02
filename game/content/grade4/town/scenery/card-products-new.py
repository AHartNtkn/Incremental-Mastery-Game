"""A tree of the products orchard, its fact bought and not yet recalled (cards.py)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import cards   # noqa: E402


def draw(k):
    cards.draw(k, "products", "new")
