"""A rough of the classroom city as a small town that grew, in plain shapes, to agree on before the game's map changes.

    python3 game/content/grade4/town/rough.py <picture.png> [<how it grew.png>]

The land comes first: a river, a hill and the country roads that meet at the crossing, where the hall stands on its green. Then
the buildings come one at a time, in the order skills are learned. Each takes the best free place beside a road: near the
buildings it builds on, near its own kind, not far from the hall. When no place is good enough, someone treads a new lane out
from the streets there are. Where neighbors would have to go a long way round, a footpath cuts across, over the river too.

A building's lot is all of the picture that it covers, roof to doorstep, and no lot overlaps another, a street or a path. So
nothing hides a building or anyone out walking.

The finished town is only where things go. What a player sees depends on what they have learned, in whatever order (Shown):
a stretch of road is there once someone who lives there needs it, to reach the hall or a neighbor whose skill theirs builds on,
and gets wider the more use it; a bridge is there once a road in use crosses the river; a green, a pond, a landmark or a
monument's place once the buildings beside it stand; the woods stand wherever nothing has been made yet.
"""
import heapq
import json
import math
import random
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parents[2] / "tools")]
from place_plots import soonest   # noqa: E402
from plan import curve            # noqa: E402

GROUND = {"board": "#4d7a68", "blocks": "#8db4e2", "garden": "#a9d884", "science": "#e4eef2", "art": "#f6efdf", "sharpen": "#ecd9b4",
          "supplies": "#cdc3dc", "measure": "#f8e9a0", "lunch": "#f3bdb4"}
BLOCK = {"board": "#23443c", "blocks": "#3d6db5", "garden": "#54924f", "science": "#368e90", "art": "#b47a8f", "sharpen": "#d57c47",
         "supplies": "#745f99", "measure": "#c99a2e", "lunch": "#c34a48"}
NAMES = {"board": "Blackboard Heights", "blocks": "Blocktown", "garden": "The Window Garden", "science": "The Science Table", "art": "The Art Table",
         "sharpen": "Sharpener Yard", "supplies": "The Supply Shelves", "measure": "Measuring Corner", "lunch": "Lunchbox Row"}
# The first steps of counting, adding and taking away belong with the blocks, of multiplying with the garden, of dividing with the shelves.
MOVED = {**{i: "blocks" for i in ("onto.2", "sumof.1", "gap.2", "padpoint.1", "padcompare.1", "borrow.1")}, "group19.1": "garden", "group52.1": "garden", "hundredths.1": "measure", "marks.1": "measure"}
# Buildings that are something, not a box: they stand alone with open ground on both sides.
ALONE = set("symmetric.1 trianglebysides.1 trianglebyangles.1 mirror.1 missingangle.1 flip.2 climb.2 take.1 borrow.1 round.1 pastpoint.1 apart.2 value.1 whole.1 gone.1 undo.3 grow.2 perimeter.1 "
            "repeating.1 timeswhat.1 multiply.1 tomixed.1 toimproper.1 addmixed.1 settle.1 howmany.1 tosmaller.1 todecimal.1 test.7 test.3 pair.3 run.1 testsix.1 prime.2 lowest.2 nosmall.1 lcm.1 bring.2 bring.1 cut.1".split())
BY_WATER = {"trianglebyangles.1": (480, 470), "mirror.1": (330, 640), "test.7": (230, -560)}      # the boat, the crab and the octopus, and where on the river they would like to be
CARDS = {"foursides.1": 5, "trianglebysides.1": 3, "anglekind.1": 3, "missingangle.1": 3}      # shape cards: signposts and clipped hedges beside the building
OPEN = {"square": (108, 62), "green": (96, 60), "mark": (38, 46), "pond": (124, 66)}

# The land. The hall is at 0, 0; its front is 40 below.
X0, Y0, X1, Y1, G = -1560, -1240, 1560, 1260, 5
RIVER = curve((760, -1330), (640, -1080), (420, -930), (330, -730), (470, -540), (540, -340), (360, -180), (262, 20), (330, 230), (560, 350), (650, 540), (500, 740), (270, 850), (170, 1040), (250, 1330))
WET = 25
ROADS = [       # the old country roads, oldest first
    curve((-1600, -190), (-1180, -40), (-900, -110), (-610, 60), (-330, 40), (-150, 112), (20, 92), (150, 76), (268, 70), (400, 96), (610, 20), (860, 70), (1120, -40), (1600, -150)),
    curve((-120, 104), (-196, -60), (-130, -260), (-226, -470), (-120, -720), (-250, -950), (-200, -1300)),
    curve((60, 88), (130, 260), (30, 450), (110, 640), (-60, 840), (-20, 1300)),
    curve((610, 20), (700, -210), (690, -450), (830, -660), (740, -900), (900, -1300)),
    curve((500, 62), (690, 210), (900, 330), (850, 560), (1010, 760), (960, 1300)),
    curve((-610, 60), (-720, 240), (-640, 450), (-790, 680), (-700, 900), (-900, 1300)),
    curve((-900, -110), (-800, -290), (-900, -470), (-760, -660), (-840, -860), (-1100, -1300)),
]
# The later ways over the river: after how many arrivals each is made, and its line.
CROSSINGS = [
    (14, curve((90, 330), (210, 268), (345, 226), (520, 180), (668, 190))),
    (26, curve((-190, -790), (20, -850), (200, -800), (350, -790), (560, -730), (790, -700))),
    (40, curve((40, 800), (190, 760), (400, 795), (640, 790), (850, 700), (985, 730))),
    (52, curve((-150, -300), (60, -380), (270, -420), (505, -430), (690, -400))),
]
MAIN, LANE, PATH = 11, 8, 5     # half as wide as each
# Where the first building of each kind would settle, and why.
SEEDS = {"blocks": (-330, 40), "garden": (-600, 480), "board": (-800, -430), "science": (-60, -500), "art": (120, 520), "supplies": (770, -480),
         "measure": (480, 40), "lunch": (880, 150), "sharpen": (900, 660)}
HILL = (-800, -560)


def seen(i, width):
    """The building's outline with all its upgrades: a mask, cut to what shows."""
    folder = HERE / "buildings" / i.replace(":", "-")
    if not (folder / "building.png").exists():
        n = 17
        for c in i:
            n = (n * 31 + ord(c)) % 360
        im = Image.open(HERE.parents[1] / f"town-defaults/stopgap/house-{width}-{n % 3}.png").convert("RGBA")
    else:
        im = Image.open(folder / "building.png").convert("RGBA")
        ups = json.loads((folder / "building.json").read_text())["upgrades"] if (folder / "building.json").exists() else []
        for u in ups:
            if (folder / f"{u['id']}.png").exists():
                im.alpha_composite(Image.open(folder / f"{u['id']}.png").convert("RGBA"))
    # its pieces, without the crumbs of its shadow
    left, on, pieces = {(int(x), int(y)) for y, x in np.argwhere(np.array(im)[..., 3] > 128)}, np.zeros((im.height, im.width), bool), []
    while left:
        piece = [left.pop()]
        for x, y in piece:
            near = {(x + a, y + b) for a in (-1, 0, 1) for b in (-1, 0, 1)} & left
            left -= near
            piece += near
        pieces.append(piece)
    for piece in pieces:
        if len(piece) > 90 or piece is max(pieces, key=len):
            for x, y in piece:
                on[y, x] = True
    a = Image.fromarray((on * 255).astype("uint8"))
    return a.crop(a.getbbox())


def side(x, y):
    """Which side of the river it is on: along the line east from it, the river is crossed or it is not."""
    n = int(np.argmin(np.hypot(RIVER[:, 0] - x, RIVER[:, 1] - y)))
    a, b = RIVER[max(0, n - 2)], RIVER[min(len(RIVER) - 1, n + 2)]
    return (b[0] - a[0]) * (y - a[1]) - (b[1] - a[1]) * (x - a[0]) > 0


class Town:
    """What stands and what is trodden, on a raster of G units."""

    def __init__(self, seed):
        self.pick = random.Random(seed)
        w, h = (X1 - X0) // G, (Y1 - Y0) // G
        self.full, self.wet, self.road, self.kept = (np.zeros((h, w), bool) for _ in range(4))
        self.roads, self.lots, self.bridges = [], [], []
        self.gx, self.gy = np.meshgrid(np.arange(w) * G + X0, np.arange(h) * G + Y0)
        for x, y in RIVER:
            self.disc(self.wet, x, y, WET + 6)
        for r in ROADS:
            self.tread(r, MAIN)
        for _, line in CROSSINGS:       # a track to the water before it has its bridge, which nobody builds on
            for x, y in line:
                self.disc(self.kept, x, y, MAIN + 6)
        self.block(-160, -140, 160, 74)          # the hall and its green
        self.fields = []

    def cell(self, x, y):
        return int((x - X0) // G), int((y - Y0) // G)

    def disc(self, on, x, y, r):
        a, b = self.cell(x, y)
        n = int(r // G) + 1
        i, j = max(0, a - n), max(0, b - n)
        part = np.s_[j:b + n + 1, i:a + n + 1]
        on[part] |= (self.gx[part] + G / 2 - x) ** 2 + (self.gy[part] + G / 2 - y) ** 2 <= r * r

    def box(self, x0, y0, x1, y1):
        a, b = self.cell(x0, y0)
        c, d = self.cell(x1 - .01, y1 - .01)
        return np.s_[max(0, b):d + 1, max(0, a):c + 1]

    def free(self, x0, y0, x1, y1):
        if x0 < X0 + 60 or y0 < Y0 + 60 or x1 > X1 - 60 or y1 > Y1 - 60:
            return False
        s = self.box(x0, y0, x1, y1)
        return not (self.full[s].any() or self.wet[s].any() or self.road[s].any() or self.kept[s].any())

    def block(self, x0, y0, x1, y1):
        self.full[self.box(x0, y0, x1, y1)] = True

    def tread(self, line, half):
        line = [(float(x), float(y)) for x, y in line]
        dense = []
        for (a, b), (c, d) in zip(line, line[1:]):
            n = max(1, round(math.hypot(c - a, d - b) / 5))
            dense += [(a + (c - a) * t / n, b + (d - b) * t / n) for t in range(n)]
        for x, y in dense:
            self.disc(self.road, x, y, half + 2)
        self.roads.append((dense + [line[-1]], half, len(self.lots)))

    def untread(self):
        """Takes back the last road."""
        self.roads.pop()
        self.road[:] = False
        for line, half, _ in self.roads:
            for x, y in line:
                self.disc(self.road, x, y, half + 2)

    def trim(self):
        """Lets the grass have the ends of lanes that lead nowhere."""
        for n, (line, half, born) in enumerate(self.roads):
            if half != LANE:
                continue
            ends = [p for m, (l, k, _) in enumerate(self.roads) if m != n for p in ((l[0], l[-1]) if k != LANE or m > n else (l[0], l[-1]))]
            used = [i for i, p in enumerate(line) if any(abs(p[0] - e[0]) < 26 and abs(p[1] - e[1]) < 26 for e in ends)]
            tip = line[-1]
            meets = any(math.dist(tip, q) < k + 16 for m, (l, k, _) in enumerate(self.roads) if m != n for q in l[::2])
            if not meets:
                self.roads[n] = (line[:max(used, default=0) + 6], half, born)
        for n, (line, half, born) in enumerate(self.roads):      # a doorstep path just past a lane's end goes on to it
            if half < PATH:
                tip = line[-1]
                near = min((q for l, k, _ in self.roads if k >= PATH for q in l), key=lambda q: math.dist(q, tip))
                if 14 < math.dist(near, tip) < 45:
                    self.roads[n] = (line + [(tip[0] + (near[0] - tip[0]) * k / 9, tip[1] + (near[1] - tip[1]) * k / 9) for k in range(1, 10)], half, born)

    def sites(self, w, h, near, reach, roads=None):
        """Free places for a lot beside the roads: (middle, foot, where its path meets the road)."""
        for line, half, _ in roads or self.roads:
            if half <= PATH:
                continue
            for x, y in line[self.pick.randrange(4)::4]:
                if abs(x - near[0]) > reach + 150 or abs(y - near[1]) > reach + 150:
                    continue
                back = half + self.pick.choice((5, 9, 14, 22, 34))
                shift = self.pick.uniform(-.3, .3) * w
                if self.free(x + shift - w / 2, y - back - h, x + shift + w / 2, y - back):
                    yield x + shift, y - back, (x + shift, y)
                for side in (-1, 1):
                    m, foot = x + side * (back + w / 2), y - 6 - self.pick.uniform(0, 8)
                    if self.free(m - w / 2, foot - h, m + w / 2, foot) and self.free(m - 4, foot, m + 4, foot + 12):
                        yield m, foot, (x, y)

    def lane(self, near, reach, w=112, h=112):
        """Treads the lane that opens the most new places near there."""
        starts = [(x, y, line, i) for line, half, _ in self.roads if half > PATH for i, (x, y) in enumerate(line) if i % 6 == 0 and math.hypot(x - near[0], y - near[1]) < reach and side(x, y) == side(*near)]
        best = None
        for _ in range(150 if starts else 0):
            x, y, line, i = self.pick.choice(starts)
            p, q = line[max(0, i - 3)], line[min(len(line) - 1, i + 3)]
            head = math.atan2(q[1] - p[1], q[0] - p[0]) + self.pick.choice((-1, 1)) * self.pick.uniform(.9, 2.2)
            bend, far, way, met = self.pick.uniform(-.05, .05), self.pick.uniform(170, 460), [(x, y)], False
            for step in range(int(far / 10)):
                bend = max(-.09, min(.09, bend + self.pick.uniform(-.035, .035)))
                head += bend
                x, y = x + 10 * math.cos(head), y + 10 * math.sin(head)
                if not (X0 + 160 < x < X1 - 160 and Y0 + 160 < y < Y1 - 160):
                    break
                s = self.box(x - LANE - 6, y - LANE - 6, x + LANE + 6, y + LANE + 6)
                if self.full[s].any() or self.wet[s].any():
                    break
                way.append((x, y))
                if step > 3 and self.road[s].any():
                    met = True
                    break
            if len(way) < 14:
                continue
            close = sum(self.road[self.box(a - 62, b - 62, a + 62, b + 62)].any() for a, b in way[8:-6 if met else None]) / len(way)
            room = 0
            for a, b in way[4::9]:
                room += self.free(a - w / 2, b - 14 - h, a + w / 2, b - 14)
                room += self.free(a + 14, b - 8 - h, a + 14 + w, b - 8) + self.free(a - 14 - w, b - 8 - h, a - 14, b - 8)
            off = math.hypot(way[-1][0] - near[0], way[-1][1] - near[1])
            if not room:
                continue
            worth = min(room, 9) * 14 - close * 130 - off * .2 + met * 45
            if best is None or worth > best[0]:
                best = worth, way
        if best is None:
            return False
        self.tread(best[1], LANE)
        return True

    def way(self, a, b, wade=9):
        """The easiest way on foot between two points: roads are easy, the river is not, lots can't be crossed."""
        lo = min(a[0], b[0]) - 170, min(a[1], b[1]) - 170
        hi = max(a[0], b[0]) + 170, max(a[1], b[1]) + 170
        s, t = self.cell(*a), self.cell(*b)
        lo, hi = self.cell(max(X0, lo[0]), max(Y0, lo[1])), self.cell(min(X1 - G, hi[0]), min(Y1 - G, hi[1]))
        cost, back, queue = {s: 0}, {}, [(0, s)]
        while queue:
            c, p = heapq.heappop(queue)
            if p == t:
                break
            if c > cost[p]:
                continue
            for i in (-1, 0, 1):
                for j in (-1, 0, 1):
                    q = p[0] + i, p[1] + j
                    if (i or j) and lo[0] <= q[0] < hi[0] and lo[1] <= q[1] < hi[1]:
                        if self.full[max(0, q[1] - 1):q[1] + 2, max(0, q[0] - 1):q[0] + 2].any() and not self.road[q[1], q[0]] and q != t:
                            continue
                        e = c + math.hypot(i, j) * (wade if self.wet[q[1], q[0]] and not self.road[q[1], q[0]] else .55 if self.road[q[1], q[0]] else 1)
                        if e < cost.get(q, 1e9):
                            cost[q], back[q] = e, p
                            heapq.heappush(queue, (e, q))
        if t not in cost:
            return None
        out = [t]
        while out[-1] != s:
            out.append(back[out[-1]])
        return out[::-1]

    def short_cut(self, a, b):
        """A footpath over open ground, where the way between two buildings leaves the roads."""
        cells = self.way(a, b, 9 if len(self.bridges) < 0 else 1e6)
        if not cells:
            return
        run = []
        for c in [*cells, None]:
            if c and not self.road[c[1], c[0]]:
                run.append((c[0] * G + X0 + G / 2, c[1] * G + Y0 + G / 2))
                continue
            if len(run) > 9:
                wets = [p for p in run if self.wet[self.cell(*p)[::-1]]]
                if wets:
                    self.bridges.append(wets[len(wets) // 2])
                k = 7
                soft = [(sum(q[0] for q in run[max(0, i - k):i + k + 1]) / len(run[max(0, i - k):i + k + 1]), sum(q[1] for q in run[max(0, i - k):i + k + 1]) / len(run[max(0, i - k):i + k + 1])) for i in range(len(run))]
                safe = [q if not self.full[self.box(q[0] - 7, q[1] - 7, q[0] + 7, q[1] + 7)].any() else p for p, q in zip(run, soft)]
                self.tread([run[0], *safe[1:-1], run[-1]], PATH)
            run = []


def grow(nodes, plots, seed=15):
    """The whole town, one arrival after another."""
    town, when = Town(seed), soonest({n["id"]: n for n in nodes})
    pick, at = town.pick, {}
    after = {}
    for n in nodes:
        for p in n["prereqs"]:
            after.setdefault(p, []).append(n["id"])
    # the orchards are fields older than most of the town: one on the hill's sunny foot, one beyond the garden
    for name, x, y in (("Sums orchard", -1120, 330), ("Products orchard", -1180, 880)):
        town.fields.append((name, x, y))
        town.block(x - 185, y - 225, x + 185, y + 175)
        gate = x + 194, y + 20
        end = min(ROADS[5], key=lambda p: math.dist(p, (gate[0] + 200, gate[1] - 20)))
        town.tread(curve(gate, ((gate[0] + end[0]) / 2, (gate[1] + end[1]) / 2 + 24), end), LANE)
    count = {}
    for turn, n in enumerate(sorted(nodes, key=lambda n: (when[n["id"]], n["id"]))):
        i = n["id"]
        for born, line in CROSSINGS:
            if born == turn:
                town.tread(line, MAIN - 1)
        q, mask = MOVED.get(i, plots[i]["neighborhood"]), seen(i, plots[i]["width"])
        signs = 18 * CARDS.get(i, 0)
        own = [t for t in town.lots if t["q"] == q]
        count[q] = count.get(q, 0) + 1
        todo = [{"id": i, "title": n["title"], "kind": "lot", "mask": mask, "signs": signs, "w": mask.width + 14 + (40 if i in ALONE else 0) + signs, "h": mask.height + 14 + (10 if i in ALONE else 0)}]
        extra = {1: "mark", 3: "green", 6: "square", 8: "green"}.get(count[q])
        if extra:
            todo.append({"id": f"{q}/{extra}{count[q]}", "title": "", "kind": extra, "w": OPEN[extra][0], "h": OPEN[extra][1]})
        if i == "climb.2":
            todo.append({"id": "pond", "title": "", "kind": "pond", "w": OPEN["pond"][0], "h": OPEN["pond"][1]})
        for t in todo:
            home = np.mean([(o["x"], o["foot"] - 50) for o in own] + [SEEDS[q]] * 2, 0) if own else np.array(SEEDS[q])
            kin = [at[p] for p in n["prereqs"] if p in at]
            if t["kind"] != "lot":
                kin = [at[i]] if t["kind"] == "pond" else []
            if i in BY_WATER and t["kind"] == "lot":
                home = np.array(BY_WATER[i])
            reach = 150 + 62 * math.sqrt(len(own) + 1) * 1.25
            for attempt in range(60):
                best = None
                if attempt and not town.lane(home, reach, t["w"], t["h"]):
                    reach += 40
                    continue
                for x, foot, door in town.sites(t["w"], t["h"], home, reach, town.roads[-1:] if attempt else None):
                    m = x, foot - t["h"] / 2
                    if side(*m) != side(*SEEDS[q]):
                        continue
                    off = math.dist(m, home)
                    cost = 1.5 * off + .3 * math.hypot(*m) + pick.uniform(0, 70)
                    cost += .45 * sum(min(500, math.dist(m, k)) for k in kin) / max(1, len(kin))
                    if i in BY_WATER and t["kind"] == "lot":
                        cost += 4 * float(np.min(np.hypot(RIVER[:, 0] - x, RIVER[:, 1] - m[1])))
                    if len(own) > 2:       # with its own kind
                        cost += 1.2 * max(0, sum(sorted(math.dist(m, (o["x"], o["foot"] - 50)) for o in own)[:2]) / 2 - 170)
                    for o in town.lots:
                        d = abs(o["x"] - x) + abs(o["foot"] - foot)
                        if d < 300:
                            cost += 45 * (abs(o["foot"] - foot) < 12) + 30 * (abs(o["x"] - x) < 14) + (60 if o["q"] != q and d < 200 else -25 if o["q"] == q and d < 200 else 0)
                    if off < reach and (best is None or cost < best[0]):
                        best = cost, x, foot, door
                if best:
                    break
                if attempt:
                    town.untread()
                    reach += 25
            if not best:
                print("no room for", t["id"])
                continue
            _, x, foot, door = best
            town.block(x - t["w"] / 2, foot - t["h"], x + t["w"] / 2, foot)
            step = (x, foot + 7)
            if t["kind"] == "lot":
                sag = 5 if abs(door[0] - x) > 24 else 0
                path = [(x + (door[0] - x) * k / 8, foot + 7 + (door[1] - foot - 7) * max(0, k / 8 * 2 - 1) ** 2 + sag * math.sin(math.pi * k / 8)) for k in range(9)]
                town.tread(path, 3)
                at[i] = (x, foot - 50)
            town.lots.append({**t, "q": q, "x": x, "foot": foot, "turn": turn, "door": step})
        # neighbors tread the short way between their doors
        me = town.lots[-1] if town.lots[-1]["kind"] == "lot" else next(t for t in reversed(town.lots) if t["kind"] == "lot")
        for p in n["prereqs"]:
            o = next((t for t in town.lots if t["id"] == p), None)
            if o and math.dist(o["door"], me["door"]) < 330:
                town.short_cut(me["door"], o["door"])
    return town


def check(town):
    """The rule, tested on every lot."""
    lots = town.lots
    for n, a in enumerate(lots):
        for b in lots[n + 1:]:
            if abs(a["x"] - b["x"]) < (a["w"] + b["w"]) / 2 - G and min(a["foot"], b["foot"]) - max(a["foot"] - a["h"], b["foot"] - b["h"]) > G:
                print("lots overlap:", a["id"], b["id"])
        s = town.box(a["x"] - a["w"] / 2 + G, a["foot"] - a["h"] + G, a["x"] + a["w"] / 2 - G, a["foot"] - G)
        if town.road[s].any() or town.wet[s].any():
            print("something under", a["id"], int(town.road[s].sum()), int(town.wet[s].sum()))


class Shown:
    """What there is to see for a player who has learned certain skills. The order they learned them in makes no difference."""

    def __init__(self, town, nodes):
        self.town = town
        self.points, near, grid = [], [], {}
        first = []
        for line, half, _ in town.roads:
            first.append(len(self.points))
            for k, p in enumerate(line):
                self.points.append(p)
                near.append([])
                if k:
                    self.tie(near, len(self.points) - 2, len(self.points) - 1)
        for i, (x, y) in enumerate(self.points):
            grid.setdefault((int(x // 26), int(y // 26)), []).append(i)
        self.road = np.repeat(np.arange(len(town.roads)), [len(l) for l, _, _ in town.roads])
        def around(i, far):
            x, y = self.points[i]
            return [j for a in (-1, 0, 1) for b in (-1, 0, 1) for j in grid.get((int(x // 26) + a, int(y // 26) + b), []) if self.road[j] != self.road[i] and math.dist(self.points[j], (x, y)) < far]
        for i in range(len(self.points)):       # where roads meet: at the end of one, or where they cross
            n = self.road[i]
            tip = i in (first[n], first[n] + len(town.roads[n][0]) - 1)
            for j in around(i, 26 if tip else 5):
                self.tie(near, i, j)
        self.near = near
        doors = {t["id"]: min(range(len(self.points)), key=lambda i: math.dist(self.points[i], t["door"])) for t in town.lots if t["kind"] == "lot"}
        hall = min(range(len(self.points)), key=lambda i: math.dist(self.points[i], (20, 92)))
        self.ways = []        # (the skills it takes, the points of the way)
        back = self.spread(hall)
        for i, d in doors.items():
            if d != hall and d not in back:
                print("no way to", i)
            self.ways.append(({i}, self.trace(back, d)))
        for n in nodes:
            if n["prereqs"]:
                back = self.spread(doors[n["id"]])
                self.ways += [({n["id"], p}, self.trace(back, doors[p])) for p in n["prereqs"]]
        homes = [t for t in town.lots if t["kind"] == "lot"]
        back = self.spread(hall)
        for (_, x, y), skill in zip(town.fields, ("sumof.1", "group52.1")):       # to each orchard's gate
            self.ways.append(({skill}, self.trace(back, min(range(len(self.points)), key=lambda i: math.dist(self.points[i], (x + 194, y + 20))))))
        for n, (line, _, _) in enumerate(town.roads):       # straight over the river, for those who live by it on both sides
            mid = next((p for p in line if np.min(np.hypot(RIVER[:, 0] - p[0], RIVER[:, 1] - p[1])) < 5), None)
            if mid:
                homes.sort(key=lambda t: math.dist((t["x"], t["foot"]), mid))
                need = {t["id"] for bank in (True, False) for t in [t for t in homes if side(t["x"], t["foot"]) == bank][:3]}
                self.ways.append((need, list(range(first[n], first[n] + len(line)))))
        self.after = {}
        for t in town.lots:
            if t["kind"] != "lot":
                own = [o for o in homes if t["kind"] not in ("mark",) or o["q"] == t["q"]]
                own.sort(key=lambda o: math.dist((o["x"], o["foot"]), (t["x"], t["foot"])))
                self.after[t["id"]] = {o["id"] for o in own[:1 if t["kind"] == "mark" else 2 if t["kind"] == "pond" else 3]}

    def tie(self, near, i, j):
        d = math.dist(self.points[i], self.points[j]) + .01
        near[i].append((j, d))
        near[j].append((i, d))

    def spread(self, start):
        far, back, queue = {start: 0}, {}, [(0, start)]
        while queue:
            d, i = heapq.heappop(queue)
            if d == far[i]:
                for j, e in self.near[i]:
                    if d + e < far.get(j, 1e9):
                        far[j], back[j] = d + e, i
                        heapq.heappush(queue, (d + e, j))
        return back

    @staticmethod
    def trace(back, i):
        out = [i]
        while out[-1] in back:
            out.append(back[out[-1]])
        return out

    def after_learning(self, known):
        """The lots there are, how much each point of the roads is used, and the points of the one old track there always is."""
        use = np.zeros(len(self.points), int)
        for need, way in self.ways:
            if need <= known:
                use[way] += 1
        old = self.road == 0
        self.joins = [(a, b) for need, way in self.ways if need <= known for a, b in zip(way, way[1:]) if self.road[a] != self.road[b]]
        lots = [t for t in self.town.lots if (t["id"] in known if t["kind"] == "lot" else self.after[t["id"]] <= known)]
        # a country road goes on out of the town once enough people use it
        for n in range(1, len(ROADS)):
            on = np.flatnonzero(self.road == n)
            busy = np.flatnonzero(use[on] >= 9)
            if len(busy):
                use[on[busy[0]:]] = np.maximum(use[on[busy[0]:]], 1)
        return lots, use, old


def joined(town):
    """Whether everyone can walk from their door to the hall's along what is trodden."""
    seen_, queue = np.zeros_like(town.road), [town.cell(20, 92)]
    while queue:
        i, j = queue.pop()
        if 0 <= j < seen_.shape[0] and 0 <= i < seen_.shape[1] and town.road[j, i] and not seen_[j, i]:
            seen_[j, i] = True
            queue += [(i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)]
    for t in town.lots:
        if t["kind"] == "lot" and not seen_[town.cell(*t["door"])[::-1]]:
            print("no way to", t["id"])


def hexed(c):
    return np.array([int(c[k:k + 2], 16) for k in (1, 3, 5)], float)


def picture(town, shown, known, names=True):
    """The town of a player who has learned these."""
    lots, use, old = shown.after_learning(known)
    pick = np.random.default_rng(4)
    # each kind's ground lies around what it has built, wearing off into the grass
    x, y = town.gx + G / 2, town.gy + G / 2
    wob = sum(a * np.sin(x / b + c) * np.cos(y / d + e) for a, b, c, d, e in ((16, 61, 1, 47, 2), (10, 23, 4, 31, 0), (6, 11, 2, 13, 5)))
    near, whose = np.full(x.shape, 1e9), np.zeros(x.shape, int)
    hoods = list(GROUND)
    for t in lots:
        d = np.hypot(np.maximum(0, np.abs(x - t["x"]) - t["w"] / 2 + 20), np.maximum(0, np.abs(y - t["foot"] + t["h"] / 2) - t["h"] / 2 + 20)) + wob
        won = d < near
        near[won], whose[won] = d[won], hoods.index(t["q"])
    ground = np.empty((*x.shape, 3))
    ground[:] = hexed("#98ca6c")
    ground += (wob / 5)[..., None]
    hill = np.hypot((x - HILL[0]) / 1.25, y - HILL[1]) + wob
    for r in (430, 370):
        ground[(hill < r)] += 7
    for k, q in enumerate(hoods):
        ground[(near < 62) & (whose == k)] = hexed(GROUND[q])
    im = Image.fromarray(np.clip(ground, 0, 255).astype("uint8")).resize((X1 - X0, Y1 - Y0), Image.NEAREST)
    d = ImageDraw.Draw(im)
    small, mid, big = (ImageFont.load_default(s) for s in (11, 15, 27))
    o = lambda a, b: (a - X0, b - Y0)
    for colour, r in (("#f3e7c6", WET + 6), ("#5a9bd0", WET)):
        for a, b in RIVER:
            d.ellipse([*o(a - r, b - r), *o(a + r, b + r)], fill=colour)
    d.ellipse([*o(-170, -110), *o(170, 130)], fill="#8cc55f")
    # a track where few go, a lane where more do, a paved street where many do
    most = np.array([h for _, h, _ in town.roads])[shown.road]
    wide = np.where(use == 0, 0, np.minimum(most, np.where(use < 3, 5, np.where(use < 8, 8, 11))))
    wide = np.where(old, np.maximum(wide, 5), wide)
    trodden = np.zeros_like(town.road)
    dots = list(zip(shown.points, wide, use))
    for a, b in set(shown.joins):       # from the end of one road on to the next
        (x0, y0), (x1, y1) = shown.points[a], shown.points[b]
        dots += [((x0 + (x1 - x0) * k / 6, y0 + (y1 - y0) * k / 6), min(wide[a], wide[b]), min(use[a], use[b])) for k in range(7)]
    for edge in (2, 0):
        for (a, b), w, n in dots:
            if w:
                e = w + edge
                d.ellipse([*o(a - e, b - e), *o(a + e, b + e)], fill=("#c9a467" if n >= 3 else "#b3a35c") if edge else "#e4c48f" if n >= 3 else "#d0bb74")
                if edge:
                    town.disc(trodden, a, b, w + 3)
    spans = []
    for (a, b), w, n in zip(shown.points, wide, use):
        if w and np.min(np.hypot(RIVER[:, 0] - a, RIVER[:, 1] - b)) < 5 and all(math.dist((a, b), q) > 60 for q in spans):
            spans.append((a, b))
            if n < 3:       # stepping stones, until enough people cross
                for k in range(-2, 3):
                    d.ellipse([*o(a + k * 12 - 5, b - 4), *o(a + k * 12 + 5, b + 4)], fill="#d9d3c4", outline="#6b7d88")
            else:
                d.rounded_rectangle([*o(a - 38, b - 13), *o(a + 38, b + 13)], 5, fill="#b98555", outline="#6e4a30", width=3)
    d.rounded_rectangle([*o(-68, -72), *o(68, 44)], 5, fill="#b98555", outline="#6e4a30", width=3)
    d.text(o(0, -14), "The hall", fill="white", font=mid, anchor="mm")
    taken = town.wet | trodden
    for t in lots:
        taken[town.box(t["x"] - t["w"] / 2, t["foot"] - t["h"], t["x"] + t["w"] / 2, t["foot"])] = True
    fields = [f for f, skill in zip(town.fields, ("sumof.1", "group52.1")) if skill in known]
    taken[town.box(-160, -120, 160, 120)] = True
    for _, a, b in fields:
        taken[town.box(a - 185, b - 190, a + 185, b + 175)] = True
    for n in range(2600):        # woods and trees where nobody has built
        a, b = pick.uniform(X0 + 20, X1 - 20), pick.uniform(Y0 + 20, Y1 - 20)
        i, j = town.cell(a, b)
        if near[j, i] > 80 and math.sin(a / 210 + 1) + math.cos(b / 180) + .7 * math.sin((a + b) / 95) > pick.uniform(-.6, 2.2) and not taken[max(0, j - 4):j + 5, max(0, i - 4):i + 5].any():
            d.ellipse([*o(a - 14, b - 15), *o(a + 14, b + 12)], fill="#5aa552", outline="#2f6a3a")
    for name, a, b in fields:
        planted = 2 + (len(known) - 12) // 5       # in the game a tree is planted with each fact learned; here, about as fast as skills
        d.ellipse([*o(a - 178, b - 182), *o(a + 178, b + 172)], fill="#b5dd87", outline="#8a9a4c", width=2)
        for row in range(2, 10):        # the twos row is the outermost and longest, the nines a single tree
            r = 34 + (9 - row) * 36
            for c in range(row, 10 if row < planted + 1 else row):
                turned = math.radians(-90) + (c - (row + 9) / 2) * min(.62, 33 / r)
                cx, cy = o(a + r * math.cos(turned) * 1.0, b + 150 + r * math.sin(turned) * 1.0)
                d.ellipse([cx - 13, cy - 15, cx + 13, cy + 10], fill="#4f9a4a", outline="#2f6a3a")
                for u, v in ((-6, -5), (4, -3), (-1, 3)):
                    d.ellipse([cx + u - 2, cy + v - 2, cx + u + 3, cy + v + 3], fill="#e2483d" if name[0] == "S" else "#ffb02e")
        d.text(o(a, b - 196), name, fill="#26472a", font=big, anchor="mm", stroke_width=3, stroke_fill="#f3f9e6")
    for t in lots:
        a, b, w, h = t["x"], t["foot"], t["w"], t["h"]
        if t["kind"] == "lot":
            m, colour = t["mask"], BLOCK[t["q"]]
            c, e = o(a - (t["signs"] + m.width) / 2, b - 6 - m.height)
            im.paste(Image.new("RGB", m.size, colour), (round(c), round(e)), m)
            if names:
                lines = [""]
                for word in t["title"].split():
                    if d.textlength(f"{lines[-1]} {word}", font=small) > m.width - 8 and lines[-1]:
                        lines.append("")
                    lines[-1] = f"{lines[-1]} {word}".strip()
                d.multiline_text((c + m.width / 2, e + m.height * .62), "\n".join(lines), fill="white", font=small, anchor="mm", align="center", spacing=1, stroke_width=1, stroke_fill=colour)
            for n in range(CARDS.get(t["id"], 0)):
                u, v = o(a + w / 2 - t["signs"] + 3 + n * 17, b - 6)
                d.rectangle([u + 5, v - 14, u + 7, v], fill="#7a5236")
                d.rectangle([u, v - 24, u + 13, v - 13], fill="#fffdf4", outline="#7a5236")
        elif t["kind"] == "mark":
            d.polygon([o(a, b - h), o(a + w / 2 - 8, b - 4), o(a - w / 2 + 8, b - 4)], fill="#ffcf4d", outline="#8a6a1c")
        else:
            fill, line = {"green": ("#93cf66", "#6fae4c"), "square": ("#fbf6e8", "#c9a467"), "pond": ("#5a9bd0", "#f3e7c6")}[t["kind"]]
            k = [(a + w / 2 * math.cos(z) * (1 + .07 * math.sin(3 * z + a)), b - h / 2 + h / 2 * math.sin(z) * (1 + .07 * math.cos(2 * z + b))) for z in np.linspace(0, 2 * math.pi, 40)]
            d.polygon([o(*p) for p in k], fill=fill, outline=line)
    # milestones, on the old roads out from the hall, once lengths and weights are being learned
    stones = 0
    for r, n in ((0, 7), (1, 3), (2, 3), (3, 3), (4, 3)) if known & {"tosmaller.1", "tolarger.1", "joinunits.1"} else ():
        on = [p for p, w, k in zip(shown.points, wide, shown.road) if k == r and w and 170 < math.hypot(*p) < 1000]
        for k in range(n if on else 0):
            a, b = on[int((k + .5) * len(on) / n)]
            stones += 1
            d.rounded_rectangle([*o(a + 8, b - 13), *o(a + 18, b + 2)], 4, fill="#ffffff", outline="#4d4536")
    if names:
        for q in GROUND:
            own = [t for t in lots if t["q"] == q]
            if own:
                c = np.median([(t["x"], t["foot"]) for t in own], 0)
                own = [t for t in own if abs(t["x"] - c[0]) < 230 and abs(t["foot"] - c[1]) < 420]
                t = min(own, key=lambda t: t["foot"] - t["h"])
                p = o(t["x"], t["foot"] - t["h"] - 24)
                d.text(p, NAMES[q], fill=BLOCK[q], font=big, anchor="mm", stroke_width=4, stroke_fill="#fffdf4")
    print("lots", sum(t["kind"] == "lot" for t in lots), "bridges", len(spans), "milestones", stones)
    return im


def another_order(nodes, seed=3):
    """A player who follows one thing as deep as it goes before starting another."""
    pick, waiting, out = random.Random(seed), {n["id"]: n for n in nodes}, []
    while waiting:
        can = [i for i, n in waiting.items() if all(p in out for p in n["prereqs"])]
        deep = {i: max([out.index(p) for p in waiting[i]["prereqs"]], default=-1) for i in can}
        out.append(max(can, key=lambda i: (deep[i], pick.random())))
        waiting.pop(out[-1])
    return out


def main(out, story=None):
    layout = json.loads((HERE / "layout.json").read_text())
    nodes = json.loads((HERE.parents[3] / "content/grade4/dag.json").read_text())["nodes"]
    town = grow(nodes, layout["plots"])
    town.trim()
    town.road[:] = False
    for line, half, _ in town.roads:
        for x, y in line:
            town.disc(town.road, x, y, half + 2)
    check(town)
    joined(town)
    shown = Shown(town, nodes)
    usual, other = [t["id"] for t in town.lots if t["kind"] == "lot"], another_order(nodes)
    picture(town, shown, set(usual)).save(out)
    if story:
        parts = [("The first day", usual, 0), ("12 skills", usual, 12), ("40 skills", usual, 40), ("75 skills", usual, 75), ("All 119 skills", usual, 119), ("40 skills, learned in another order", other, 40)]
        w, h = (X1 - X0) // 3, (Y1 - Y0) // 3
        sheet = Image.new("RGB", (w * 2 + 10, h * 3 + 20), "white")
        for k, (name, order, n) in enumerate(parts):
            part = picture(town, shown, set(order[:n]), False).resize((w, h), Image.LANCZOS)
            ImageDraw.Draw(part).text((16, 12), name, fill="#26472a", font=ImageFont.load_default(30), stroke_width=4, stroke_fill="#fffdf4")
            sheet.paste(part, (k % 2 * (w + 10), k // 2 * (h + 10)))
        sheet.save(story)


if __name__ == "__main__":
    main(*sys.argv[1:])
