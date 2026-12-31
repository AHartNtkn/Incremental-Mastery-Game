"""The roof becomes a plum terrace with a tall gold star at each corner."""
import runpy
from pathlib import Path

B = runpy.run_path(str(Path(__file__).with_name("building.py")))

def draw(k):
    Z = B["Z"]
    k.box("purple", 0, .57, Z, 7.6, .13, .03, no_shadow=True)
    for s in (-1, 1):
        k.box("purple", s * 3.43, .7, Z, .74, 2.5, .03, no_shadow=True)
    for s in (-1, 1):
        x = s * 3.5
        k.box("black", x, .9, Z, .2, .2, 1.0)
        rows = ((1,), (1,), (3,), (9,), (9,), (7,), (5,), (7,), (3, 3), (2, 5, 2))   # from the top; an odd entry is gold, an even one a gap
        for j, row in enumerate(rows):
            z, parts = Z + 2.3 - j * .1414, row if len(row) == 1 else (row[0], 1 if len(row) == 2 else row[1], row[-1])
            left = x - sum(parts) / 20
            for i, n in enumerate(parts):
                if i != 1:
                    k.box("yellow", left + n / 20, .8, z, n / 10, .08, .1414, colour="#ffeea2", no_shadow=True)
                left += n / 10
