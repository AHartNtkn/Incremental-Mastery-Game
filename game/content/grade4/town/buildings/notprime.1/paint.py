"""Blue paint for the wall, fitted round whatever other steps put there, pixel by pixel."""
import runpy
from pathlib import Path

HERE = Path(__file__).parent
B = runpy.run_path(str(HERE / "building.py"))
ROW = 108          # the picture's row of the ground under the middle of the front wall
S = 5 * 2 ** .5    # rows to a unit of height
others = {}


def taken(name):
    """The pixels another step is seen in."""
    if name not in others:
        from draw import kit, layers
        k = kit("notprime.1")
        for tag, source in (("building", "building"), (name, name)):
            k.tag = tag
            k.at(0, 0)
            runpy.run_path(str(HERE / f"{source}.py"))["draw"](k)
        others[name] = layers(k.solids)[0].tag == name
    return others[name]


def paint(k, inside, round_these):
    masks = [taken(n) for n in round_these if (HERE / f"{n}.py").exists()]
    half = round(B["HALF"] * 10)
    for column in range(140 - half, 140 + half):
        x = (column - 140 + .5) / 10
        rows = [r for r in range(ROW - 58, ROW) if inside(x, (ROW - r - .5) / S) and not any(m[r, column] for m in masks)]
        while rows:
            end = 1
            while end < len(rows) and rows[end] == rows[0] + end:
                end += 1
            low, high = rows[end - 1], rows[0]
            k.box("blue", x, -.02, (ROW - low - 1) / S + .03, .09, .01, (low - high + 1) / S - .02, no_shadow=True)
            rows = rows[end:]
