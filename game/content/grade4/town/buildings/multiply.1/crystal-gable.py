"""The porch house grown tall, under a high glass gable."""

from pathlib import Path
from runpy import run_path

P = run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    x, before = P["HOUSE"], len(k.solids)
    k.box("greenhouse", x, -.45, 2.4, 2.6, 3.0, .5)
    k.gable("greenhouse", x, -.45, 2.9, 2.6, 3.0, 2.6)
    for dx in (-1.26, -.82, .82, 1.26):
        k.box("white", x + dx, -.55, 2.4, .16, .12, .5 + (.8 if abs(dx) < 1 else 0))
    k.box("white", x, -.55, 2.85, 2.8, .14, .18)
    k.gable("white", x, -.6, 2.9, 2.8, .18, 2.85)
    k.gable("greenhouse", x, -.65, 3.0, 2.3, .1, 2.4)
    k.box("white", x, -.7, 2.95, .14, .1, 2.3)
    k.ball("green", x, -.5, 5.85, .25)
    for solid in k.solids[before:]:
        solid["no_shadow"] = True
