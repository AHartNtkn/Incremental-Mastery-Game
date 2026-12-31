"""The porch house grown tall, under a high glass gable."""

from pathlib import Path
from runpy import run_path

P = run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    x, before = P["HOUSE"], len(k.solids)
    k.box("greenhouse", x, -.45, 2.4, 2.6, 3.9, .9)
    k.gable("greenhouse", x, -.45, 3.3, 2.6, 3.9, 3.0)
    for dx in (-1.26, -.82, .82, 1.26):
        k.box("white", x + dx, -.55, 2.4, .16, .12, .9 + (.95 if abs(dx) < 1 else 0))
    k.box("white", x, -.55, 3.25, 2.8, .14, .18)
    k.gable("white", x, -.6, 3.3, 2.8, .18, 3.3)
    k.gable("greenhouse", x, -.65, 3.4, 2.3, .1, 2.8)
    k.box("white", x, -.7, 3.35, .14, .1, 2.7)
    k.ball("green", x, -.5, 6.75, .25)
    for solid in k.solids[before:]:
        solid["no_shadow"] = True
