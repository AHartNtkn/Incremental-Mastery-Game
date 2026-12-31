"""Long multiplication: a little glass porch house between two cold frames of bare earth, marked out ten rows and two,
ten columns beside three."""

from pathlib import Path
from runpy import run_path

P = run_path(str(Path(__file__).with_name("parts.py")))


def draw(k):
    # two frames of dug earth inside a low board edge, a furrow for every row and the first few seedlings up
    for x0, x1 in ((-4.4, .15), (3.15, 4.65)):
        mid, w = (x0 + x1) / 2, x1 - x0
        back = P["Z0"] - .3 + 44 / P["PER"]
        k.box("lightwood", mid, -.5, 0, w, back + .5, .28, no_shadow=True)
        k.box("soil", mid, -.3, 0, w - .4, back + .1, .3, no_shadow=True)
    for x0, x1 in (P["TEN"], P["ONE"]):
        for p0, lines in ((P["LOW_ROWS"][0], 10), (P["HIGH_ROWS"][0], 2)):
            for r in range(lines):
                P["flat"](k, "wood", x0, x1, p0 + r * P["PITCH"], p0 + r * P["PITCH"] + 1, .31)
        P["flat"](k, "white", x0 - .1, x1 + .1, P["LOW_ROWS"][1], P["HIGH_ROWS"][0], .33)
        for n, (column, row) in enumerate(((1, 1), (6, 1), (3, 3), (8, 4), (0, 6), (5, 6), (2, 8), (7, 9), (4, 11), (9, 11))):
            x, p = x0 + .4 * (column % round((x1 - x0) / .4)) + .1, P["LOW_ROWS"][0] + row * P["PITCH"] - (row > 9) * 2
            P["flat"](k, "lightleaf", x, x + .2, p, p + 2, .34)

    x = P["HOUSE"]
    k.box("terracotta", x, -.6, 0, 2.7, 2.1, .45)
    before = len(k.solids)
    k.box("greenhouse", x, -.45, .45, 2.6, 1.9, 1.95)
    k.gable("greenhouse", x, -.45, 2.4, 2.6, 1.9, 1.6)
    k.gable("white", x, -.55, 2.4, 2.8, .16, 1.8)
    k.gable("greenhouse", x, -.6, 2.5, 2.3, .1, 1.35)
    k.box("white", x, -.65, 2.45, .14, .1, 1.3)
    k.box("white", x, -.55, 2.35, 2.7, .14, .18)
    for dx in (-1.26, -.82, .82, 1.26):
        k.box("white", x + dx, -.55, .45, .16, .12, 1.95)
    k.box("white", x, -.6, .45, 1.6, .12, 1.95)
    k.door(x, -.65, w=1.3, h=1.9, mat="green")
    for solid in k.solids[before:]:
        solid["no_shadow"] = True
