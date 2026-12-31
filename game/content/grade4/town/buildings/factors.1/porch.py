"""A grand front: two white columns, a pointed porch and golden handles."""
import runpy
from pathlib import Path

m = runpy.run_path(str(Path(__file__).with_name("parts.py")))
P = m["P"]


def draw(k):
    for s in (-1, 1):
        k.cyl("cream", s * .88, -.3, 0, .18, 1.9, no_shadow=True)
        k.ball("brass", s * .2, -.3, .95, .13, no_shadow=True)
    k.box("cream", 0, -.4, 1.78, 2.3, .35, .18, no_shadow=True)
    k.gable("red", 0, -.4, 1.9, 2.3, .35, .34, no_shadow=True)
    k.ball("brass", 0, -.48, 2.0, .12, no_shadow=True)
