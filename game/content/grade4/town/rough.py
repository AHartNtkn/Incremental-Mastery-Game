"""A rough of a roomier classroom city, in plain shapes, to agree on before plan.py and the game's map change.

    python3 game/content/grade4/town/rough.py <picture.png>

Its one rule: a building's lot is all of the picture that the building covers, roof to doorstep. Lots never overlap one
another, a street or a path, so nothing that stands can hide a building or anyone out walking. The town is seen from the
front, so a lot is as deep as its building is tall. Everything is measured off the art there is: how wide and how tall each
building is with all its upgrades. Skills are put in the order that keeps each near the ones it builds on.
"""
import json
import math
import random
import sys
import zlib
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
STREET, ALLEY, SIDE, BACK, FRONT = 20, 16, 7, 8, 8      # a street, a way through between lots, and the room beside, behind and before a lot's building
SWAY = 7                                                # how far a street bends up and down

GROUND = {"board": "#4d7a68", "blocks": "#8db4e2", "garden": "#a9d884", "science": "#e4eef2", "art": "#f6efdf", "sharpen": "#ecd9b4",
          "supplies": "#cdc3dc", "measure": "#f8e9a0", "lunch": "#f3bdb4"}
BLOCK = {"board": "#23443c", "blocks": "#3d6db5", "garden": "#54924f", "science": "#368e90", "art": "#b47a8f", "sharpen": "#d57c47",
         "supplies": "#745f99", "measure": "#c99a2e", "lunch": "#c34a48"}
NAMES = {"board": "Blackboard Heights", "blocks": "Blocktown", "garden": "The Window Garden", "science": "The Science Table", "art": "The Art Table",
         "sharpen": "Sharpener Yard", "supplies": "The Supply Shelves", "measure": "Measuring Corner", "lunch": "Lunchbox Row"}
# How many rows of lots each has, top to bottom in its column.
COLUMNS = {"west": {"board": 3, "blocks": 5, "garden": 3}, "middle": {"science": 5, "park": 0, "art": 4}, "east": {"supplies": 3, "measure": 2, "lunch": 4, "sharpen": 3}}
ACROSS = {"west": (-1070, -268), "middle": (-234, 370), "east": (478, 1240)}       # left and right of each column's lots, before its sides bend

# The first steps of counting, adding and taking away belong with the blocks, of multiplying with the garden, of dividing with the shelves.
MOVED = {**{i: "blocks" for i in ("onto.2", "onto.3", "sumof.1", "gap.2", "toten.2", "way.1", "way.2", "missing.1")}, "group19.1": "garden", "group52.1": "garden", "group33.1": "supplies"}
# Buildings that are something, not a box: they stand alone with open ground on both sides.
ALONE = set("symmetric.1 trianglebysides.1 trianglebyangles.1 mirror.1 missingangle.1 flip.2 climb.2 take.1 missing.1 round.1 judged.1 apart.2 value.1 whole.1 gone.1 undo.3 grow.2 perimeter.1 "
            "repeating.1 trend.2 multiply.1 lend.2 toimproper.1 addmixed.1 settle.1 howmany.1 tosmaller.1 todecimal.1 test.7 test.3 pair.3 run.1 multiple.1 prime.2 lowest.2 cancel.2 lcm.1 bring.2 bring.1 cut.1".split())
BY_WATER = {"trianglebyangles.1", "mirror.1", "test.7"}         # the boat, the crab and the octopus: at the river's end of their row
BY_ORCHARD = {"sumof.1", "group52.1"}                           # whose cards are the trees: at the west end
CARDS = {"foursides.1": 5, "trianglebysides.1": 3, "anglekind.1": 3, "missingangle.1": 3}      # shape cards: signposts and clipped hedges beside the building
OPEN = {"square": (108, 62), "green": (92, 56), "mark": (38, 46), "pond": (120, 60)}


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


def things(nodes, plots):
    """What each neighborhood has to find room for: {neighborhood: [thing]}; w and h are the lot's, h from its back to its street."""
    out = {q: [] for q in GROUND}
    for n in nodes:
        i, p = n["id"], plots[n["id"]]
        q, mask = MOVED.get(i, p["neighborhood"]), seen(i, p["width"])
        signs = 18 * CARDS.get(i, 0)
        out[q].append({"id": i, "title": n["title"], "kind": "lot", "mask": mask, "signs": signs, "w": mask.width + 2 * SIDE + (36 if i in ALONE else 0) + signs, "h": mask.height + BACK + FRONT})
    for q, all_ in out.items():
        for kind in ("square", "green", "green", "mark"):
            all_.append({"id": f"{q}/{kind}{len(all_)}", "kind": kind, "w": OPEN[kind][0], "h": OPEN[kind][1]})
    out["blocks"].append({"id": "blocks/pond", "kind": "pond", "w": OPEN["pond"][0], "h": OPEN["pond"][1]})
    return out


def arrange(all_, links, tries):
    """The rows of every neighborhood, by trying swaps: near what they build on, no row too long, tall buildings together."""
    pick = random.Random(5)
    rows, column = {}, {}
    for c, hoods in COLUMNS.items():
        for q, n in hoods.items():
            if n:
                column[q] = c
                rows[q] = [all_[q][k::n] for k in range(n)]
    tall = lambda row: max([96, *(t["h"] for t in row)]) + STREET + 2 * SWAY
    where, of = {}, {t["id"]: t for q in all_ for t in all_[q]}
    beside = {}
    for a, b in links:
        beside.setdefault(a, []).append(b)
        beside.setdefault(b, []).append(a)
    for a in ("climb.2", "take.1"):       # the crocodile and the beaver share a pond
        beside.setdefault(a, []).extend(["blocks/pond"] * 4)
        beside.setdefault("blocks/pond", []).extend([a] * 4)

    def lay(c):
        """Where everything in a column is, and what is wrong with it."""
        (x0, x1), y, bad = ACROSS[c], 0, 0
        for q, n in COLUMNS[c].items():
            if q == "park":
                y += 420
                continue
            for row in rows[q]:
                used = sum(t["w"] for t in row) + 6 * len(row) + 2 * ALLEY
                gap, x, h = max(0, x1 - x0 - used) / (len(row) + 1), x0, tall(row)
                bad += max(0, used - (x1 - x0)) * 40 + max(0, (x1 - x0) * .86 - used) * 3 + h * 6
                y += h
                for k, t in enumerate(row):
                    x += gap + 6
                    where[t["id"]] = x + t["w"] / 2, y
                    x += t["w"]
                    bad += 900 * (t["id"] in BY_WATER) * (k < len(row) - 1) + 900 * (t["id"] in BY_ORCHARD) * (k > 0)
                bad += 500 * (sum(t["kind"] in ("green", "square", "pond") for t in row) > 2)
                bad += sum(250 for a, b in zip(row, row[1:]) if a["kind"] == b["kind"] != "lot")
            y += 50 if q == "board" else 8
        return bad

    wrong = {c: lay(c) for c in COLUMNS}
    far = lambda: sum(math.hypot(where[a][0] - where[b][0], (where[a][1] - where[b][1]) * 1.2) ** 1.0 * .5 for a in beside for b in beside[a]) / 2
    now = sum(wrong.values()) + far()
    best = now, {q: [list(r) for r in v] for q, v in rows.items()}
    hoods = [q for q in rows for _ in all_[q]]
    for n in range(tries):
        q = pick.choice(hoods)
        a, b = pick.choice(rows[q]), pick.choice(rows[q])
        if not a:
            continue
        i = pick.randrange(len(a))
        old = [list(r) for r in rows[q]]
        if pick.random() < .5 and b:
            j = pick.randrange(len(b))
            a[i], b[j] = b[j], a[i]
        else:
            t = a.pop(i)
            b.insert(pick.randint(0, len(b)), t)
        c = column[q]
        was, wrong[c] = wrong[c], lay(c)
        then = sum(wrong.values()) + far()
        if then < now or pick.random() < math.exp((now - then) / (900 * (1 - n / tries) ** 2 + 1)):
            now = then
            if now < best[0]:
                best = now, {q: [list(r) for r in v] for q, v in rows.items()}
        else:
            rows[q] = old
            lay(c)
            wrong[c] = was
    return best[1]


SIDES = {      # how far the side of a column bends out of line, at a height
    "west edge": lambda y: 46 * math.sin(y / 330 + .6) + 14 * math.sin(y / 130), "west avenue": lambda y: 20 * math.sin(y / 260 + 1),
    "river": lambda y: 34 * math.sin(y / 250 + 2.2) + 10 * math.sin(y / 110), "east edge": lambda y: 40 * math.sin(y / 300 + 2) + 12 * math.sin(y / 120),
}
LEFT = {"west": "west edge", "middle": "west avenue", "east": "river"}
RIGHT = {"west": "west avenue", "middle": "river", "east": "east edge"}


def place(rows):
    """Lots, streets and ways through, in the picture's own measure. Every column comes out equally tall."""
    lots, streets, alleys, hoods, park = [], [], [], {}, None
    tall = {q: [max([96, *(t["h"] for t in r)]) + STREET + 2 * SWAY for r in v] for q, v in rows.items()}
    need = {c: sum(sum(tall[q]) + (50 if q == "board" else 8) for q in v if q != "park") for c, v in COLUMNS.items()}
    whole = max(need["west"], need["east"], need["middle"] + 400)
    for c, qs in COLUMNS.items():
        y = 0
        spare = (whole - need[c]) / sum(COLUMNS[c].values()) if c != "middle" else 0
        for q, n in qs.items():
            if not n:
                park = y, y + whole - need[c]
                y = park[1]
                continue
            top = y
            for r, row in enumerate(rows[q]):
                h = tall[q][r] + spare
                y += h
                xs = np.linspace(y - h, y, 9)
                x0, x1 = max(ACROSS[c][0] + SIDES[LEFT[c]](v) for v in xs), min(ACROSS[c][1] + SIDES[RIGHT[c]](v) for v in xs)
                wave = zlib.crc32(f"{q}{r}".encode()) % 628 / 100
                street = lambda x, y=y, wave=wave: y - STREET / 2 - SWAY + SWAY * math.sin(x / 120 + wave)
                streets.append((c, q, [(x, street(x)) for x in np.arange(ACROSS[c][0] - 60, ACROSS[c][1] + 61, 10)]))
                used = sum(t["w"] for t in row)
                # two ways up to the street above, spread along the row
                ways = {round((len(row) + 1) * f) for f in ((.3, .72) if r % 2 else (.42, .85))}
                gap = (x1 - x0 - used - ALLEY * len(ways)) / (len(row) + 1)
                x = x0
                for k, t in enumerate(row):
                    if k in ways and 0 < k:
                        alleys.append((x + gap / 2 + ALLEY / 2, y - h - STREET / 2 - SWAY if r or q in ("blocks", "garden", "measure", "lunch", "sharpen", "art") else None, y - STREET / 2 - SWAY))
                        x += ALLEY
                    x += gap
                    foot = min(street(v) for v in np.linspace(x, x + t["w"], 5)) - STREET / 2
                    lots.append({**t, "q": q, "x": x, "foot": foot, "room": foot - (y - h) + 0})
                    x += t["w"]
                if gap < 2:
                    print(f"{q} row {r}: only {gap:.0f} between lots")
            hoods[q] = c, top, y
            y += 50 if q == "board" else 8
    return lots, streets, alleys, hoods, park, whole


def trees(d, x, y, name, colour, font, on):
    """An orchard: a row of trees for each number of the table, the first number's own column first."""
    for r in range(2, 10):
        d.text((x - 12, y + (r - 2) * 36 + 10), str(r), fill="#3b5e35", font=font, anchor="mm")
        for c in range(r, 10):
            cx, cy = x + (c - 2) * 30 + 12, y + (r - 2) * 36 + 10
            d.ellipse([cx - 11, cy - 13, cx + 11, cy + 9], fill="#4f9a4a", outline="#2f6a3a")
            d.rectangle([cx - 2, cy + 9, cx + 2, cy + 14], fill="#7a5236")
            for a, b in ((-5, -5), (4, -2), (-2, 3)):
                d.ellipse([cx + a - 2, cy + b - 2, cx + a + 2, cy + b + 2], fill=colour)
            on.append((cx, cy))
    d.text((x + 6, y + 8 * 36 - 60), name, fill="#26472a", font=ImageFont.load_default(17))


def main(out):
    layout = json.loads((HERE / "layout.json").read_text())
    dag = json.loads((HERE.parents[3] / "content/grade4/dag.json").read_text())
    links = [(p, n["id"]) for n in dag["nodes"] for p in n["prereqs"]]
    all_ = things(dag["nodes"], layout["plots"])
    for c, qs in COLUMNS.items():
        for q, n in qs.items():
            if n:
                print(q, len([t for t in all_[q] if t["kind"] == "lot"]), "rows wanted %.1f of %d" % (sum(t["w"] + 6 for t in all_[q]) / (ACROSS[c][1] - ACROSS[c][0] - 60), n))
    rows = arrange(all_, links, int(sys.argv[2]) if len(sys.argv) > 2 else 30000)
    lots, streets, alleys, hoods, park, whole = place(rows)
    check(lots, streets, alleys)
    for t in lots:       # the avenues over the park's foot and under the wall of books
        if t["q"] == "art" and t["foot"] - t["h"] < park[1] - 1 or t["q"] == "blocks" and t["foot"] - t["h"] < hoods["board"][2] + 38:
            print("avenue over", t["id"], round(t["foot"] - t["h"] - park[1]))
    picture(out, dag, lots, streets, alleys, hoods, park, whole)


def check(lots, streets, alleys):
    """The rule, tested on every pair."""
    boxes = [(t["x"], t["foot"] - t["h"], t["x"] + t["w"], t["foot"], t["id"]) for t in lots]
    for n, a in enumerate(boxes):
        for b in boxes[n + 1:]:
            if min(a[2], b[2]) - max(a[0], b[0]) > .5 and min(a[3], b[3]) - max(a[1], b[1]) > .5:
                print("lots overlap:", a[4], b[4])
        for _, q, line in streets:
            if any(a[0] < x < a[2] and a[1] < y + STREET / 2 - .5 and y - STREET / 2 + .5 < a[3] for x, y in line if (x < 0) == (a[0] < 0) or True) and lots[n]["q"] == q:
                print("street under", a[4])
        for x, top, foot in alleys:
            if top is not None and a[0] < x + ALLEY / 2 and x - ALLEY / 2 < a[2] and top < a[1] and a[3] < foot + 2 and foot - a[3] < 30:
                print("way under", a[4])


def picture(out, dag, lots, streets, alleys, hoods, park, whole):
    left, top, right, foot = -1500, -90, 1350, round(whole) + 90
    im = Image.new("RGB", (right - left, foot - top), "#98ca6c")
    d = ImageDraw.Draw(im)
    small, mid, big = (ImageFont.load_default(s) for s in (10, 14, 24))
    o = lambda x, y: (x - left, y - top)
    side = lambda c, name, y, k: ACROSS[c][k] + SIDES[name](y)
    ys = np.arange(top, foot + 1, 6)
    # the ground of each neighborhood
    for q, (c, a, b) in hoods.items():
        v = np.linspace(a - 4, b, 40)
        d.polygon([o(side(c, LEFT[c], y, 0) - 10, y) for y in v] + [o(side(c, RIGHT[c], y, 1) + 10, y) for y in v[::-1]], fill=GROUND[q])
    c, (a, b) = "middle", park
    v = np.linspace(a, b, 30)
    d.polygon([o(side(c, LEFT[c], y, 0) - 10, y) for y in v] + [o(side(c, RIGHT[c], y, 1) + 10, y) for y in v[::-1]], fill="#8cc55f")
    # lots, in their neighborhood's colour but paler
    for t in lots:
        pale = tuple(round(.45 * v + .55 * 255) for v in Image.new("RGB", (1, 1), GROUND[t["q"]]).getpixel((0, 0)))
        if t["kind"] == "lot":
            d.rounded_rectangle([*o(t["x"], t["foot"] - t["h"]), *o(t["x"] + t["w"], t["foot"])], 6, fill=pale)
    paving, kerb = "#e4c48f", "#c9a467"
    road = lambda pts, w: (d.line([o(*p) for p in pts], kerb, w + 3, joint="curve"), d.line([o(*p) for p in pts], paving, w, joint="curve"))
    inside = lambda c, line: [(x, y) for x, y in line if side(c, LEFT[c], y, 0) - 14 <= x <= side(c, RIGHT[c], y, 1) + 14]
    for x, t, b in alleys:
        if t is not None:
            road([(x, t), (x, b)], ALLEY - 5)
    for c, q, line in streets:
        road(inside(c, line), STREET - 4)
    wall = hoods["board"][2]
    for c, a, b in (("west", wall + 25, 0), ("middle", park[0] + 4, 0), ("middle", park[1] - 14, 0)):
        road([(side(c, LEFT[c], a, 0) - 14, a), (side(c, RIGHT[c], a, 1) + 14, a)], 24)
    # the avenues and the river
    mid_x = lambda y: (ACROSS["middle"][1] + ACROSS["east"][0]) / 2 + SIDES["river"](y)
    for f in (lambda y: ACROSS["west"][0] - 14 + SIDES["west edge"](y), lambda y: ACROSS["east"][1] + 14 + SIDES["east edge"](y)):
        road([(f(y), y) for y in np.arange(0, whole, 6)], 16)
    def band(at, wide, colour):
        for y in range(top, foot):
            d.line([o(at(y) - wide / 2, y), o(at(y) + wide / 2, y)], colour)
    road([((ACROSS["west"][1] + ACROSS["middle"][0]) / 2 + SIDES["west avenue"](y), y) for y in np.arange(-40, whole + 30, 6)], 26)
    band(mid_x, 96, paving)
    band(mid_x, 50, "#fbf3e0")
    band(mid_x, 44, "#5a9bd0")
    for n, y in enumerate((park[0] + 4, park[0] + (park[1] - park[0]) * .62, park[1] - 4, park[1] + (whole - park[1]) * .45, park[1] + (whole - park[1]) * .82)):
        x = mid_x(y)
        d.rounded_rectangle([*o(x - 34, y - 11), *o(x + 34, y + 11)], 4, fill="#b98555", outline="#6e4a30", width=2)
    # the book wall below the Heights
    for x in np.arange(ACROSS["west"][0] - 4, ACROSS["west"][1] + 4, 9):
        d.rectangle([*o(x, wall - 4), *o(x + 7, wall + 12)], fill=("#7a5236", "#3d6db5", "#c34a48", "#368e90")[int(x // 9) % 4])
    # the park: the hall and its plaza, trees, the fountain
    x, y = (ACROSS["middle"][0] + ACROSS["middle"][1]) / 2, park[0] + (park[1] - park[0]) * .62
    road([(side("middle", LEFT["middle"], y, 0) - 14, y), (side("middle", RIGHT["middle"], y, 1) + 14, y)], 16)
    road([(x, y), (x, park[1])], 16)
    d.ellipse([*o(x - 135, y - 80), *o(x + 135, y + 80)], fill="#f0e2c4", outline="#fbf3e0", width=5)
    d.rounded_rectangle([*o(x - 68, y - 72), *o(x + 68, y + 14)], 5, fill="#b98555", outline="#6e4a30", width=2)
    d.text(o(x, y - 30), "The hall", fill="white", font=mid, anchor="mm")
    pick = random.Random(3)
    for _ in range(46):
        a, b = pick.uniform(ACROSS["middle"][0] + 26, ACROSS["middle"][1] - 26), pick.uniform(park[0] + 30, park[1] - 34)
        if (abs(a - x) > 150 or b < y - 130) and abs(b - y) > 26 and abs(a - x) > 60:
            d.ellipse([*o(a - 11, b - 12), *o(a + 11, b + 10)], fill="#4f9a4a", outline="#2f6a3a")
    # what stands on the lots
    signs = 0
    for t in lots:
        x, y, w, h = t["x"], t["foot"], t["w"], t["h"]
        if t["kind"] == "lot":
            m, colour = t["mask"], BLOCK[t["q"]]
            at = round(x + (w - t["signs"] - m.width) / 2) - left, round(y - FRONT - m.height) - top
            im.paste(Image.new("RGB", m.size, colour), at, m)
            words, lines = t["title"].split(), [""]
            for word in words:
                if d.textlength(f"{lines[-1]} {word}", font=small) > m.width - 8 and lines[-1]:
                    lines.append("")
                lines[-1] = f"{lines[-1]} {word}".strip()
            d.multiline_text((at[0] + m.width / 2, at[1] + m.height * .62), "\n".join(lines), fill="white", font=small, anchor="mm", align="center", spacing=1, stroke_width=1, stroke_fill=colour)
            for n in range(CARDS.get(t["id"], 0)):
                a, b = o(x + w - t["signs"] + 5 + n * 17, y - 12)
                d.rectangle([a + 5, b - 14, a + 7, b], fill="#7a5236")
                d.rectangle([a, b - 24, a + 13, b - 13], fill="#fffdf4", outline="#7a5236")
                signs += 1
        elif t["kind"] in ("green", "square"):
            d.ellipse([*o(x, y - h), *o(x + w, y)], fill="#93cf66" if t["kind"] == "green" else "#fbf6e8", outline="#6fae4c" if t["kind"] == "green" else "#c9a467", width=2)
            d.text(o(x + w / 2, y - h / 2), "green" if t["kind"] == "green" else "monument", fill="#4d4536", font=small, anchor="mm")
        elif t["kind"] == "pond":
            d.ellipse([*o(x, y - h), *o(x + w, y)], fill="#5a9bd0", outline="#fbf3e0", width=3)
        else:
            d.polygon([o(x + w / 2, y - h), o(x + w - 8, y - 4), o(x + 8, y - 4)], fill="#ffcf4d", outline="#8a6a1c")
    # the orchards, in the fields beyond the first adding and multiplying
    trees_, spot = [], {t["id"]: t for t in lots}
    for i, name, colour in (("sumof.1", "Sums orchard", "#e2483d"), ("group52.1", "Products orchard", "#ffb02e")):
        t = spot[i]
        x = left + 60
        y = min(max(t["foot"] - 200, 20), whole - 330)
        a, b = o(x - 26, y - 14), o(x + 262, y + 296)
        d.rounded_rectangle([*a, *b], 10, fill="#b5dd87", outline="#7a5236", width=2)
        edge = side("west", LEFT["west"], t["foot"], 0) - 14
        road([(x + 262, t["foot"] - 0), (edge, t["foot"] + 4)], 14)
        trees(d, o(x, y)[0], o(x, y)[1], name, colour, mid, trees_)
    # milestones, along the avenue and the streets of Measuring Corner
    stones, (c, a, b) = 0, hoods["measure"]
    for n in range(10):
        y = a + 12 + n * (b - a - 24) / 9
        x = mid_x(y) + 43
        stones += 1
        d.rounded_rectangle([*o(x - 4, y - 12), *o(x + 5, y)], 3, fill="#ffffff", outline="#4d4536")
    x0, x1 = side("east", "river", b, 0), side("east", "east edge", b, 1)
    lane = [l for c, q, l in streets if q == "measure"][-1]
    for n in range(9):
        x = x0 + 40 + n * (x1 - x0 - 80) / 8
        y = np.interp(x, *zip(*lane)) + STREET / 2 + 2
        stones += 1
        d.rounded_rectangle([*o(x - 4, y - 10), *o(x + 5, y + 2)], 3, fill="#ffffff", outline="#4d4536")
    for q, (c, a, b) in hoods.items():
        x = side(c, LEFT[c], a + 8, 0) + 4
        w = d.textlength(NAMES[q], font=big)
        d.rounded_rectangle([*o(x - 6, a - 17), *o(x + w + 8, a + 12)], 6, fill="#fffdf4", outline=BLOCK[q], width=2)
        d.text(o(x, a - 3), NAMES[q], fill=BLOCK[q], font=big, anchor="lm")
    print(im.size, "trees", len(trees_), "signs", signs, "milestones", stones, "lots", sum(t["kind"] == "lot" for t in lots))
    im.save(out)


if __name__ == "__main__":
    main(sys.argv[1])
