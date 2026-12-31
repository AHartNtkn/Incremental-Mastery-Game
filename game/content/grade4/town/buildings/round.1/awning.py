"""A striped awning over the door."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    for i in range(4):
        x = -.6 + i * .4
        mat = "white" if i % 2 else "yellow"
        kw = {} if i % 2 else {"colour": B["YELLOW"]}
        k.box(mat, x, -.62, 2.0, .4, .4, .24, no_shadow=True, **kw)
        k.box(mat, x, -.3, 2.24, .4, .3, .45, no_shadow=True, **kw)
        k.disc(mat, x, -.66, 2.02, .2, .08, no_shadow=True, **kw)
