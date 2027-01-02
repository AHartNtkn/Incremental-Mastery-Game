"""A golden crown with a ruby, on top of the looking-glass."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    z = S["HIGH"] + S["R"]
    gold = {"colour": "#ffe000"}
    k.box("yellow", 0, .0, z - .05, 1.3, .3, .35, **gold)
    for x, h in ((-.5, .65), (0, .95), (.5, .65)):
        k.gable("yellow", x, .0, z + .3, .45, .3, h, **gold)
    k.ball("red", 0, -.1, z + .15, .22)
