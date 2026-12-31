"""Roses climbing both sides of the door."""

from pathlib import Path
from runpy import run_path

P = run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    for side in (-1, 1):
        x = P["HOUSE"] + side * 1.05
        for i in range(6):
            z = .45 + i * .34
            k.ball("leaf", x - side * .14, -.68, z + .1, .22, no_shadow=True)
            k.ball("red" if i % 2 else "pink", x + side * (.12 if i % 2 else -.04), -.76, z, .23, no_shadow=True)
