"""The ground of the classroom city and the country it lies in (plan.py): hills, fields, woods, the river and the bay, and in
the middle of them the city's streets, neighborhoods and plaza, with the shadows of everything that always stands there.

    python3 game/content/grade4/town/ground.py

makes scenery/ground.png. Run it after plan.py, and after changing the drawing of anything plan.py's props use.
Then run wildlife.py, which finds the animals' homes on it.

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
from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parents[2] / "tools/art")]
import bridges                   # noqa: E402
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


def noise(seed, period):
    """An uneven surface over the whole picture, -1..1, whose bumps are about `period` pixels apart."""
    w, h = X1 - X0, Y1 - Y0
    rough = np.random.default_rng(seed).uniform(0, 255, (h // period + 3, w // period + 3)).astype("uint8")
    whole = Image.fromarray(rough).resize((rough.shape[1] * period, rough.shape[0] * period), Image.BICUBIC)
    return np.asarray(whole, float)[:h, :w] / 127.5 - 1


def blurred(mask, radius):
    """How much of the ground around each pixel is in the mask, 0..1."""
    return np.asarray(Image.fromarray((mask * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(radius)), float) / 255


def moved(a, down, right=0):
    """The picture moved, with nothing where nothing came from."""
    out = np.roll(a, (down, right), (0, 1))
    if down:
        out[slice(0, down) if down > 0 else slice(down, None)] = 0
    if right:
        out[:, slice(0, right) if right > 0 else slice(right, None)] = 0
    return out


def around(mask, reach):
    """The mask and all within `reach` pixels of it."""
    return np.asarray(Image.fromarray(mask).convert("L").filter(ImageFilter.MaxFilter(2 * reach + 1))) > 0


def filled(points):
    """The ground inside an outline, its corners rounded off."""
    im = Image.new("1", (X1 - X0, Y1 - Y0))
    ImageDraw.Draw(im).polygon([(round(float(x) - X0), round(float(y) - Y0)) for x, y in points], 1)
    return blurred(np.array(im), 9) > .5


class Map:
    """The flat of the land, as seen: which style of ground each pixel of the picture has."""

    def __init__(self):
        self.styles, self.image = [], Image.new("L", (X1 - X0, Y1 - Y0))
        self.draw = ImageDraw.Draw(self.image)
        self.light = np.zeros((Y1 - Y0, X1 - X0))      # how much lighter than its style each pixel is

    @property
    def marks(self):
        return np.array(self.image)

    @marks.setter
    def marks(self, marks):
        self.image = Image.fromarray(marks)
        self.draw = ImageDraw.Draw(self.image)

    def of(self, *mats):
        """Where the ground is of one of these materials."""
        return np.isin(np.array(self.image), [i for i, (mat, _) in enumerate(self.styles) if mat in mats])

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
            at = y.astype(int).clip(0, marks.shape[0] - 1), x.astype(int).clip(0, marks.shape[1] - 1)
            return marks[at], self.light[at]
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
    # the bay: sand, shallows, and the deep
    bay = lambda out: [(x, y + out(x)) for x, y in COAST] + [(X1 + 200, Y1), (X0 - 200, Y1)]
    m.area(bay(lambda x: -26 - 8 * math.sin(x * .02)), "sand")
    m.area(bay(lambda x: -7 - 3 * math.sin(x * .031)), "sand", "#d7ae76")
    m.area(bay(lambda x: 0), "water", "#7bb4e0")
    m.area(bay(lambda x: 13 + 5 * math.sin(x * .05)), "water", "#5596c4")
    m.area(bay(lambda x: 50 + 14 * math.sin(x * .013)), "water")
    # the river, spreading as it nears the bay and cutting a deeper way through the shallows
    shore = 836
    wide = lambda y: plan.RIVER + 1 + max(0, -y - 660) * .03 + max(0, y - 690) * .12 + max(0, min(y, shore + 8) - 770) ** 1.5 * .035 - max(0, y - shore - 8) * .95
    low = [p for p in plan.WATER if p[1] < shore + 62]
    for grow, style in ((lambda x, y: 5 + 4 * math.sin(y * .045 + x * .02), ("sand", "#c39d63")), (lambda x, y: 0, ("water", "#5596c4")), (lambda x, y: -5 - 2 * math.sin(y * .06), ("water",))):
        for p, q in zip(low, low[1:]):
            if style[0] == "sand" and p[1] > shore - 6:
                continue
            m.way([p, q], wide(p[1]) + grow(*p), *style)
    rows, cols = np.indices((Y1 - Y0, X1 - X0))
    beyond = rows + Y0 > np.interp(cols + X0, COAST[:, 0], COAST[:, 1]) - 3      # no sand of the river's is left out in the bay
    marks = m.marks
    marks[beyond & m.of("sand") & (np.abs(cols + X0 - plan.x_at(plan.WATER, shore)) < 120)] = m.style("water", "#7bb4e0")
    m.marks = marks
    # roads to other towns, and tracks along the river
    for road, half in ROADS:
        m.way(road, half + 1, "sand", "#c39d63")
        m.way(road, half, "sand", "#e4bd83")
        if half > 6:         # grass grows between the wheels
            for i, (p, q) in enumerate(zip(road, road[1:])):
                if math.sin(i * .37) + math.sin(i * 1.13) > .35:
                    m.way([p, q], 1, "meadow")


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
edge = lambda name, y: (plan.x_at(plan.DOWN[name], y), y)
_banks = [plan.part(plan.beside(plan.WATER, side * (plan.RIVER + plan.AVENUE + 4)), a, b) for side in (-1, 1) for a, b in ((-1090, -520), (600, 796))]
ROADS = [       # each with half its width; those that go on from an avenue begin a little inside it
    (plan.curve((plan.x_at(plan.DOWN["west edge"], 116) + 34, 122), edge("west edge", 116), (-800, 150), (-880, 210), (-980, 200), (-1100, 236)), 8),
    (plan.curve((plan.x_at(plan.DOWN["east edge"], 42) - 34, 40), edge("east edge", 42), (820, 30), (900, 50), (990, 20), (1140, 40)), 8),
    (plan.curve((-664, -236), (-706, -232), (-772, -300), (-752, -450), (-690, -640), (-640, -740), (-720, -850), (-660, -1020)), 8),
    (plan.curve((668, -256), (706, -260), (790, -236), (900, -216), (1010, -238), (1140, -210)), 7),
    (plan.curve((676, 408), (712, 402), (790, 440), (884, 446), (1000, 436), (1140, 474)), 7),
    (plan.curve(edge("east edge", -460), (780, -560), (770, -680), (850, -800), (820, -1020)), 6),
    (plan.curve((-196, -556), (-196, -610), (-238, -700), (-170, -820), (-216, -1020)), 7),
    (plan.curve((-166, 540), (-152, 590), (-190, 660), (-172, 700), (-184, 730)), 6),
    *((bank, 5) for bank in _banks),
]
# where the paving of an avenue wears away and a road goes on
WORN = [ROADS[i] for i in (0, 1, 2, 3, 4, 6, 7)]


def city(m, hoods, s, paths):
    """The neighborhoods' grounds and the streets."""
    outline = {q: ground_of(q, hoods[q]["lanes"]) for q in plan.QUARTERS}
    m.area([*plan.clip("science foot", "west avenue", "west bank"), *plan.part(plan.WEST_BANK, -204, 152), *plan.clip("art top", "west avenue", "west bank")[::-1]], "grass")
    for q, spec in plan.QUARTERS.items():
        m.marks = np.where(filled(outline[q]), m.style(spec[7]), m.marks).astype("uint8")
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
    settle(m, outline)
    before = m.marks
    for q, h in hoods.items():
        for i, g in enumerate(h["greens"]):
            open_ground(m, q, i, g["x"], g["y"])
        square(m, q, h["square"]["x"], h["square"]["y"] + plan.FRONT - 20)
    # none of it reaches past the neighborhood it is in
    within = Image.new("1", m.image.size)
    for points in outline.values():
        ImageDraw.Draw(within).polygon(m.at(points), 1)
    m.marks = np.where(blurred(np.array(within), 4) > .8, m.marks, before)
    pave(m, hoods)
    fringe(m)
    reflections(m)


def settle(m, outline):
    """Lets the ground of the country and of the city grow into one another: edges wander, and grass takes hold of the city's
    outermost ground in patches. Well inside the city everything keeps its place."""
    inner = Image.new("1", m.image.size)
    d = ImageDraw.Draw(inner)
    for points in outline.values():
        d.polygon(m.at(points), 1)
    d.polygon(m.at([*plan.part(plan.WEST_BANK, -560, 560), *plan.part(plan.EAST_BANK, -560, 640)[::-1]]), 1)
    town = np.array(inner)
    loose = 1 - ((blurred(town, 9) - .5) * 2.4).clip(0, .86)
    marks = m.marks
    dx, dy = ((6 * noise(a, 17) + 2.6 * noise(a + 1, 6) + 1.2 * noise(a + 2, 3)) * loose for a in (40, 50))
    rows, cols = np.indices(marks.shape)
    marks = marks[(rows + dy).round().astype(int).clip(0, marks.shape[0] - 1), (cols + dx).round().astype(int).clip(0, marks.shape[1] - 1)]
    m.marks = marks
    grass = m.of("meadow", "grass", "leaf")
    grounds = m.of(*(spec[7] for spec in plan.QUARTERS.values() if spec[7] != "grass"))
    taken = grounds & (blurred(grass, 11) + .2 * noise(60, 11) + .16 * noise(61, 4) > .5)
    marks[taken] = m.style("meadow")
    m.marks = marks


def pave(m, hoods):
    """The avenues with their kerbs, and the river's stone quay."""
    y0, y1 = hoods["supplies"]["lanes"][0][0][1] - 46, hoods["sharpen"]["lanes"][-1][0][1] + 6
    quay = plan.part(plan.WATER, y0, y1)
    ways = [plan.part(plan.DOWN["west avenue"], -566, 560), plan.part(plan.WEST_BANK, y0, y1), plan.part(plan.EAST_BANK, y0, y1)]
    ways += [plan.clip(n, plan.QUARTERS[q][4], plan.QUARTERS[q][5]) for q, n in (("board", "board foot"), ("blocks", "blocks foot"), ("science", "science foot"), ("art", "art top"), ("supplies", "supplies foot"), ("measure", "measure foot"), ("lunch", "lunch foot"))]
    ways.append([(plan.x_at(plan.DOWN["west avenue"], 63), 63), (plan.x_at(plan.WEST_BANK, 63), 63)])
    ways.append([(0, 60), (0, plan.y_at(plan.ACROSS["art top"], 0))])
    for road, half in WORN:
        near = [p for p in road if math.hypot(*(p - road[0])) < 62]
        m.way(near, half + 1, "sand", "#c39d63")
        m.way(near, half, "sand", "#e4bd83")
    before = m.marks
    m.way(quay, plan.RIVER + 8, "cork")
    for w in ways:
        m.way(w, plan.AVENUE + 1, "cork")
    paved = m.of("cork")
    # at the city's ends the paving wears away, stone by stone, and leaves the road
    rows, cols = np.indices(paved.shape)
    stones = np.random.default_rng(8).uniform(0, 1, (paved.shape[0] // 5 + 1, paved.shape[1] // 8 + 2))[rows // 5, (cols + rows // 5 % 2 * 4) // 8]
    ends = [(road[0], road[min(8, len(road) - 1)] - road[0]) for road, _ in WORN]
    ends += [((plan.x_at(b, y), y), (0, way)) for b in (plan.WEST_BANK, plan.EAST_BANK) for y, way in ((y0 + 14, -1), (y1 - 14, 1))]
    wearing = np.zeros_like(paved)
    for (x, y), (ox, oy) in ends:
        size = math.hypot(ox, oy)
        right, down = cols - (x - X0), rows - (y - Y0)
        along, across = (right * ox + down * oy) / size, (right * oy - down * ox) / size
        wearing |= (np.abs(across) < 24) & (along > -16) & (along < 70)
        paved &= ~((np.abs(across) < 24) & (along > -12) & (along < 70) & (stones < (along + 12) / 38))
    marks = np.where(paved, m.marks, before)
    # a kerb of pale stones, laid end to end, with the ground a little lower beyond it
    outside = ~paved & ~np.isin(marks, [m.style("water")])
    upright = around(moved(outside, 0, 1) | moved(outside, 0, -1), 0) & ~(moved(outside, 1) | moved(outside, -1))
    kerb = paved & around(outside, 2)
    joint = np.where(upright, rows % 8 == 0, cols % 9 == 0)
    kept = ~wearing
    marks[kerb & kept] = m.style("cream", "#d9cab2")
    marks[kerb & kept & joint] = m.style("cream", "#b09078")
    m.light[around(kerb & kept, 1) & outside] -= .08
    m.light[paved & ~kerb & around(kerb & kept, 1)] -= .06
    m.light[moved(kerb & kept, 2) & outside] -= .05
    m.marks = marks
    # the quay: a coping of cut stone, and its wall seen on the far side of the water
    m.way(quay, plan.RIVER + 3, "cream")
    m.way(plan.part(plan.WATER, y0 - 30, y1 + 30), plan.RIVER + 1, "water")
    marks = m.marks
    coping = np.isin(marks, [m.style("cream")]) & around(marks == m.style("water"), 4)
    marks[coping & (rows % 11 == 0)] = m.style("cream", "#c8c1c8")
    wet = marks == m.style("water")
    for down, style in ((6, ("cork", "#b09078")), (1, ("cork", "#8d7165"))):
        near = np.zeros_like(wet)
        for i in range(1, down + 1):
            near |= moved(coping, i)
        marks[wet & near] = m.style(*style)
    m.marks = marks


def fringe(m):
    """Every edge where grass meets something else: the turf is a little higher, so it shades what lies below it, its own edge
    is darker, and blades stand up over what lies behind. Water has a bank, a pale edge and, at the bay, foam."""
    marks, pick = m.marks, np.random.default_rng(5)
    grass, water = m.of("meadow", "grass"), m.of("water")
    crops = m.of("crop", "wheat", "furrows", "leaf")
    other = ~grass & ~water & ~crops
    chance = pick.uniform(0, 1, marks.shape)
    # turf above, ground below: a lip of earth and a line of shade
    m.light[grass & moved(other, -1)] -= .13
    m.light[grass & moved(other, -2)] -= .07
    m.light[other & moved(grass, 1)] -= .09
    m.light[grass & (moved(other, 0, 1) | moved(other, 0, -1))] -= .06
    # ground above, turf below: blades of uneven height
    foot = grass & moved(other | water, 1)
    tall = np.where(foot, np.digitize(chance, (.38, .62, .8, .92)), 0)
    for up in range(1, 5):
        here = moved((tall >= up).astype("uint8"), -up) > 0
        here &= other | water
        marks[here] = m.style("grass", "#72a759" if up % 2 else "#88ba5d")
    m.light[foot] -= .05
    # a lane is a little worn down: its edge is in shade
    lane = m.of("lane")
    m.light[lane & (moved(~lane, 1) | moved(~lane, 0, 1))] -= .06
    # tufts that have taken root in the ground nearby
    near = other & (blurred(grass, 8) > .16) & ~m.of("cork", "lane", "cream", "chalk", "white", "board")
    seeds = near & (chance > .987)
    for dy, dx, c in ((0, 0, "#568559"), (-1, 0, "#72a759"), (-1, -1, "#72a759"), (-1, 1, "#88ba5d"), (-2, -1, "#88ba5d"), (-2, 1, "#98ca6c"), (0, 1, "#568559")):
        marks[(moved(seeds.astype("uint8"), dy, dx) > 0) & other] = m.style("grass", c)
    # water: a bank of earth under the far side, a pale edge all round
    natural = (grass | m.of("sand"))
    bank = np.zeros_like(water)
    for i in (1, 2, 3):
        bank |= water & moved(natural, i)
    pale = water & around(natural, 5) & ~bank
    marks[pale & (noise(70, 7) > -.45)] = m.style("water", "#7bb4e0")
    marks[pale & around(natural, 1) & (noise(71, 9) > .1)] = m.style("cream", "#b0d3db")
    rows, _ = np.indices(marks.shape)
    river = rows < 770 - Y0
    marks[bank & river] = m.style("soil", "#8d7165")
    marks[bank & river & moved(natural, 1)] = m.style("soil", "#724f40")
    foam = water & ~river & (moved(m.of("sand"), 1) | moved(m.of("sand"), 2)) & (noise(72, 13) > -.5)
    marks[foam] = m.style("white")
    m.marks = marks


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


def growing(k, m, hoods):
    """What grows and lies along the edges: stones, low bushes and flowers where the city meets the country, hedges round the
    fields, reeds by the river."""
    pick, grass = random.Random(33), m.of("meadow", "grass")
    fits = lambda x, y, r: grass[max(0, round(y - Y0) - r // 2):round(y - Y0) + r // 2 + 1, max(0, round(x - X0) - r):round(x - X0) + r + 1].mean() > .8
    stone = lambda x, y, z, r: k.ball("metal", x / PER, back(y, z), z + r * .25, r, .75, colour=pick.choice(("#e6e3e3", "#e9dabc", "#d8ccb0")))
    def bit(x, y, z=0.0):
        what = pick.random()
        if what < .36:
            for i in range(pick.choice((1, 2, 2, 3))):
                stone(x + i * 5 - 4, y + pick.uniform(-2, 2), z, pick.uniform(.22, .48))
        elif what < .7:
            r = pick.uniform(.35, .62)
            k.ball(pick.choice(("leaf", "lightleaf")), x / PER, back(y, z), z + r * .5, r)
            if what < .5:
                k.ball("leaf", (x + 7) / PER, back(y + 2, z), z + .2, r * .65)
        else:
            for i in range(3):
                k.ball("leaf", (x + i * 4 - 4) / PER, back(y + i % 2 * 4, z), z + .1, .27)
                k.ball(pick.choice(("white", "yellow", "pink", "purple")), (x + i * 4 - 4) / PER, back(y + 1 + i % 2 * 4, z), z + .4, .16)
    for q, h in hoods.items():
        z = RISE if q == "board" else 0
        run = 0
        points = ground_of(q, h["lanes"])
        for (ax, ay), (bx, by) in zip(points, points[1:]):
            run += math.hypot(bx - ax, by - ay)
            if run > 13:
                run = pick.uniform(-16, 6)
                x, y = ax + pick.uniform(-7, 7), ay + pick.uniform(-6, 6)
                if fits(x, y, 5):
                    bit(x, y, z)
            if q == "board" and ax < -660 and pick.random() < .5 and fits(ax - 4, ay, 4):       # the side of the Heights is a rocky bank
                stone(ax - pick.uniform(0, 6), ay + 8, 0, pick.uniform(.5, .95))
    corner = hoods["board"]["lanes"][-1][0]        # and it ends against its wall of books
    for dx, dy, size in ((-24, 6, .9), (-27, 14, .7), (-22, 20, 1.1), (-25, -6, .8), (-20, -12, .55), (-30, 22, .5)):
        stone(corner[0] + dx, corner[1] + dy + 14, 0, size)
    for corners, *_ in FIELDS:
        for (ax, ay), (bx, by) in zip(corners, [*corners[1:], corners[0]]):
            n = int(math.hypot(bx - ax, by - ay) / 11)
            gate = pick.randrange(1, max(2, n - 1))
            for i in range(n):
                if abs(i - gate) > 1:
                    t, r = i / n, pick.uniform(.5, .85)
                    k.ball("leaf", (ax + (bx - ax) * t) / PER, back(ay + (by - ay) * t - 3 * math.sin(t * math.pi)), r * .5, r, .9, colour=pick.choice(("#568559", "#5a9c48", "#629265")))
    wet = m.of("water")
    for x, y in plan.WATER:
        if -900 < y < -590 or 662 < y < 815:
            for side in (-1, 1):
                if pick.random() < .3:
                    row, col = round(y - Y0), round(x - X0)
                    while 0 < col < wet.shape[1] - 1 and wet[row, col]:
                        col += side
                    a = col + X0 + side * pick.uniform(-2, 4)
                    if pick.random() < .45:
                        stone(a, y, 0, pick.uniform(.4, .8))
                        stone(a + side * 6, y + 3, 0, pick.uniform(.25, .4))
                    else:
                        for i in range(pick.randint(3, 6)):
                            tall = pick.uniform(.9, 1.9)
                            k.cyl("leaf", a / PER + i * .22 - .5, back(y + pick.uniform(-3, 3)), 0, .08, tall)
                            if i % 2:
                                k.cyl("wood", a / PER + i * .22 - .5, back(y), tall - .1, .12, .4)


def woods(k, m, hoods):
    """Trees outside the city: in woods, along the hedges and here and there. They keep clear of all that is not meadow."""
    pick, marks, grassy = random.Random(21), m.marks, m.of("meadow", "grass")
    near = Image.new("1", m.image.size)       # the city, and room before its walls for the tops of trees
    d = ImageDraw.Draw(near)
    for q in plan.QUARTERS:
        d.polygon(m.at(ground_of(q, hoods[q]["lanes"])), 1)
    d.polygon(m.at([*plan.WEST_BANK, *plan.EAST_BANK[::-1]]), 1)
    town = np.array(near)
    stood = []
    def tree(x, y, size, kinds, gap):
        a, b = round(x) - X0, round(y) - Y0
        if not (20 < a < marks.shape[1] - 20 and 20 < b < marks.shape[0] - 6) or not grassy[b - 6:b + 6, a - 9:a + 9].mean() > .97 or town[max(0, b - 46):b + 14, a - 16:a + 16].any():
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
    x, x1 = lane[0][0] - 20, lane[-1][0] + 2
    top = Image.fromarray(filled(outline))
    ImageDraw.Draw(top).line([(round(a - X0), round(b - Y0)) for a, b in plan.DOWN["west avenue"]], 0, 2 * plan.AVENUE + 2)
    top = np.array(top)
    for at in range(0, top.shape[1], 2):
        column = np.flatnonzero(top[:, at])
        for run in np.split(column, np.flatnonzero(np.diff(column) > 1) + 1) if len(column) else ():      # each stretch of it that is on the Heights
            foot, end = plan.y_at(lane, at + X0 + 1) + 17, run[-1] + 1 + Y0
            near = back(foot if end > foot - 30 else end, RISE)
            k.box("slate", (at + X0 + 1) / PER, near, 0, .2, back(run[0] + Y0, RISE) - near, RISE, land=land)
    while x < x1 - 3:
        w = min(pick.choice((7, 9, 11, 13)), x1 - x)
        mid = x + w / 2
        foot = plan.y_at(lane, mid) + 17
        if top[:, round(mid) - X0].any():
            wall = back(foot, RISE)
            step = any(abs(mid - s) < 19 for s in plan.STAIRS)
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


def crossings(k):
    """The bridges, all but their near sides, which are scenery."""
    for name, b in plan.BRIDGES.items():
        k.base = (b.x / PER, back(b.y), 0)
        k.at(0, 0)
        bridges.draw(k, name)
    k.base = (0, 0, 0)
    k.at(0, 0)


def reflections(m):
    """Each bridge in the water before it, broken up by the ripples."""
    marks, (rows, cols) = m.marks, np.indices((Y1 - Y0, X1 - X0))
    water = m.of("water")
    shake = np.random.default_rng(14).integers(-2, 3, rows.shape[0] // 2 + 1)
    gap = np.random.default_rng(15).uniform(0, 1, (rows.shape[0] // 2 + 1, cols.shape[1] // 5 + 2))
    for name, b in plan.BRIDGES.items():
        left, right = b.place(-b.long, -b.half), b.place(b.long, -b.half)
        x = cols + X0
        edge = left[1] + (right[1] - left[1]) * (x - left[0]) / (right[0] - left[0])
        down = rows + Y0 - edge
        here = water & (x > left[0]) & (x < right[0])
        m.light[here & (down > -6) & (down < 6)] -= .08
        m.light[here & (down >= 6) & (down < 13) & (rows % 4 < 2)] -= .06
        ripple = shake[rows // 2]
        marks[here & (np.abs(down) < 1.5) & (gap[rows // 2, cols // 5] > .35)] = m.style("water", "#7bb4e0")      # where the water laps at it
        for a, wide, colour in bridges.REFLECTED[name]:
            at = b.place(a)[0]
            streak = here & (np.abs(x + ripple - at) < wide * 5) & (down > 0) & (down < 15) & (gap[rows // 2, (cols + ripple) // 5] > .3 + down / 24)
            marks[streak] = m.style("water", colour)
    m.marks = marks


def squares(k, hoods):
    """The plaza before the hall."""
    for mat, r, h in (("cream", 12.6, .1), ("spokes", 11.8, .14), ("cream", 8.6, .18), ("spokes", 8, .22)):
        k.cyl(mat, 0, back(44), 0, r, h, no_shadow=True)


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
    growing(k, m, hoods)
    terrace(k, hoods, land)
    crossings(k)
    squares(k, hoods)
    shadows(k, json.loads((HERE / "layout.json").read_text()), ground_of("board", hoods["board"]["lanes"]))
    print(len(k.solids), "solids")
    save_flat(paint(k.solids, X1 - X0, Y1 - Y0, -X0, -Y0), HERE / "scenery/ground.png")


if __name__ == "__main__":
    main()
