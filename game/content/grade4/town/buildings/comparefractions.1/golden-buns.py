"""The buns toasted golden as far as each dog has got, and left as white dough beyond."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    for y, z, parts, n in B["LANES"]:
        for x, w, passed in B["bun_pieces"](parts, n):
            B["piece"](k, x, y - .012, z, w, "#ffaa1c" if passed else "#f6f3ea", "#ffe28a" if passed else "#ffffff")
