"""The ground of the classroom city and the country it lies in (plan.py): hills, fields, woods, the river and the bay, and in
the middle of them the city's streets, neighborhoods and plaza, with the shadows of everything that always stands there.

    python3 game/content/grade4/town/ground.py

makes scenery/ground.png. Run it after plan.py, and after changing the drawing of anything plan.py's props use.

What lies flat is painted on a map first, one mark for each pixel of the picture, so any shape can have any edge. The map
then covers the land, the hills and the terrace, and light and shadow fall on it as on everything else.
"""
import json
import math
import random
import runpy
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parents[2] / "tools/art")]
import plan                      # noqa: E402
from kit import Kit              # noqa: E402
from look import AWAY, PER, UP, paint, save_flat   # noqa: E402

FLAT, TALL = PER * AWAY, PER * UP    # pixels down the picture for a unit of ground, and of height
RISE = plan.RAISED / TALL            # the terrace's height
X0, Y0, X1, Y1 = plan.EDGE

LANES = {"board": "#54736b", "blocks": "#7b9fd6", "garden": "#e4bd83", "science": "#cfe0ea", "art": "#f6cfc6", "sharpen": "#ffe998", "supplies": "#cfc0e2", "measure": "#faf3e0", "lunch": "#f7efe4"}
COAST = plan.curve((-1300, 800), (-1080, 830), (-860, 905), (-620, 860), (-420, 770), (-240, 742), (-90, 800), (30, 838), (150, 822), (290, 800), (460, 822), (640, 868), (860, 838), (1010, 760), (1300, 700))


def back(y, z=0.0):
    """How far away the ground is that is seen at y, standing z high."""
    return -y / FLAT - z * TALL / FLAT


class Map:
    """The flat of the land, as seen: which style of ground each pixel of the picture has."""

    def __init__(self):
        self.styles, self.image = [], Image.new("L", (X1 - X0, Y1 - Y0))
        self.draw = ImageDraw.Draw(self.image)

    def style(self, mat, colour=None):
        if (mat, colour) not in self.styles:
            self.styles.append((mat, colour))
        return self.styles.index((mat, colour))

    def at(self, points):
        return [(round(float(x) - X0), round(float(y) - Y0)) for x, y in points]

    def area(self, points, *style):
        self.draw.polygon(self.at(points), self.style(*style))

    def round(self, x, y, w, h, *style):
        self.draw.ellipse([*self.at([(x - w / 2, y - h / 2), (x + w / 2, y + h / 2)])[0], *self.at([(x + w / 2, y + h / 2)])[0]], self.style(*style))

    def way(self, points, half, *style):
        """A street or stream: round at its bends and ends."""
        fill, spots = self.style(*style), self.at(points)
        self.draw.line(spots, fill, round(2 * half))
        for x, y in spots:
            self.draw.ellipse([x - half + .5, y - half + .5, x + half - .5, y + half - .5], fill)

    def dashes(self, points, half, *style):
        """A dashed line along the points, as stitches are."""
        fill, run = self.style(*style), 0
        for a, b in zip(points, points[1:]):
            n = max(1, round(math.hypot(b[0] - a[0], b[1] - a[1])))
            for i in range(n):
                run += 1
                if run % 9 < 5:
                    x, y = self.at([(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n)])[0]
                    self.draw.rectangle([x, y, x + half, y + half], fill)

    def blob(self, x, y, w, h, *style, seed=0, wobble=.12):
        """A round patch with an uneven edge."""
        pick = random.Random(f"{x}{y}{seed}")
        waves = [(k, pick.uniform(0, 6.3), pick.uniform(.3, 1) * wobble / k ** .5) for k in (2, 3, 5)]
        out = []
        for i in range(48):
            a = i * math.pi / 24
            r = 1 + sum(s * math.sin(k * a + p) for k, p, s in waves)
            out.append((x + w / 2 * r * math.cos(a), y + h / 2 * r * math.sin(a)))
        self.area(out, *style)
        return out

    def land(self):
        """For paint(): which style is seen at each point, and the styles."""
        marks = np.array(self.image)
        def which(q):
            x, y = np.floor(q[:, 0] * PER - X0 + 1e-6), np.floor(-q[:, 1] * FLAT - q[:, 2] * TALL - Y0 + 1e-6)
            return marks[y.astype(int).clip(0, marks.shape[0] - 1), x.astype(int).clip(0, marks.shape[1] - 1)]
        return which, self.styles


def ground_of(q, lanes):
    """The outline of a neighborhood's own ground: to its avenues, and where there is none, a little beyond its last buildings."""
    _, _, top, foot, left, right, _, _ = plan.QUARTERS[q]
    phase = random.Random(q).uniform(0, 6)
    uneven = lambda i: 9 * math.sin(i * .11 + phase) + 5 * math.sin(i * .29)
    if top in plan.AVENUES:
        head = plan.clip(top, left, right)
    else:
        lane = lanes[0]
        head = [(x, y - 104 + uneven(i)) for i, (x, y) in enumerate(lane)]
        for side, i in (("left", 0), ("right", -1)):      # round its corners
            x = lane[i][0]
            head = [p if abs(p[0] - x) > 40 or (left if side == "left" else right) in plan.AVENUES else (p[0], p[1] + (1 - abs(p[0] - x) / 40) ** 2 * 34) for p in head]
    last = lanes[-1]
    base = [(x, y + (19 if foot not in plan.AVENUES else 0) + (uneven(i) * .5 if foot not in plan.AVENUES else 0)) for i, (x, y) in enumerate(last)]
    side = lambda name, a, b, out: [(x + (0 if name in plan.AVENUES else out * (20 + uneven(i))), y) for i, (x, y) in enumerate(plan.part(plan.DOWN[name], a, b))]
    lefts, rights = side(left, head[0][1] + 8, base[0][1] - 6, -1), side(right, head[-1][1] + 8, base[-1][1] - 6, 1)
    return head + rights + base[::-1] + lefts[::-1]


def country(m):
    """The land around the city."""
    m.area([(X0, Y0), (X1, Y0), (X1, Y1), (X0, Y1)], "meadow")
    pick = random.Random(12)
    for _ in range(46):
        m.blob(pick.uniform(X0, X1), pick.uniform(Y0, Y1), pick.uniform(120, 330), pick.uniform(60, 150), *pick.choice((("meadow", "#98ca6c"), ("grass", "#7fb356"), ("meadow", "#92bf62"))), wobble=.2)
    # fields, in the crooked quarters that hedges leave
    def field(corners, mat, colour=None):
        (ax, ay), (bx, by), (cx, cy), (dx, dy) = corners
        edge = [*plan.curve((ax, ay), ((ax + bx) / 2, (ay + by) / 2 - 5), (bx, by)), *plan.curve((bx, by), ((bx + cx) / 2 + 5, (by + cy) / 2), (cx, cy)),
                *plan.curve((cx, cy), ((cx + dx) / 2, (cy + dy) / 2 + 5), (dx, dy)), *plan.curve((dx, dy), ((dx + ax) / 2 - 5, (dy + ay) / 2), (ax, ay))]
        m.area(edge, "leaf", "#629265")
        mx, my = np.mean(corners, 0)
        m.area([(x + 4 * np.sign(mx - x), y + 4 * np.sign(my - y)) for x, y in edge], mat, colour)
    for corners, mat, *c in FIELDS:
        field(corners, mat, *c)
    # the river between its own banks
    wide = lambda p: plan.RIVER + 3 + max(0, abs(p[1] - 40) - 700) * .05
    for p, q in zip(plan.WATER, plan.WATER[1:]):
        m.way([p, q], wide(p) + 6, "sand", "#c39d63")
    for p, q in zip(plan.WATER, plan.WATER[1:]):
        m.way([p, q], wide(p), "water")
    # the bay
    m.area([(x, y - 26 - 8 * math.sin(x * .02)) for x, y in COAST] + [(X1, Y1), (X0, Y1)], "sand")
    m.area([*COAST, (X1 + 200, Y1), (X0 - 200, Y1)], "water", "#7bb4e0")
    m.area([(x, y + 7 + 3 * math.sin(x * .05)) for x, y in COAST] + [(X1 + 200, Y1), (X0 - 200, Y1)], "water", "#5596c4")
    m.area([(x, y + 46 + 14 * math.sin(x * .013)) for x, y in COAST] + [(X1 + 200, Y1), (X0 - 200, Y1)], "water")
    # roads to other towns
    for road in ROADS:
        m.way(road, 9, "sand", "#c39d63")
        m.way(road, 7, "sand", "#e4bd83")


FIELDS = [
    (((-1060, -640), (-900, -660), (-880, -520), (-1050, -500)), "wheat"),
    (((-1070, -486), (-880, -506), (-850, -380), (-1070, -350)), "crop"),
    (((-1070, -200), (-930, -210), (-900, -60), (-1070, -40)), "furrows"),
    (((-1075, -26), (-900, -46), (-880, 80), (-1075, 110)), "crop", "#98ca6c"),
    (((-1075, 330), (-900, 310), (-850, 440), (-1060, 480)), "wheat", "#e4bd83"),
    (((-890, 306), (-770, 320), (-730, 430), (-838, 436)), "crop"),
    (((-1070, 496), (-850, 456), (-800, 590), (-1050, 640)), "furrows", "#a48976"),
    (((-836, 452), (-716, 448), (-600, 560), (-786, 588)), "crop", "#88ba5d"),
    (((860, -560), (1000, -590), (1040, -440), (870, -420)), "furrows"),
    (((1014, -590), (1130, -600), (1130, -430), (1054, -436)), "wheat"),
    (((840, -404), (1040, -424), (1050, -280), (870, -250)), "crop"),
    (((880, 120), (1040, 100), (1070, 240), (900, 270)), "wheat"),
    (((900, 286), (1072, 256), (1100, 400), (890, 420)), "crop", "#98ca6c"),
    (((1056, 96), (1130, 90), (1130, 250), (1086, 240)), "furrows"),
]
_west, _east = (plan.x_at(plan.DOWN["west edge"], 116), 112), (plan.x_at(plan.DOWN["east edge"], 42), 42)
ROADS = [
    plan.curve(_west, (-800, 150), (-880, 210), (-980, 200), (-1100, 236)),
    plan.curve(_east, (820, 30), (900, 50), (990, 20), (1140, 40)),
    plan.curve((-560, -480), (-640, -600), (-610, -720), (-700, -830), (-660, -1020)),
    plan.curve((690, -460), (780, -560), (770, -680), (850, -800), (820, -1020)),
]


def city(m, hoods, s, paths):
    """The neighborhoods' grounds and the streets."""
    outline = {q: ground_of(q, hoods[q]["lanes"]) for q in plan.QUARTERS}
    m.area([*plan.clip("science foot", "west avenue", "west bank"), *plan.part(plan.WEST_BANK, -204, 152), *plan.clip("art top", "west avenue", "west bank")[::-1]], "grass")
    for q, spec in plan.QUARTERS.items():
        m.area(outline[q], spec[7])
        if spec[7] in ("felt", "mat"):       # hemmed cloths
            mx, my = np.mean(outline[q], 0)
            m.dashes([(x - 17 * np.tanh((x - mx) / 60), y - 15 * np.tanh((y - my) / 60)) for x, y in outline[q]], 1, "cream", "#f4e8cc")
    for q, h in hoods.items():
        _, _, _, _, left, right, _, _ = plan.QUARTERS[q]
        for _, p in [p for p in paths if p[0] == q]:
            m.way(p, plan.PATH, "lane", LANES[q])
        for i, l in enumerate(h["lanes"]):
            m.way(l, plan.LANE, "lane", LANES[q])
        for name, end in ((left, 0), (right, -1)):
            if name not in plan.AVENUES:
                top = h["lanes"][0][end][1] if plan.QUARTERS[q][2] not in plan.AVENUES else (plan.clip(plan.QUARTERS[q][2], left, right)[end][1])
                m.way(plan.part(plan.DOWN[name], top, h["lanes"][-1][end][1]), plan.LANE, "lane", LANES[q])
        for i, g in enumerate(h["greens"]):
            open_ground(m, q, i, g["x"], g["y"])
        square(m, q, h["square"]["x"], h["square"]["y"] + plan.FRONT - 20)
    # the river's quays, and the avenues over everything
    y0, y1 = hoods["supplies"]["lanes"][0][0][1] - 60, hoods["sharpen"]["lanes"][-1][0][1] + 6
    quay = plan.part(plan.WATER, y0, y1)
    ways = [plan.part(plan.DOWN["west avenue"], hoods["science"]["lanes"][0][0][1], hoods["art"]["lanes"][-1][0][1]),
            plan.part(plan.WEST_BANK, hoods["science"]["lanes"][0][-1][1], hoods["art"]["lanes"][-1][-1][1]),
            plan.part(plan.EAST_BANK, hoods["supplies"]["lanes"][0][0][1], hoods["sharpen"]["lanes"][-1][0][1])]
    ways += [plan.clip(n, plan.QUARTERS[q][4], plan.QUARTERS[q][5]) for q, n in (("board", "board foot"), ("blocks", "blocks foot"), ("science", "science foot"), ("art", "art top"), ("supplies", "supplies foot"), ("measure", "measure foot"), ("lunch", "lunch foot"))]
    ways.append([(plan.x_at(plan.DOWN["west avenue"], 63), 63), (plan.x_at(plan.WEST_BANK, 63), 63)])
    ways.append([(0, 60), (0, plan.y_at(plan.ACROSS["art top"], 0))])
    m.way(quay, plan.RIVER + 6, "cork", "#d7ae76")
    for w in ways:
        m.way(w, plan.AVENUE + 1, "cork", "#c39d63")
    for w in ways:
        m.way(w, plan.AVENUE, "cork")
    m.way(quay, plan.RIVER + 3, "cream")
    m.way(plan.part(plan.WATER, y0 - 40, y1 + 40), plan.RIVER, "water")
    # the wall of the quay is seen on the far side of the water
    marks = np.array(m.image)
    wet = marks == m.style("water")
    for down, style in ((5, ("cork", "#b09078")), (1, ("cork", "#8d7165"))):
        near = np.zeros_like(wet)
        for i in range(1, down + 1):
            near[i:] |= ~wet[:-i]
        near[:round(y0 - Y0)] = near[round(y1 - Y0):] = False
        marks[wet & near] = m.style(*style)
    m.image = Image.fromarray(marks)
    m.draw = ImageDraw.Draw(m.image)


def open_ground(m, q, i, x, y):
    """A place to play, at least 80 by 50: a lawn, or something of the neighborhood's own."""
    box = lambda x, y, w, h, *style: m.area([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)], *style)
    lawn = lambda edge, top: (m.blob(x, y, 94, 60, "grass", edge), m.blob(x, y, 88, 55, "grass", top))
    pick = random.Random(f"{q}{i}")
    if q == "board" and i:                 # chalked for hopscotch
        for n, (a, wide) in enumerate(((-34, 1), (-20, 1), (-6, 2), (8, 1), (22, 2), (36, 1))):
            for b in ((0,) if wide == 1 else (-7, 7)):
                box(x + a, y + b, 14, 14, "chalk")
                box(x + a, y + b, 12, 12, "slate", ("#3c5a55", "#437454")[n % 2])
    elif q == "blocks" and i:              # a floor of soft tiles
        for n in range(24):
            box(x - 35 + n % 6 * 14, y - 21 + n // 6 * 14, 14, 14, "cream", ("#e16052", "#f9cc69", "#88ba5d", "#7bb4e0")[(n + n // 6) % 4])
    elif q == "science" and i:             # a great lens
        for w, style in ((96, ("metal",)), (88, ("cream", "#b0d3db")), (60, ("cream", "#c9e4ea")), (30, ("cream", "#b0d3db"))):
            m.round(x, y, w, w * .66, *style)
    elif q == "art":                       # spilt paint
        for a, b, w, h, c in (((0, 0, 94, 58, "#eeada4"), (40, -26, 14, 9, "#eeada4"), (-46, 22, 12, 8, "#eeada4")) if i else ((0, 0, 92, 60, "#f9cc69"), (-48, -20, 14, 10, "#f9cc69"), (42, 28, 18, 9, "#f9cc69"))):
            m.blob(x + a, y + b, w, h, "cream", c, wobble=.22)
    elif q == "sharpen" and i:             # a floor of pencil wood
        box(x, y, 92, 54, "darkwood")
        for n in range(6):
            box(x, y - 22 + n * 8.8, 90, 7.8, "cream", ("#d7ae76", "#e4bd83")[n % 2])
    elif q == "supplies" and i:            # a felt rug
        box(x, y, 92, 54, "felt", "#8b7cac")
        box(x, y, 84, 46, "felt", "#ac98c4")
        m.dashes([(x - 38, y - 19), (x + 38, y - 19), (x + 38, y + 19), (x - 38, y + 19), (x - 38, y - 19)], 1, "cream")
    elif q == "measure" and i:             # a running track
        for w, h, style in ((98, 62, ("cream", "#d57c47")), (90, 55, ("cream",)), (88, 53, ("cream", "#d57c47")), (74, 41, ("cream",)), (72, 39, ("grass",))):
            m.round(x, y, w, h, *style)
    elif q == "lunch" and i:               # a picnic blanket
        m.area([(x - 48, y - 20), (x + 38, y - 29), (x + 48, y + 21), (x - 38, y + 29)], "cream")
        m.area([(x - 45, y - 18), (x + 36, y - 26), (x + 45, y + 19), (x - 36, y + 26)], "gingham", "#5b86c2")
    else:
        lawn(*{"board": ("#437454", "#54924f"), "garden": ("#98ca6c", "#a5da74"), "sharpen": ("#92bf62", "#88ba5d")}.get(q, ("#629265", "#7fb356")))
        for _ in range(16 if q == "garden" else 5):
            a, b = m.at([(x + pick.uniform(-32, 32), y + pick.uniform(-17, 17))])[0]
            m.draw.rectangle([a, b, a + 1, b + 1], m.style("cream", pick.choice(("#f6f3ea", "#f9cc69", "#eeada4"))))


def square(m, q, x, y):
    """The open square kept for a monument: about 100 by 54, paved with something of the neighborhood's own."""
    box = lambda w, h, *style: m.area([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)], *style)
    turn = lambda r, a: (x + r * math.cos(a), y + r * .56 * math.sin(a))
    if q == "board":
        for r, style in ((50, ("chalk",)), (48, ("board",)), (36, ("bluechalk",)), (34, ("board",)), (22, ("pinkchalk",)), (20, ("board",))):
            m.round(x, y, 2 * r, r * 1.12, *style)
    elif q == "blocks":
        for w, c in ((100, "#c34a48"), (80, "#f9cc69"), (60, "#54924f"), (40, "#f4e8cc")):
            box(w, w * .56, "cream", c)
    elif q == "garden":
        for i in range(7):
            a, b = turn(32, i * math.pi * 2 / 7 - 1.57)
            m.round(a, b, 38, 24, "cream", "#eeada4" if i % 2 else "#d89898")
        m.round(x, y, 46, 27, "cream", "#f9cc69")
    elif q == "science":
        for i in range(-3, 4):
            for j in (-1, 0, 1):
                a, b = x + i * 15, y + j * 17 + (i % 2) * 8.5 - 4
                m.area([(a - 9, b), (a - 5, b - 8), (a + 5, b - 8), (a + 9, b), (a + 5, b + 8), (a - 5, b + 8)], "cream", ("#b0d3db", "#7bb4e0", "#c8c1c8")[(i + 2 * j) % 3])
    elif q == "art":
        for i, c in enumerate(("#e16052", "#f4964c", "#f9cc69", "#88ba5d", "#54a89f", "#7bb4e0", "#8b7cac", "#d89898")):
            m.area([(x, y), *[turn(50, (i + t / 6) * math.pi / 4) for t in range(7)]], "cream", c)
        m.round(x, y, 40, 22, "cream")
    elif q == "sharpen":                 # the end of a pencil
        for r, style in ((52, ("cream", "#e3b347")), (44, ("cream", "#e4bd83")), (15, ("cream", "#4c3d48"))):
            m.area([turn(r, i * math.pi / 3) for i in range(6)], *style)
    elif q == "supplies":                # a pegboard
        box(100, 54, "cream", "#b09078")
        box(96, 50, "cream", "#e9dabc")
        for i in range(12):
            for j in range(6):
                a, b = m.at([(x - 44 + i * 8, y - 20 + j * 8)])[0]
                m.draw.rectangle([a, b, a + 1, b + 1], m.style("cream", "#8b5846"))
    elif q == "measure":                 # a clock's face
        m.round(x, y, 102, 57, "cream", "#4c3d48")
        m.round(x, y, 97, 53, "cream")
        for i in range(12):
            m.way([turn(38 if i % 3 else 34, i * math.pi / 6), turn(44, i * math.pi / 6)], 1.5, "cream", "#4c3d48")
    else:                                # a plate
        for r, style in ((51, ("cream", "#7bb4e0")), (47, ("white",)), (33, ("cream", "#c8c1c8")), (31, ("white",))):
            m.round(x, y, 2 * r, r * 1.12, *style)


def hills(k):
    """The downs the river comes from."""
    pick = random.Random(3)
    for y, lo, hi in ((-1010, 26, 34), (-950, 18, 26), (-880, 12, 19)):
        x = X0 - 60 + pick.uniform(0, 90)
        while x < X1 + 60:
            r = pick.uniform(lo, hi)
            if abs(x - plan.x_at(plan.WATER, y - 20)) > r * PER * .82 + 30:
                k.ball("grass", x / PER, back(y + pick.uniform(-16, 16)), -r * .2, r, .62, colour=pick.choice(("#88ba5d", "#7fb356", "#83b85a")))
            x += r * PER * pick.uniform(.8, 1.5)


def woods(k, m, hoods):
    """Trees outside the city: in woods, along the hedges and here and there. They keep clear of all that is not meadow."""
    pick, marks = random.Random(21), np.array(m.image)
    grassy = np.isin(marks, [i for i, (mat, _) in enumerate(m.styles) if mat in ("meadow", "grass")])
    near = Image.new("1", m.image.size)       # the city, and room before its walls for the tops of trees
    d = ImageDraw.Draw(near)
    for q in plan.QUARTERS:
        d.polygon(m.at(ground_of(q, hoods[q]["lanes"])), 1)
    d.polygon(m.at([*plan.WEST_BANK, *plan.EAST_BANK[::-1]]), 1)
    town = np.array(near)
    stood = []
    def tree(x, y, size, kinds, gap):
        a, b = round(x) - X0, round(y) - Y0
        if not (20 < a < marks.shape[1] - 20 and 20 < b < marks.shape[0] - 6) or not grassy[b - 6:b + 6, a - 9:a + 9].all() or town[max(0, b - 46):b + 14, a - 16:a + 16].any():
            return
        if any(abs(x - u) < gap and abs(y - v) < gap * .7 for u, v in stood):
            return
        stood.append((x, y))
        k.tree(x / PER, back(y), 0, pick.choice(kinds), size)
    for x, y, w, h, n, kinds in WOODS:
        for _ in range(n):
            a, r = pick.uniform(0, 6.3), math.sqrt(pick.random())
            tree(x + w / 2 * r * math.cos(a), y + h / 2 * r * math.sin(a), pick.uniform(.9, 1.35), kinds, 17)
    for _ in range(420):
        tree(pick.uniform(X0, X1), pick.uniform(-820, 860), pick.uniform(.8, 1.2), ("round", "tall", "round"), 60)


WOODS = [(-880, -330, 170, 130, 60, ("fir", "round", "fir")), (-820, -40, 130, 150, 50, ("round", "tall")), (-790, 200, 130, 90, 34, ("round", "fir")), (-330, 660, 420, 120, 90, ("round", "tall", "fir")),
         (-880, 740, 240, 130, 60, ("fir",)), (860, -160, 190, 170, 70, ("round", "fir", "tall")), (850, 600, 230, 260, 100, ("round", "tall", "fir")), (10, -770, 300, 70, 50, ("fir", "round")),
         (-420, -720, 260, 90, 56, ("round", "fir")), (560, -780, 220, 80, 44, ("fir",)), (1030, 640, 160, 220, 60, ("fir", "round")), (30, 650, 130, 70, 30, ("round", "tall")), (820, 340, 90, 200, 34, ("round",))]


def terrace(k, hoods, land):
    """Blackboard Heights, held up by a wall of books, with steps up to it."""
    outline = np.array(ground_of("board", hoods["board"]["lanes"]))
    lane, pick = hoods["board"]["lanes"][-1], random.Random(7)
    spots = [p for p in outline]
    x, x1 = lane[0][0] - 20, lane[-1][0] + 2
    top = Image.new("1", (X1 - X0, Y1 - Y0))
    ImageDraw.Draw(top).polygon([(round(a - X0), round(b - Y0)) for a, b in spots], 1)
    ImageDraw.Draw(top).line([(round(a - X0), round(b - Y0)) for a, b in plan.DOWN["west avenue"]], 0, 2 * plan.AVENUE + 2)
    top = np.array(top)
    while x < x1 - 3:
        w = min(pick.choice((7, 9, 11, 13)), x1 - x)
        mid = x + w / 2
        column = np.flatnonzero(top[:, round(mid) - X0])
        foot = plan.y_at(lane, mid) + 17
        if len(column):
            wall = back(foot, RISE)
            step = any(abs(mid - s) < 19 for s in plan.STAIRS)
            for run in np.split(column, np.flatnonzero(np.diff(column) > 1) + 1):      # each stretch of it that is on the Heights
                end = run[-1] + 1 + Y0
                near = back(foot if end > foot - 30 else end, RISE)
                k.box("slate", mid / PER, near, 0, w / PER, back(run[0] + Y0, RISE) - near, RISE, land=land)
            if not step:
                h = RISE + pick.choice((0, 0, .15, .3))
                k.box(pick.choice(("red", "blue", "green", "purple", "orange", "teal", "darkwood", "yellow")), mid / PER, wall - .7, 0, w / PER - .04, .7, h)
                for z in (.35, h * .72):
                    k.box("cream", mid / PER, wall - .74, z, w / PER - .04, .1, .13)
        x += w
    for s in plan.STAIRS:
        wall = back(plan.y_at(lane, s) + 14, RISE)
        for i in range(6):
            k.box("chalk" if i % 2 else "cream", s / PER, wall - .3 * (6 - i), 0, 3.4, .3 * (6 - i) + .3, RISE * (i + 1) / 6)


def bridges(k):
    for y in plan.BRIDGES:
        a, b = plan.x_at(plan.WEST_BANK, y) + 8, plan.x_at(plan.EAST_BANK, y) - 8
        mid, wide = (a + b) / 2 / PER, (b - a) / PER
        half = 14 if y == 48 else 10
        near, far = back(y + half), back(y - half)
        k.box("ruler", mid, near, .3, wide, far - near, .16)
        for edge in (near - .1, far - .06):
            k.box("lightwood", mid, edge, .46, wide, .16, .4)
            for i in range(4):
                k.box("red", mid + (i / 3 - .5) * (wide - .4), edge - .04, .3, .28, .24, .9)


def squares(k, hoods):
    """The plaza before the hall."""
    for mat, r, h in (("cream", 12.6, .1), ("spokes", 11.8, .14), ("cream", 8.6, .18), ("spokes", 8, .22)):
        k.cyl(mat, 0, back(44), 0, r, h)


def shadows(k, layout, board):
    """The hall and the props, only as the shadows they cast."""
    standing = [("hall", layout["hall"])] + [(p["art"], p) for p in layout["props"]]
    draws = {name: runpy.run_path(str(HERE / "scenery" / f"{name}.py"))["draw"] for name in {n for n, _ in standing}}
    top = Image.new("1", (X1 - X0, Y1 - Y0))
    ImageDraw.Draw(top).polygon([(round(a - X0), round(b - Y0)) for a, b in board], 1)
    for name, at in standing:
        x, y = at["x"], at["y"] + plan.FRONT
        z = RISE if top.getpixel((x - X0, y - Y0)) else 0
        k.base = (x / PER, back(y, z), z)
        k.at(0, 0)
        before = len(k.solids)
        draws[name](k)
        for s in k.solids[before:]:
            s["cast_only"] = True
    k.base = (0, 0, 0)
    k.at(0, 0)


def main():
    hoods, paths = plan.city()
    streets, _ = plan.network(hoods, paths)
    m = Map()
    country(m)
    city(m, hoods, streets, paths)
    land = m.land()
    k = Kit("ground")
    k.tag = "ground"
    k.box("meadow", (X0 + X1) / 2 / PER, back(Y1 + 60), -1, (X1 - X0) / PER + 40, (Y1 - Y0 + 400) / FLAT, 1, land=land)
    hills(k)
    woods(k, m, hoods)
    terrace(k, hoods, land)
    bridges(k)
    squares(k, hoods)
    shadows(k, json.loads((HERE / "layout.json").read_text()), ground_of("board", hoods["board"]["lanes"]))
    print(len(k.solids), "solids")
    save_flat(paint(k.solids, X1 - X0, Y1 - Y0, -X0, -Y0), HERE / "scenery/ground.png")


if __name__ == "__main__":
    main()
