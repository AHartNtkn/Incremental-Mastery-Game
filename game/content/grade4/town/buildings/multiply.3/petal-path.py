"""A pink and cream tiled path up to the door."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))


def draw(k):
    def tiles():
        for i in range(8):
            for j in range(3):
                k.box(("pink", "cream")[(i + j) % 2], -2.7 + .32 + .64 * i, -2.0 + .58 * j, 0, .64, .58, .06)
    k.on_ground(tiles)
