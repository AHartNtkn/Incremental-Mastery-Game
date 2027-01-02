"""Where the flash cards stand in the town, and what they look like: two orchards behind the hall, one of sums and one of
products, with a tree a card and a row a line of the table; a milestone along the roads round the Measuring Corner for each
unit's size; and a signpost for each name by the building that uses it.

    python3 game/content/grade4/town/cards.py

writes `cards` in layout.json from the subject's cards (dag.json), clears what stood in the orchards, and paints their ground into
scenery/ground.png. Run it after plan.py, ground.py and place_plots.py. The drawings are scenery/card-*.py, which call draw() here.
The art is simple on purpose, to be redrawn with the city's.
"""
import json
import math
import sys
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
GAME = HERE.parents[2]
sys.path[:0] = [str(HERE), str(GAME / "tools"), str(GAME / "tools/art")]
import plan                      # noqa: E402
from place_plots import write    # noqa: E402

FRONT = plan.FRONT
ACROSS, DOWN = 21, 19           # between trees in a row, and between rows: as large as the park behind the hall allows
TOP = -187                      # where the first row's trees meet the ground
X0, Y0, X1, Y1 = plan.EDGE


# What they look like ------------------------------------------------------------------------------------------------

def tree(k, state, fruit):
    """A tree of an orchard: a seedling on offer, a sapling once bought, grown once learned, in fruit once mastered, and drooping when due."""
    soil = lambda: k.cyl("soil", 0, 0, 0, .62, .1)
    if state == "open":
        soil()
        k.cyl("lightleaf", 0, 0, .1, .12, .8)
        for side in (-1, 1):
            k.ball("lightleaf", side * .42, 0, 1.05, .42, .6)
    elif state == "new":
        soil()
        k.cyl("wood", 0, 0, .1, .12, .8)
        k.ball("lightleaf", 0, 0, 1.15, .52)
    elif state == "due":
        k.cyl("wood", 0, 0, 0, .17, 1.5)
        k.ball("leaf", 0, 0, 1.75, .55, .6, colour="#c9b94f")
        for side in (-1, 1):
            k.ball("leaf", side * .55, -.05, 1.2, .32, 1.6, colour="#a8a548")
            k.ball("leaf", side * .8, -.1, .65, .2, 1.5, colour="#a08a45")
    else:
        k.cyl("wood", 0, 0, 0, .16, 1)
        k.ball("leaf", 0, 0, 1.55, .85)
        k.ball("lightleaf", -.3, -.3, 1.95, .5)
        if state == "mastered":
            for x, z in ((-.5, 1.25), (.5, 1.3), (.05, 1.05), (.2, 1.9), (-.35, 1.85)):
                k.ball(fruit, x, -.85 if z < 1.6 else -.6, z, .2)


def stone(k, state):
    """A milestone: a peg where it will stand, a rough block, the finished stone, one with a gold cap, and, due, one that moss has grown over and wants scrubbing."""
    if state == "open":
        k.box("lightwood", 0, 0, 0, .26, .2, 1.5)
        k.box("red", .42, -.02, .95, .7, .12, .5)
    elif state == "new":
        k.box("metal", 0, 0, 0, 1, .6, .7)
    else:
        k.box("white", 0, 0, 0, 1.05, .6, 1.25)
        k.rod("white", 0, .3, 1.25, .5, 1.05)
        k.box("black", 0, -.06, .75, .65, .08, .16)
        k.box("black", 0, -.06, .4, .65, .08, .16)
        if state == "mastered":
            k.box("yellow", 0, -.08, 1.12, 1.2, .8, .6)
        if state == "due":
            for x, z, r, mat in ((-.42, .2, .42, "leaf"), (.45, .15, .36, "lightleaf"), (-.3, 1.6, .38, "leaf"), (.2, 1.75, .3, "lightleaf"), (.42, 1, .24, "leaf")):
                k.ball(mat, x, -.05, z, r, .7)


def sign(k, state):
    """A signpost: a peg, the bare post, the sign, one in gold, and, due, one that is muddy and overgrown and wants wiping."""
    if state == "open":
        k.box("lightwood", 0, 0, 0, .26, .2, 1.5)
        k.box("blue", .42, -.02, .95, .7, .12, .5)
    elif state == "new":
        k.box("darkwood", 0, 0, 0, .22, .2, 2)
    else:
        k.box("darkwood", 0, 0, 0, .22, .2, 2.4)
        k.box("darkwood", 0, -.1, 1.25, 1.5, .1, 1.1)
        k.box("yellow" if state == "mastered" else "white", 0, -.16, 1.37, 1.26, .1, .86)
        k.box("blue", 0, -.22, 1.6, .55, .08, .4)
        if state == "due":
            for x, z, r in ((-.5, 1.5, .2), (.35, 2, .24), (.05, 1.45, .16)):
                k.ball("soil", x, -.2, z, r, .8)
            for x, z, r, mat in ((-.15, .2, .36, "leaf"), (.25, .15, .3, "lightleaf"), (0, .75, .24, "leaf"), (.6, 2.35, .26, "leaf")):
                k.ball(mat, x, -.1, z, r)


def draw(k, kind, state):
    {"sums": lambda: tree(k, state, "apple"), "products": lambda: tree(k, state, "orange"), "stone": lambda: stone(k, state), "sign": lambda: sign(k, state)}[kind]()


# Where they stand ---------------------------------------------------------------------------------------------------

def orchards(facts):
    """A row for each first number, from twos down, and a tree for each second. The two orchards' straight sides face outward,
    each by its own street, so that the hall stands in the gap between them."""
    rows = range(8)
    left = max(plan.x_at(plan.line("west avenue"), TOP + DOWN * r) for r in rows) + plan.AVENUE + 12
    right = min(plan.x_at(plan.line("west bank"), TOP + DOWN * r) for r in rows) - plan.AVENUE - 12
    at = lambda x, a: {"x": round(x), "y": TOP + DOWN * (a - 2) - FRONT}
    sums = {i: at(left + ACROSS * (b - a), a) for i, (a, b) in facts["plus"]}
    products = {i: at(right - ACROSS * (9 - b), a) for i, (a, b) in facts["times"]}
    foot = TOP + DOWN * 7
    return {
        "sums": {"name": "Sums orchard", "art": "card-sums", "label": {"x": round(left) + 74, "y": foot - 68}, "at": sums},
        "products": {"name": "Products orchard", "art": "card-products", "label": {"x": round(right) - 74, "y": foot - 68}, "at": products},
    }


class Room:
    """Where something small may stand and be seen, by the plan's own map of what is taken."""

    def __init__(self, layout):
        hoods = {q: {**h, "greens": [g for g in layout["greens"] if g["neighborhood"] == q], "mark": next(p for p in layout["props"] if p["art"] == f"mark-{q}")} for q, h in layout["neighborhoods"].items()}
        points, links = layout["streets"]["points"], layout["streets"]["links"]
        self.full = plan.taken(hoods, SimpleNamespace(points=[], links=[]))
        middle = Image.new("1", self.full.shape[::-1])      # a street is free at its kerbs, and its middle is for walking
        for a, b in links:
            ImageDraw.Draw(middle).line([(points[i][0] - X0, points[i][1] - Y0) for i in (a, b)], 1, 9)
        self.full |= np.array(middle)
        for p in layout["props"]:       # nor on or close behind what stands about
            wide, tall = (16, 30) if p["art"].startswith("tree") else (40, 50) if p["art"].startswith(("mark", "lot")) else (9, 30) if p["art"] == "lamp" else (9, 12)
            self.fill(p["x"], p["y"] + FRONT, wide, tall, 8)
        self.art = Image.new("1", self.full.shape[::-1])        # nor where a building, with all its upgrades, is seen
        for i, p in layout["plots"].items():
            for file in (HERE / "buildings" / i.replace(":", "-")).glob("*.png"):
                if file.stem not in ("ground", "arriving"):
                    alpha = Image.open(file).convert("RGBA").getchannel("A").point(lambda v: 255 * (v > 127)).convert("1")
                    self.art.paste(1, (p["x"] - X0 - alpha.width // 2, p["y"] - Y0 - alpha.height // 2), alpha)
        self.art = np.array(self.art)

    def fill(self, x, foot, half, up, down):
        self.full[max(0, foot - up - Y0):foot + down - Y0, max(0, x - half - X0):x + half - X0] = 1

    def free(self, x, y):
        return not self.full[y - 4 - Y0:y + 2 - Y0, x - 7 - X0:x + 8 - X0].any() and not self.art[y - 22 - Y0:y + 2 - Y0, x - 8 - X0:x + 9 - X0].any()

    def take(self, x, y, wide):
        """Stands something there, with no other closer than `wide` across or a row behind."""
        self.fill(x, y, wide - 7, 18, 18)
        return {"x": x, "y": y - FRONT}

    def nearest(self, x, y, wide, reach):
        """The nearest free place to (x, y), which it then takes."""
        best = None
        for b in range(round(y) - reach, round(y) + reach + 1, 2):
            for a in range(round(x) - reach, round(x) + reach + 1, 2):
                d = math.hypot(a - x, (b - y) * 1.3)
                if (best is None or d < best[0]) and self.free(a, b):
                    best = d, a, b
        if best is None:
            raise SystemExit(f"no room within {reach} of ({x:.0f}, {y:.0f})")
        return self.take(*best[1:], wide)


def milestones(cards):
    """One after another down the river road on the Measuring Corner's side, evenly, at the kerb by the water, and none at a bridge."""
    bank = plan.EAST_BANK
    at = lambda y: {"x": round(plan.x_at(bank, y) - plan.AVENUE + 2), "y": round(y) - FRONT}
    ys = [y for y in range(-480, 380) if all(abs(y - b.y) > 34 for b in plan.BRIDGES.values())]
    return {"milestones": {"name": "Milestones", "art": "card-stone", "at": {i: at(ys[round(n * (len(ys) - 1) / (len(cards) - 1))]) for n, i in enumerate(cards)}}}


def signposts(cards, plots, room):
    """Each name by the door of the building whose skill uses it."""
    out = {}
    for c in cards:
        skill = c["skills"][0]
        p = plots[skill]
        own = out.setdefault(f"signs-{skill}", {"name": "Signposts", "art": "card-sign", "at": {}})
        own["at"][c["id"]] = room.nearest(p["x"], p["y"] + FRONT + 4, 16, 110)
    for own in out.values():        # what they offer is written below them all
        at = own["at"].values()
        own["label"] = {"x": round(sum(p["x"] for p in at) / len(at)), "y": max(p["y"] for p in at)}
    return out


def ground(layout):
    """Paints the park's ground anew: grass, with a bed of soil for each tree, and the shadows of what still stands there."""
    import runpy
    from kit import Kit
    from look import paint, save_flat
    FLAT = 10 * math.sin(math.radians(45))
    back = lambda y: -y / FLAT
    path = HERE / "scenery/ground.png"
    old = Image.open(path).convert("RGB")
    im = Image.new("1", old.size)
    d = ImageDraw.Draw(im)
    o = lambda x, y: (round(x - X0), round(y - Y0))
    ys = range(-190, 20, 5)
    west = [(plan.x_at(plan.line("west avenue"), y) + plan.AVENUE + 4, y) for y in ys]
    east = [(plan.x_at(plan.line("west bank"), y) - plan.AVENUE - 4, y) for y in ys]
    xs = range(round(west[0][0]), round(east[0][0]), 5)
    top = [(x, plan.y_at(plan.line("science foot"), x) + plan.AVENUE + 5) for x in xs]
    d.polygon([o(*p) for p in [*top, *east, *west[::-1]]], 1)
    d.ellipse([*o(-130, -48), *o(130, 136)], 0)
    d.ellipse([*o(-28, -66), *o(-1, -28)], 0)        # a tree behind the hall, which is painted on the ground
    mask = np.array(im)
    k = Kit("orchards")
    k.tag = "ground"
    k.box("grass", 0, back(200), -1, 80, 90, 1)
    for place in ("sums", "products"):
        for p in layout["cards"][place]["at"].values():
            k.cyl("soil", p["x"] / 10, back(p["y"] + FRONT), 0, .75, .03, no_shadow=True)
    for p in layout["props"]:        # the hall brings its own
        if abs(p["x"]) < 260 and abs(p["y"]) < 260:
            k.at(p["x"] / 10, back(p["y"] + FRONT))
            before = len(k.solids)
            runpy.run_path(str(HERE / "scenery" / f"{p['art']}.py"))["draw"](k)
            for s in k.solids[before:]:
                s["cast_only"] = True
    k.at(0, 0)
    fresh = paint(k.solids, *old.size, -X0, -Y0)
    fresh.rgb[~mask] = np.array(old)[~mask]
    save_flat(fresh, path)


def main():
    path = HERE / "layout.json"
    layout = json.loads(path.read_text())
    cards = json.loads((GAME.parent / "content/grade4/dag.json").read_text())["cards"]
    of = lambda *names: [c for c in cards if c["fact"] in names]
    places = orchards({f: [(c["id"], c["given"]) for c in of(f)] for f in ("plus", "times")})
    beds = [p for o in places.values() for p in o["at"].values()]
    # nothing else stands among the trees, or so close before them that it hides one
    layout["props"] = [p for p in layout["props"] if not (p["art"].startswith(("tree", "bush", "bench", "lamp")) and any(abs(p["x"] - b["x"]) < 24 and -14 < p["y"] - b["y"] < 44 for b in beds))]
    room = Room(layout)
    places |= milestones([c["id"] for c in of("unit")])
    places |= signposts(of("turn", "anglename", "sidename", "shapename"), layout["plots"], room)
    layout["cards"] = places
    write(path, layout)
    ground(layout)


if __name__ == "__main__":
    main()
