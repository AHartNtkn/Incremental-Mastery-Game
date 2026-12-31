"""The plan of the classroom city: where its river, neighborhoods, streets, bridges and squares are, and what stands along them.

    python3 game/content/grade4/town/plan.py

It writes everything in layout.json except which skill has which spot (game/tools/place_plots.py gives those out and never
moves one), and ground.py draws the ground from the same curves. All in town units: one is a pixel of art, x runs right,
y down, and the hall stands at (0, 0).

The city is a net of curving avenues. Each neighborhood fills one gap of the net: its lanes run from side to side, bending
from the shape of the street above it toward the shape of the one below, and buildings stand along the upper side of each lane.
"""
import json
import math
import random
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "tools"))
from place_plots import write   # noqa: E402

FRONT = 40              # a building's front stands this far below its plot's middle
YARD = 14               # and its front yard reaches this much further, to the edge of the street
LANE, AVENUE, PATH = 9, 11, 5      # half as wide as each kind of street
RAISED = 17             # Blackboard Heights stands this much higher than the rest
WALL = 44               # from its last lane down to the avenue: its edge, its wall of books and some room
RIVER = 21              # half the river's width in the city


def curve(*points, step=5):
    """A smooth line through the points."""
    p = np.array([points[0], *points, points[-1]], float)
    p[0], p[-1] = 2 * p[1] - p[2], 2 * p[-2] - p[-3]
    out = []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):
        n = max(2, int(np.hypot(*(c - b)) / step))
        t = np.arange(n)[:, None] / n
        out.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return np.vstack([*out, p[-2][None]])


def beside(line, away):
    """The line moved `away` to its left as it runs down the picture (so to our right)."""
    d = np.gradient(line, axis=0)
    n = np.stack([d[:, 1], -d[:, 0]], 1) / np.hypot(d[:, 0], d[:, 1])[:, None]
    return line + n * away


y_at = lambda line, x: float(np.interp(x, line[:, 0], line[:, 1]))     # of a line that runs left to right
x_at = lambda line, y: float(np.interp(y, line[:, 1], line[:, 0]))     # of one that runs down

# The river comes out of the hills, bends round the hall and leaves for the bay.
WATER = curve((455, -1100), (330, -900), (345, -760), (285, -620), (262, -500), (296, -380), (258, -220), (226, -60), (236, 90), (276, 230), (246, 360), (170, 480), (96, 590), (58, 720), (70, 860), (40, 1000))
WEST_BANK, EAST_BANK = beside(WATER, -RIVER - AVENUE - 4), beside(WATER, RIVER + AVENUE + 4)

# The avenues, and the edges of the city where there is none.
DOWN = {
    "west edge": curve((-560, -600), (-672, -470), (-690, -330), (-700, -205), (-752, -60), (-738, 110), (-690, 290), (-640, 420), (-520, 540)),
    "west avenue": curve((-196, -640), (-190, -540), (-222, -370), (-186, -205), (-184, 0), (-206, 140), (-226, 320), (-180, 500), (-150, 600)),
    "west bank": WEST_BANK, "east bank": EAST_BANK,
    "east edge": curve((600, -700), (680, -540), (704, -380), (700, -260), (776, -110), (752, 40), (742, 210), (712, 400), (734, 520), (690, 700), (640, 780)),
}
ACROSS = {
    "board top": curve((-760, -410), (-600, -545), (-400, -580), (-190, -540)),
    "board foot": curve((-780, -250), (-520, -196), (-350, -178), (-186, -205)),
    "blocks foot": curve((-800, 95), (-560, 128), (-400, 168), (-206, 140)),
    "garden foot": curve((-700, 430), (-560, 498), (-380, 528), (-180, 500)),
    "science top": curve((-196, -566), (-60, -628), (100, -640), (300, -590)),
    "science foot": curve((-186, -205), (0, -226), (225, -204)),
    "art top": curve((-206, 140), (0, 172), (230, 152)),
    "art foot": curve((-180, 500), (-40, 566), (120, 560)),
    "supplies top": curve((270, -585), (460, -652), (600, -630), (760, -530)),
    "supplies foot": curve((280, -204), (470, -236), (720, -262)),
    "measure foot": curve((255, 52), (480, 28), (780, 44)),
    "lunch foot": curve((200, 414), (300, 420), (480, 436), (760, 396)),
    "sharpen foot": curve((60, 650), (300, 712), (500, 704), (760, 590)),
}
AVENUES = ("west avenue", "west bank", "east bank", "board foot", "blocks foot", "science foot", "art top", "supplies foot", "measure foot", "lunch foot")

# Each neighborhood: its name and instrument, the lines above, below, left and right of it, its rows, and its ground.
QUARTERS = {
    "board": ("Blackboard Heights", "chalk-brushes", "board top", "board foot", "west edge", "west avenue", 4, "slate"),
    "blocks": ("Blocktown", "wood-blocks", "board foot", "blocks foot", "west edge", "west avenue", 4, "felt"),
    "garden": ("The Window Garden", "reed-flute", "blocks foot", "garden foot", "west edge", "west avenue", 5, "grass"),
    "science": ("The Science Table", "glass-jars", "science top", "science foot", "west avenue", "west bank", 5, "graph"),
    "art": ("The Art Table", "melodica", "art top", "art foot", "west avenue", "west bank", 5, "sheet"),
    "sharpen": ("Sharpener Yard", "music-box", "lunch foot", "sharpen foot", "east bank", "east edge", 3, "shavings"),
    "supplies": ("The Supply Shelves", "rubber-bands", "supplies top", "supplies foot", "east bank", "east edge", 5, "mat"),
    "measure": ("Measuring Corner", "twanged-rulers", "supplies foot", "measure foot", "east bank", "east edge", 3, "notepaper"),
    "lunch": ("Lunchbox Row", "blown-bottles", "measure foot", "lunch foot", "east bank", "east edge", 5, "gingham"),
}
COLOURS = {   # each neighborhood's own colour, from the palette
    "board": "#2d514a", "blocks": "#3d6db5", "garden": "#54924f", "science": "#368e90", "art": "#b47a8f", "sharpen": "#d57c47",
    "supplies": "#745f99", "measure": "#e3b347", "lunch": "#c34a48",
}
STAIRS = (-560, -330)                     # up to Blackboard Heights
WIDEST, MARK = 120, 34            # the widest building, and a neighborhood's landmark
SQUARE, GREEN = (104, 58), (80, 50)       # room for a monument, and for people to play in


class Bridge:
    """A crossing: the point of the river it is over, how it is turned (radians, as seen from above), half its width, half its
    length from end to end and how high it climbs, in units."""

    def __init__(self, y, turn, half, long, rise):
        self.x, self.y, self.turn, self.half, self.long, self.rise = x_at(WATER, y), y, turn, half, long, rise

    def top(self, a):
        """How high its boards are, `a` from its middle."""
        return self.rise * max(0, 1 - (a / self.long) ** 2)

    def place(self, a, b=0.0, z=0.0):
        """Where in the picture a point of it is: `a` along it, `b` across it, z up."""
        c, s = math.cos(self.turn), math.sin(self.turn)
        flat, tall = 10 * math.sqrt(.5), 10 * math.sqrt(.5)
        return self.x + 10 * (a * c - b * s), self.y - flat * (a * s + b * c) - tall * z

    def path(self):
        """The way over it, from the street on one bank to the street on the other, up and down with its boards."""
        def out(side, bank):
            a = side * self.long
            while side * (self.place(a)[0] - x_at(bank, self.place(a)[1])) < 0:
                a += side * .05
            return self.place(a)
        over = [self.place(self.long * i / 4, 0, self.top(self.long * i / 4)) for i in range(-4, 5)]
        return [out(-1, WEST_BANK), *over, out(1, EAST_BANK)]


# Room to do things together before the hall, one green of the two each neighborhood has, for those who live nearest on either side: over a bridge, from the east.
PLAZA = [{"x": x, "y": 88, "w": 80, "h": 50, "neighborhood": q} for x, q in ((-62, "blocks"), (62, "lunch"))]

# Each bridge (bridges.py draws them) crosses straight over the river, where a street comes down to it on either side.
BRIDGES = {
    "bands": Bridge(-206, 0, 1.35, 3.3, .75),
    "protractor": Bridge(56, 0, 1.9, 3.3, 1.55),
    "brushes": Bridge(150, .2, 1.4, 3.4, 1.35),
    "pencils": Bridge(382, -.44, 1.5, 3.9, 1.2),
    "squares": Bridge(570, -.44, 1.4, 3.9, .9),
}


def line(name):
    return DOWN[name] if name in DOWN else ACROSS[name]


def lanes(q):
    """A neighborhood's lanes from the top down, each from its left street to its right one. The last is the street below it, except on the Heights."""
    _, _, top, foot, left, right, rows, _ = QUARTERS[q]
    x0, x1 = line(left)[:, 0].min() - 50, line(right)[:, 0].max() + 50
    xs = np.arange(x0, x1, 5.)
    up, down = (np.interp(xs, line(n)[:, 0], line(n)[:, 1]) for n in (top, foot))
    down = down - (WALL if q == "board" else 0)
    up = up - (0 if top in AVENUES else 12)
    pick, out = random.Random(f"lanes {q}"), []
    lean, swell = pick.uniform(-7, 7), pick.uniform(3, 7)
    for r in range(1, rows + 1):
        part = r / rows
        bend = 0 if r == rows else lean * np.linspace(-1, 1, len(xs)) + swell * np.sin(np.linspace(0, 2 * math.pi, len(xs)) + r * 1.9)
        y = up + (down - up) * part + bend
        a, b = line(left), line(right)
        on = (xs > np.interp(y, a[:, 1], a[:, 0])) & (xs < np.interp(y, b[:, 1], b[:, 0]))
        lane = np.stack([xs[on], y[on]], 1)
        ends = [(np.interp(lane[i, 1], s[:, 1], s[:, 0]), lane[i, 1]) for i, s in ((0, a), (-1, b))]
        out.append(np.vstack([ends[0], lane, ends[1]]))
    return out


def widths():
    """How wide each neighborhood's spots are: one for each skill's plot, and one more for a skill to come."""
    plots = json.loads((HERE / "layout.json").read_text())["plots"]
    return {q: sorted((p["width"] for p in plots.values() if p["neighborhood"] == q), reverse=True) + [10] for q in QUARTERS}


def arrange(q, room, need, over, tries=20000, most=80000):
    """What stands along each lane of a neighborhood, left to right: [(kind, middle, width in pixels)]. Kinds are spot, square,
    green, mark (the landmark), path (up to the next lane) and gap. Of many tries it keeps the one whose doors are hidden least by the buildings
    before them, whose widest buildings have the most open ground before them, and whose rows are least alike. `over` is what stands along the street above it, on the far side."""
    pick, best = random.Random(f"spots {q}"), None
    ends = [(l[0, 0] + 15, l[-1, 0] - 15) for l in room]
    first = QUARTERS[q][2] not in AVENUES
    for n in range(most):
        if n >= tries and best:
            break
        rows = [[] for _ in room]
        left = [b - a for a, b in ends]
        things = [("spot", w * 10) for w in need] + [("square", SQUARE[0]), *[("green", GREEN[0])] * (2 - sum(g["neighborhood"] == q for g in PLAZA)), ("mark", MARK)]
        big = [t for t in things if t[0] in ("square", "green")]
        rest = [t for t in things if t[0] in ("spot", "mark")]
        pick.shuffle(rest)
        for i in range(len(rows)):
            if i or not first:
                rows[i].append(("path", 14))
                left[i] -= 18
        ok = True
        for kind, w in big + sorted(rest, key=lambda t: -t[1] + pick.uniform(-30, 30)):
            fits = [i for i in range(len(rows)) if left[i] >= w + 5 and not (kind in ("square", "green") and any(k in ("green", "square") for k, _ in rows[i]) and len(rows) > 3)]
            if not fits:
                ok = False
                break
            i = pick.choice(fits)
            rows[i].append((kind, w))
            left[i] -= w + 5
        if not ok:
            continue
        placed, score = [], 0
        for i, row in enumerate(rows):
            path = [t for t in row if t[0] == "path"]
            row = [t for t in row if t[0] != "path"]
            pick.shuffle(row)
            if path:
                row.insert(max(1, len(row) // 2 + pick.choice((0, 0, 1))), path[0])
            cuts = [pick.random() ** 2.2 + .04 for _ in range(len(row) + 1)]
            spare, x, out = max(0, left[i]), ends[i][0], []
            for (kind, w), cut in zip(row, cuts):
                x += spare * cut / sum(cuts) + 2.5
                out.append((kind, round(x + w / 2), w))
                x += w + 2.5
            placed.append(out)
            score += sum((a[0] == b[0] == "spot" and a[2] == b[2]) * 6 for a, b in zip(out, out[1:]))
        for row, (lo, hi) in zip(placed, ends):      # nobody lives far from a way to the next street
            ways = [lo, hi, *(x for kind, x, _ in row if kind == "path")]
            score += sum(max(0, min(abs(x - o) for o in ways) - 130) * 3 for kind, x, _ in row if kind == "spot")
        for behind, before in zip([over, *placed], placed):
            for ka, a, wa in behind:
                for kb, b, w in before:
                    if ka == "mark" and kb == "spot":      # a landmark is to be seen, and what hides in it found
                        score += max(0, (wa + w) / 2 - abs(a - b)) * 8
                    if ka == kb == "spot":
                        score += max(0, w / 6 + 9 - abs(a - b)) * 2
                        if wa == WIDEST:
                            score += max(0, (wa + w) / 2 - abs(a - b)) * 1.5
        if best is None or score < best[0]:
            best = score, placed, [round(l) for l in left]
    if best is None:
        raise SystemExit(f"{q}: {round(sum(b - a for a, b in ends))} of lane is too little for {sum(need) * 10 + 264} of buildings and open ground")
    return best


def clear(lane, x, half):
    """The highest the lane's middle comes between x - half and x + half."""
    return min(y_at(lane, a) for a in np.linspace(x - half, x + half, 9))


class Streets:
    """Streets as points and the pairs of points they join."""

    def __init__(self):
        self.lines, self.points, self.links = [], [], set()

    def add(self, path):
        self.lines.append([tuple(map(float, p)) for p in path])

    def on(self, spot):
        """Joins the point nearest `spot` on any street into it, and gives its place there."""
        x, y = spot
        best = None
        for n, l in enumerate(self.lines):
            for i, ((ax, ay), (bx, by)) in enumerate(zip(l, l[1:])):
                t = max(0, min(1, ((x - ax) * (bx - ax) + (y - ay) * (by - ay)) / ((bx - ax) ** 2 + (by - ay) ** 2 + 1e-9)))
                p = (ax + t * (bx - ax), ay + t * (by - ay))
                d = math.hypot(p[0] - x, p[1] - y)
                if best is None or d < best[0]:
                    best = d, n, i, p
        _, n, i, p = best
        if p not in self.lines[n]:
            self.lines[n].insert(i + 1, p)
        return p

    def finish(self, keep):
        """Rounds them, and leaves out points that neither turn, join nor are in `keep`."""
        whole = lambda p: (round(p[0]), round(p[1]))
        lines = [[whole(p) for p in l] for l in self.lines]
        uses = {}
        for l in lines:
            for p in set(l):
                uses[p] = uses.get(p, 0) + 1
        keep, links = {whole(p) for p in keep}, set()
        for l in lines:
            thin, last = [l[0]], l[0]
            for p in l[1:-1]:
                if p != thin[-1] and (uses[p] > 1 or p in keep or math.hypot(p[0] - last[0], p[1] - last[1]) > 38):
                    thin.append(p)
                    last = p
            if l[-1] != thin[-1]:
                thin.append(l[-1])
            links |= {tuple(sorted(e)) for e in zip(thin, thin[1:])}
        self.points = sorted({p for e in links for p in e})
        at = {p: i for i, p in enumerate(self.points)}
        self.links = sorted((at[a], at[b]) for a, b in links)
        return lambda p: at[whole(p)]


def city():
    """Everything that is planned: each neighborhood's lanes and what stands on them, the footpaths, and the streets."""
    need, hoods, paths = widths(), {}, []
    last = {}       # what stands along the street below each neighborhood
    for q, spec in sorted(QUARTERS.items(), key=lambda t: line(t[1][2])[:, 1].mean()):
        rows = lanes(q)
        over = [t for a, row in last.items() if QUARTERS[a][3] == spec[2] and a != "board" for t in row]
        score, placed, left = arrange(q, rows, need[q], over)
        last[q] = placed[-1]
        hoods[q] = {"lanes": rows, "spots": [], "greens": [], "square": None, "slack": left, "score": round(score)}
        for r, row in enumerate(placed):
            if not r and spec[2] not in AVENUES:
                continue
            # more ways through, wherever a gap has room for one and the next way is far
            ends = rows[r][0][0], rows[r][-1][0]
            for a, b in zip(list(row), row[1:]):
                x = round((a[1] + a[2] / 2 + b[1] - b[2] / 2) / 2)
                if "path" not in (a[0], b[0]) and b[1] - b[2] / 2 - a[1] - a[2] / 2 >= 9 and all(abs(x - o) > 70 for o in (*ends, *(t[1] for t in row if t[0] == "path"))):
                    row.append(("path", x, 10))
        for r, row in enumerate(placed):
            half = AVENUE if r == len(rows) - 1 and q != "board" and spec[3] in AVENUES else LANE
            for kind, x, w in row:
                if kind == "path":
                    above = rows[r - 1] if r else line(spec[2])
                    paths.append((q, [(x + 3 * math.sin(i * 1.3 + x), y) for i, y in enumerate(np.linspace(y_at(rows[r], x), y_at(above, x), 7))]))
                    paths[-1][1][0], paths[-1][1][-1] = (x, y_at(rows[r], x)), (x, y_at(above, x))
                    continue
                edge = clear(rows[r], x, w / 2) - half
                at = {"x": x, "lane": r, "width": w // 10}
                if kind == "spot":
                    hoods[q]["spots"].append({**at, "y": round(edge - YARD - FRONT)})
                elif kind == "mark":
                    hoods[q]["mark"] = {**at, "y": round(edge - YARD - FRONT)}
                elif kind == "square":
                    hoods[q]["square"] = {**at, "y": round(edge - 12 - FRONT)}
                else:
                    hoods[q]["greens"].append({"x": x, "y": round(edge - 3 - GREEN[1] / 2), "w": GREEN[0], "h": GREEN[1], "neighborhood": q})
    return {q: hoods[q] for q in QUARTERS}, paths


def part(path, a, b):
    """The stretch of a line that runs down, between two heights."""
    return [(x_at(path, a), a), *[tuple(p) for p in path if a < p[1] < b], (x_at(path, b), b)]


def network(hoods, paths):
    s = Streets()
    s.add(part(DOWN["west avenue"], hoods["science"]["lanes"][0][0][1], hoods["art"]["lanes"][-1][0][1]))
    s.add(part(WEST_BANK, hoods["science"]["lanes"][0][-1][1], hoods["art"]["lanes"][-1][-1][1]))
    s.add(part(EAST_BANK, hoods["supplies"]["lanes"][0][0][1], hoods["sharpen"]["lanes"][-1][0][1]))
    for q in QUARTERS:
        for lane in hoods[q]["lanes"]:
            s.add(lane)
    s.add(clip("board foot", "west edge", "west avenue"))
    for name in ("science foot", "art top"):
        s.add(clip(name, "west avenue", "west bank"))
    s.add(part(DOWN["west edge"], hoods["board"]["lanes"][0][0][1], hoods["garden"]["lanes"][-1][0][1]))
    s.add(part(DOWN["east edge"], hoods["supplies"]["lanes"][0][-1][1], hoods["sharpen"]["lanes"][-1][-1][1]))
    for b in BRIDGES.values():
        s.add(b.path())
    foot = ACROSS["board foot"]
    for x in STAIRS:
        s.add([(x, y_at(hoods["board"]["lanes"][-1], x)), (x, y_at(foot, x))])
    s.add([(0, y_at(ACROSS["art top"], 0)), (0, 63)])
    s.add([(x_at(DOWN["west avenue"], 63), 63), (0, 63), (x_at(WEST_BANK, 63), 63)])
    for _, p in paths:
        s.add(p)
    joins = []
    for l in list(s.lines):        # every line's ends lie on the lines they meet
        for end in (0, -1):
            p = l[end]
            for other in s.lines:
                if other is l:
                    continue
                for i, (a, b) in enumerate(zip(other, other[1:])):
                    dx, dy = b[0] - a[0], b[1] - a[1]
                    t = ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / (dx * dx + dy * dy + 1e-9)
                    if -.01 <= t <= 1.01 and math.hypot(a[0] + t * dx - p[0], a[1] + t * dy - p[1]) < 2.5:
                        if p not in other:
                            other.insert(i + 1, p)
                        joins.append(p)
                        break
    doors = {}
    for q, h in hoods.items():
        for spot in [*h["spots"], h["square"]]:
            doors[spot["x"], spot["y"]] = s.on((spot["x"], y_at(h["lanes"][spot["lane"]], spot["x"])))
    at = s.finish(set(doors.values()) | set(joins) | {p for b in BRIDGES.values() for p in b.path()})
    return s, {k: at(p) for k, p in doors.items()}


def clip(name, left, right):
    """The stretch of a line running across, between two that run down."""
    l, a, b = line(name), line(left), line(right)
    on = [tuple(p) for p in l if x_at(a, p[1]) < p[0] < x_at(b, p[1])]
    return [(x_at(a, on[0][1]), on[0][1]), *on, (x_at(b, on[-1][1]), on[-1][1])]


# The ground's picture, countryside and all: left, top, right, bottom.
EDGE = (-1080, -1000, 1120, 1100)
CITY = (-900, -840, 1840, 1760)     # the part the view keeps to: left, top, width, height

def taken(hoods, s):
    """Where nothing more may stand, by pixel of the ground's picture: streets, plots, open ground, the river and the plaza."""
    from PIL import Image, ImageDraw
    x0, y0, x1, y1 = EDGE
    im = Image.new("1", (x1 - x0, y1 - y0))
    d = ImageDraw.Draw(im)
    o = lambda x, y: (x - x0, y - y0)
    for a, b in s.links:
        d.line([o(*s.points[a]), o(*s.points[b])], 1, 2 * LANE + 2)
    for b in BRIDGES.values():      # and nothing before its near side
        ends = [b.place(a) for a in (-b.long - .6, b.long + .6)]
        d.polygon([o(*ends[0]), o(*ends[1]), o(ends[1][0], ends[1][1] + 34), o(ends[0][0], ends[0][1] + 34)], 1)
    d.line([o(*p) for p in WATER], 1, 2 * RIVER + 12, joint="curve")
    for h in hoods.values():
        for p in [*h["spots"], {**h["mark"], "width": MARK / 10}]:
            d.rectangle([*o(p["x"] - p["width"] * 5, p["y"] + FRONT - 32), *o(p["x"] + p["width"] * 5, p["y"] + FRONT + YARD + 8)], 1)
        for p in h["greens"]:
            d.rectangle([*o(p["x"] - 47, p["y"] - 30), *o(p["x"] + 47, p["y"] + 30)], 1)
        p = h["square"]
        d.rectangle([*o(p["x"] - 52, p["y"] + FRONT - 52), *o(p["x"] + 52, p["y"] + FRONT + 12)], 1)
    d.ellipse([*o(-132, -50), *o(132, 138)], 1)
    d.rectangle([*o(-108, -70), *o(108, 60)], 1)
    return np.array(im).astype(int)


# What stands about in each neighborhood besides trees: small things for the gaps between buildings, each with the room it needs.
TREES = {"board": ("fir", "fir", "round"), "blocks": ("round", "tall"), "garden": ("round", "tall", "round"), "science": ("tall", "round"), "art": ("round", "tall"),
         "sharpen": ("fir", "round"), "supplies": ("tall", "fir"), "measure": ("round", "tall"), "lunch": ("round", "round", "tall")}


ANYWHERE = ("lot-pines", "lot-orchard", "lot-stump", "lot-flowers", "lot-pond", "lot-grove", "lot-bench", "lot-hedge")     # scenery for any spot


def bridge_sides():
    """The near side of each bridge, a half to a sprite (bridges.py): (sprite, x, y) as for all that stands."""
    out = []
    for name, b in BRIDGES.items():
        for end, half in ((-1, "west"), (1, "east")):
            x, y = b.place(end * b.long / 2, -b.half)
            out.append((f"bridge-{name}-{half}", round(x), round(y) - FRONT))
    return out


def props(hoods, s):
    """Everything along the streets: (sprite, x, y), y being where it meets the ground less FRONT, as for a plot."""
    pick, out, full = random.Random(4), [], taken(hoods, s)
    x0, y0, *_ = EDGE

    def put(name, x, y, w, d):
        """Stands it with its foot at (x, y) if the ground w wide and d deep there is free."""
        a, b = round(x - w / 2) - x0, round(y - d * .75) - y0
        if full[b:b + d, a:a + w].any():
            return False
        full[b:b + d, a:a + w] = 1
        out.append((name, round(x), round(y) - FRONT))
        return True

    for q, h in hoods.items():
        put(f"mark-{q}", h["mark"]["x"], h["mark"]["y"] + FRONT, 0, 0)
    # the park behind the hall
    put("lot-fountain", -6, -112, 74, 34)
    for side in (-1, 1):
        put("bench", side * 104, 120, 0, 0)
        put("bush", side * 78, 124, 0, 0)
        put("lamp", side * 140, 96, 4, 4)
    for name, x, y in (("tree-round", -140, -160), ("tree-tall", -112, -128), ("tree-fir", -150, -106), ("tree-round", -152, -40), ("tree-tall", -148, 12), ("bench", -70, -152), ("tree-round", 84, -158),
                       ("tree-fir", 118, -130), ("tree-round", 150, -156), ("tree-tall", 146, -96), ("bush", 122, -92), ("bush", -62, -88), ("bush", 60, -92), ("tree-round", 158, -30), ("bush", 146, 14), ("tree-fir", 32, -172)):
        put(name, x, y, 18, 10)
    for _ in range(420):       # a wood, open in the middle
        x, y = pick.uniform(-168, 208), pick.uniform(-192, 132)
        if abs(x) > 74 + (y + 190) * .2:
            put(pick.choice(("tree-round", "tree-round", "tree-tall", "tree-fir")), x, y, 24, 14)
    for _ in range(60):
        put("bush", pick.uniform(-168, 196), pick.uniform(-192, 132), 16, 8)
    # lamps along the avenues, now on one side and now on the other
    for name in ("west avenue", "west bank", "east bank"):
        l = line(name)
        for i, y in enumerate(range(-520, 560, 88)):
            side = (16 if i % 2 else -16) if name == "west avenue" else 15 if name == "east bank" else -15
            put("lamp", x_at(l, y) + side, y + pick.uniform(-14, 14), 8, 6)
    # trees and bushes in what room is left, thickest where there is most
    for q, h in hoods.items():
        edge = [p for l in h["lanes"] for p in l]
        lo, hi = np.min(edge, 0), np.max(edge, 0)
        kinds = TREES[q]
        for n, (w, d, names) in ((160, (26, 15, [f"tree-{k}" for k in kinds])), (160, (17, 9, ["bush", "bush", "lamp"]))):
            for _ in range(n):
                x, y = pick.uniform(lo[0], hi[0]), pick.uniform(lo[1] - 60, hi[1] + 6)
                if not x_at(line(QUARTERS[q][4]), y) + 14 < x < x_at(line(QUARTERS[q][5]), y) - 14:
                    continue
                put(pick.choice(names), x, y, w, d)
    return out + bridge_sides()


def main():
    path = HERE / "layout.json"
    old = json.loads(path.read_text())
    planned, paths = city()
    s, doors = network(planned, paths)
    hoods = {}
    for q, (name, instrument, *_) in QUARTERS.items():
        own = sorted(p.stem for p in (HERE / "scenery").glob(f"lot-{q}-*.py"))
        # Each spot is scenery until its building comes. The neighborhood's own things stand once each, and trees and ponds
        # fill the rest, none of them twice before each has come once.
        theirs, pick, lots = planned[q]["spots"], random.Random(f"until {q}"), []
        while len(lots) < len(theirs):
            pick.shuffle(anywhere := list(ANYWHERE))
            lots += anywhere if lots else [*own, *anywhere]
        chosen = lots[:len(theirs)]
        pick.shuffle(chosen)
        square = planned[q]["square"]
        hoods[q] = {
            "name": name, "instrument": instrument, "colour": COLOURS[q],
            "square": {"x": square["x"], "y": square["y"], "door": doors[square["x"], square["y"]]},
            "spots": [{"x": p["x"], "y": p["y"], "width": p["width"], "door": doors[p["x"], p["y"]], "until": c} for p, c in zip(theirs, chosen)],
        }
    x, y, w, h = CITY
    write(path, {
        "hall": {"x": 0, "y": 0},
        "ground": {"x": EDGE[0], "y": EDGE[1]},
        "city": {"x": x, "y": y, "w": w, "h": h},
        "neighborhoods": hoods,
        "greens": [*(g for q in planned for g in planned[q]["greens"]), *PLAZA],
        "streets": {"points": s.points, "links": s.links},
        "props": [{"art": a, "x": x, "y": y} for a, x, y in props(planned, s)],
        # whoever's spot is gone is to be placed again (tools/place_plots.py)
        "plots": {i: p if (p.get("x"), p.get("y")) in {(t["x"], t["y"]) for t in hoods[p["neighborhood"]]["spots"]} else {"neighborhood": p["neighborhood"], "width": p["width"]} for i, p in old["plots"].items()},
    })


if __name__ == "__main__":
    main()
