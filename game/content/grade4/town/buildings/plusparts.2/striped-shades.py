"""A candy-striped shade over each window."""
import runpy
from pathlib import Path

S = runpy.run_path(str(Path(__file__).with_name("shapes.py")))


def draw(k):
    for x in (-1.8, 1.8):
        k.awning(x, -.02, 2.22, 1.85, a="red", b="white", d=.36)
