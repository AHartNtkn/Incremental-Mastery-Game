"""Keep growing the same number of times: a great carrot where rabbits live, one window, then two, then four, then eight,
twice as many each row up. On the first day the lower two rows are home and the upper windows wait in the dark."""
import runpy
from pathlib import Path

P = runpy.run_path(str(Path(__file__).with_name("parts.py")))


def carrot(k):
    dot, half, lean, TIP, TOP = P["dot"], P["half"], P["lean"], P["TIP"], P["TOP"]
    creases = {}
    for row, x0, x1 in ((64, -36, -26), (62, 23, 33), (47, -37, -29), (46, 28, 37), (33, -28, -19), (31, 17, 26),
                        (19, -20, -12), (17, 9, 17), (4, -10, -5), (2, 3, 10), (-5, -5, 0)):
        for px in range(x0, x1):
            creases[px, row + (px - x0 in (0, x1 - x0 - 1))] = "#c34a48"
    for row in range(TIP, TOP + 1):
        w = half(row)
        for px in range(-int(w + .5), int(w + .5)):
            a = (px + .5) / w
            edge = abs(px + .5) > w - 1 or abs(px + .5) > half(row + 1) or row == TOP
            check = (px + row) % 2
            if edge:
                colour = "#9e3443"
            elif a < -.72 or (a < -.62 and check):
                colour = "#f9cc69" if -.9 < a and row > 8 else "#f4964c"
            elif a < .28 or (a < .46 and check):
                colour = "#f4964c"
            elif a < .76 or (a < .86 and check):
                colour = "#d57c47"
            else:
                colour = "#c8683f"
            dot(k, px, row, creases.get((px, row), colour) if not edge else colour, lean(row))
        P["shadow"](k, row, -w, w, lean(row))


def draw(k):
    carrot(k)
    for n, row in enumerate(P["ROWS"]):
        for i, left in enumerate(P["places"](2 ** n)):
            if n < 2:
                P["rabbits"](k, row, [left])
            else:
                for di, j in P["window"]():
                    P["dot"](k, left + di, row + j, "#83364f" if j < 2 else "#5e3b32", P["lean"](row + j) - .08)
    # a young tuft of leaves
    P["sprite"](k, P["leaves"](((-10, 7), (0, 13), (10, 7)), 16, 67, .8), 3.6)
    # the point stands in its dug earth
    k.on_ground(lambda: k.cyl("soil", 0, -1.3, 0, .7, .12))
    # the burrow: a hill of bare earth with its front door
    hill = P["mound"](P["MOUND"])
    pic = {at: P["shade"](*v, P["EARTH"], sum(at) % 2 * 2 - 1) for at, v in hill.items()}
    pic.update(P["door"](P["MOUND"] - 2, -10, 10, 14, "#e9dabc", "#8b5846", "#5e3b32"))
    pic[P["MOUND"], -4] = "#f9cc69"
    P["sprite"](k, pic, P["MOUND_Y"])
    for row in range(-9, 17):
        xs = [px for px, r in hill if r == row]
        P["shadow"](k, row, min(xs), max(xs) + 1, P["MOUND_Y"])
