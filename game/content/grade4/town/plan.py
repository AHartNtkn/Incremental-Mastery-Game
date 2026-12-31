"""The plan of the classroom city: where its neighborhoods, streets, bridges and squares are, and what stands along them.

    python3 game/content/grade4/town/plan.py

It writes everything in layout.json except which skill has which spot (game/tools/place_plots.py gives those out and never
moves one), and ground.py draws the ground from the same numbers. All in town units: one is a pixel of art, x runs right,
y down, and the hall stands at (0, 0).
"""
import json
import random
import sys
import zlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "tools"))
from place_plots import write   # noqa: E402

DX, DY = 104, 100       # from one building to the next, and from one row to the next
FRONT = 40              # a building's front stands this far below its plot's middle
LANE = 13               # and people walk this far below the front
RAISED = 17             # Blackboard Heights stands this much higher than the rest

# Each neighborhood: its name and instrument, the left, top, columns and rows of its spots, its ground, and which spot,
# counted from the top left, is its open square (kept for a monument).
QUARTERS = {
    "board": ("Blackboard Heights", "chalk-brushes", -776, -578, 5, 3, "slate", 7),
    "blocks": ("Blocktown", "wood-blocks", -776, -196, 5, 3, "felt", 7),
    "garden": ("The Window Garden", "reed-flute", -776, 160, 5, 3, "grass", 8),
    "science": ("The Science Table", "glass-jars", -208, -578, 4, 4, "graph", 9),
    "art": ("The Art Table", "melodica", -208, 160, 4, 3, "sheet", 6),
    "sharpen": ("Sharpener Yard", "music-box", -208, 516, 4, 3, "shavings", 6),
    "supplies": ("The Supply Shelves", "rubber-bands", 322, -578, 4, 3, "mat", 5),
    "measure": ("Measuring Corner", "twanged-rulers", 322, -196, 4, 3, "notepaper", 6),
    "lunch": ("Lunchbox Row", "blown-bottles", 322, 160, 4, 5, "gingham", 9),
}
COLOURS = {   # each neighborhood's own colour, from the palette
    "board": "#2d514a", "blocks": "#3d6db5", "garden": "#54924f", "science": "#368e90", "art": "#b47a8f", "sharpen": "#d57c47",
    "supplies": "#745f99", "measure": "#e3b347", "lunch": "#c34a48",
}
PAD = 10                # ground showing beyond the outermost spots

WEST, EAST, FAR = -232, 226, 298          # the streets that run up and down: the canal lies between the last two
CANAL = 262
HIGH, LOW, SOUTH = -224, 138, 494         # the streets that run across
NORTH_OF_HALL = -152                      # Science's south street, along the back of the plaza
BRIDGES = (HIGH, 62, LOW, SOUTH)
STAIRS = -466                             # up to Blackboard Heights


def bounds(q):
    """The ground of a neighborhood: left, top, right, bottom."""
    _, _, x, y, cols, rows, _, _ = QUARTERS[q]
    return x - PAD, y - PAD, x + cols * DX + PAD, y + rows * DY + PAD + 6


def spots(q):
    _, _, x, y, cols, rows, _, _ = QUARTERS[q]
    out = []
    for r in range(rows):
        for c in range(cols):
            # rows stand a little out of line, as real streets do
            out.append((round(x + (c + .5) * DX + (11 if r % 2 else -11)), y + r * DY + 58))
    return out


def network():
    """The streets as points and the pairs of points they join, and the point each spot's door opens onto."""
    last = lambda q: QUARTERS[q][3] + (QUARTERS[q][5] - 1) * DY + 58 + FRONT + LANE   # the lane of its last row
    lines = [((WEST, -578), (WEST, last("sharpen"))), ((EAST, -578), (EAST, last("sharpen"))), ((FAR, -578), (FAR, last("lunch")))]
    lines += [((-776, HIGH), (738, HIGH)), ((-776, LOW), (738, LOW)), ((WEST, SOUTH), (FAR, SOUTH)), ((WEST, NORTH_OF_HALL), (EAST, NORTH_OF_HALL)), ((WEST, 62), (FAR, 62))]
    doors = {}
    for q, (_, _, x, y, cols, rows, _, _) in QUARTERS.items():
        ends = bounds(q)
        left = {"board": ends[0] + 8, "blocks": ends[0] + 8, "garden": ends[0] + 8}.get(q, WEST if x < 0 else FAR)
        right = WEST if x < -300 else EAST if x < 0 else ends[2] - 8
        if q == "board":
            right = ends[2] - 8
        for r in range(rows):
            lane = y + r * DY + 58 + FRONT + LANE
            lines.append(((left, lane), (right, lane)))
            for s in spots(q)[r * cols:(r + 1) * cols]:
                doors[s] = (s[0], lane)
    lines += [((STAIRS, last("board") - 2 * DY), (STAIRS, HIGH))]
    points = {p for l in lines for p in l} | set(doors.values())
    for (ax, ay), (bx, by) in lines:
        for (cx, cy), (dx, dy) in lines:
            if ax == bx and cy == dy and cx <= ax <= dx and ay <= cy <= by:
                points.add((ax, cy))
    links = set()
    for a, b in lines:
        on = sorted(p for p in points if a[0] <= p[0] <= b[0] and a[1] <= p[1] <= b[1] and (p[0] == a[0] if a[0] == b[0] else p[1] == a[1]))
        links |= set(zip(on, on[1:]))
    order = sorted(points)
    at = {p: i for i, p in enumerate(order)}
    return order, sorted((at[a], at[b]) for a, b in links), {s: at[d] for s, d in doors.items()}


def props():
    """Everything along the streets: (sprite, x, y), y being where it meets the ground less FRONT, as for a plot."""
    pick, out = random.Random(4), []
    put = lambda name, x, y: out.append((name, round(x), round(y) - FRONT))
    trees = ("tree-round", "tree-tall", "tree-fir")
    # lamps at the corners, and along the long streets
    for y in (HIGH, LOW, SOUTH):
        for x in (WEST - 13, WEST + 13, EAST - 11, FAR + 13):
            put("lamp", x, y - 9)
    for x in (-700, -580, -360, 440, 560, 680):
        put("lamp", x, LOW + 9 if x < 0 else HIGH - 9)
    # trees where the city meets the desk, and between neighborhoods
    for x, y0, y1 in ((-800, -540, 470), (756, -540, 640)):
        for y in range(y0, y1, 58):
            put(pick.choice(trees), x + pick.uniform(-6, 6), y + pick.uniform(-9, 9))
    for x in (-233, 212):
        for y in range(560, 800, 62):
            put(pick.choice(trees), x + pick.uniform(-3, 3), y)
    for y in range(-520, -260, 66):
        put(pick.choice(trees[:2]), WEST + pick.uniform(-2, 2), y)
    # the plaza
    put("lot-fountain", 0, -72)
    for side in (-1, 1):
        put("bench", side * 104, 104)
        put("bush", side * 128, 104)
        put("bush", side * 78, 104)
        put("lamp", side * 150, 100)
        put("tree-round", side * 176, 26)
        put("tree-tall", side * 188, -28)
        # the green behind the hall
        put("tree-round", side * 134, -104)
        put("tree-tall", side * 104, -84)
        put("tree-fir", side * 146, -70)
        put("bush", side * 78, -112)
        put("bush", side * 66, -66)
        put("bench", side * 58, -88)
    # along the lanes, in the gaps between spots: small things in front, trees behind
    for q, (_, _, x, y, cols, rows, _, _) in QUARTERS.items():
        firs = trees if q in ("board", "sharpen", "garden") else trees[:2]
        for r in range(rows):
            row = spots(q)[r * cols:(r + 1) * cols]
            for (a, front), (b, _) in zip(row, row[1:]):
                what = pick.random()
                if what < .3:
                    put("lamp", (a + b) / 2, front + 40)
                elif what < .75:
                    put("bush", (a + b) / 2 + pick.uniform(-3, 3), front + 38)
                if pick.random() < .45 and r:
                    put(pick.choice(firs), (a + b) / 2 + pick.uniform(-6, 6), front - 14)
    # planting round each square
    for q, spec in QUARTERS.items():
        x, y = spots(q)[spec[7]]
        for side in (-1, 1):
            put("bush", x + side * 40, y + 2)
            put("bush", x + side * 40, y + 38)
    return out


def main():
    path = HERE / "layout.json"
    old = json.loads(path.read_text()) if path.exists() else {}
    points, links, doors = network()
    hoods = {}
    for q, (name, instrument, *_, square) in QUARTERS.items():
        theirs = spots(q)
        lots = sorted(p.stem for p in (HERE / "scenery").glob(f"lot-{q}-*.py")) * 2 + ["lot-grove", "lot-bench", "lot-hedge", "lot-fountain"]
        # Each spot is scenery until its building comes: neighbors never have the same.
        chosen = []
        for i, s in enumerate(theirs):
            pick = random.Random(zlib.crc32(f"{q}{i}".encode()))
            near = [chosen[j] for j in (i - 1, i - QUARTERS[q][4], i - QUARTERS[q][4] - 1, i - QUARTERS[q][4] + 1) if 0 <= j < i]
            chosen.append(pick.choice([l for l in lots if l not in near]))
        hoods[q] = {
            "name": name, "instrument": instrument, "colour": COLOURS[q],
            "square": {"x": theirs[square][0], "y": theirs[square][1], "door": doors[theirs[square]]},
            "spots": [{"x": x, "y": y, "door": doors[x, y], "until": chosen[i]} for i, (x, y) in enumerate(theirs) if i != square],
        }
    x0, y0, x1, y1 = EDGE
    layout = {
        "hall": {"x": 0, "y": 0},
        "ground": {"x": x0, "y": y0},
        "city": {"x": -830, "y": -640, "w": 1620, "h": 1490},
        "neighborhoods": hoods,
        "streets": {"points": points, "links": links},
        "props": [{"art": a, "x": x, "y": y} for a, x, y in props()],
        "plots": old.get("plots", {}),
    }
    write(path, layout)


# The ground's picture, desk and all: left, top, right, bottom.
EDGE = (-1100, -860, 1060, 1080)


if __name__ == "__main__":
    main()
