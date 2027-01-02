"""The upkeep a building needs when its review is due (src/ui/Town.tsx): a few simple kinds that fit any building, worked out from the
building's own picture, so a building that is drawn again only needs this run again.

    python3 game/tools/art/upkeep.py <subject> [skill ...]        makes upkeep.png in each building's folder, or only in those named
    python3 game/tools/art/upkeep.py town-defaults                the same for the placeholder houses, as <house>-upkeep.png

upkeep.png is a layer of the building's canvas, laid over the building and all its upgrades, and taken away when the review is done. Which
kind a building has is `upkeep` in its building.json, chosen to suit the place; one that names none has tall grass.
"""
import json
import random
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from look import PALETTE   # noqa: E402

ROOT = HERE.parents[2]
CALM = 65    # how much a piece of wall may vary in colour and still have nothing drawn on it: planks, but no sign
HOUSES = ROOT / "game/content/town-defaults/stopgap"


class Wear:
    """The building's picture, and the layer being drawn over it."""

    def __init__(self, art, name, grown=None):
        self.rgb, self.solid = art[..., :3].astype(float), art[..., 3] > 127
        self.grown = self.rgb if grown is None else grown[..., :3].astype(float)      # with every upgrade
        self.out, self.pick = np.zeros_like(art), random.Random(name)
        self.height, self.width = self.solid.shape
        rows = np.nonzero(self.solid.any(1))[0]
        self.foot = rows.max()
        # the front wall: what stands within a door's height of the ground
        low = np.nonzero(self.solid[self.foot - 12:self.foot + 1].any(0))[0]
        self.left, self.right = low.min(), low.max()

    def dot(self, x, y, colour, wall=False):
        x, y = round(x), round(y)
        if 0 <= x < self.width and 0 <= y < self.height and (not wall or self.solid[y, x]):
            assert colour in PALETTE, colour
            self.out[y, x] = (*bytes.fromhex(colour), 255)

    def stamp(self, x, y, rows, colours, wall=False):
        """Lays a small drawing with its top left corner at (x, y): a letter a pixel, by `colours`."""
        for j, row in enumerate(rows):
            for i, c in enumerate(row):
                if c in colours:
                    self.dot(x + i, y + j, colours[c], wall)

    def ledges(self):
        """Where something could lie on the building: each column's highest point."""
        return [(x, int(np.argmax(self.solid[:, x]))) for x in range(self.width) if self.solid[:, x].any()]

    def calm(self, x, y, wide, tall):
        """How much the colours vary in a piece of the front, as it is now or with every upgrade: the less, the plainer."""
        inside = self.solid[y:y + tall, x:x + wide]
        return max(p[y:y + tall, x:x + wide][inside].std(0).sum() for p in (self.rgb, self.grown))

    def plainest(self, wide, tall, avoid=()):
        """The corner of the calmest piece of the building's front this large, so that what is put there covers no sign, face or window."""
        best = None
        for y in range(0, self.foot - tall - 1):
            for x in range(self.left - 20, self.right + 20 - wide):
                if x < 0 or x + wide > self.width or any(abs(x - a) < wide and abs(y - b) < tall for a, b in avoid):
                    continue
                inside = self.solid[y:y + tall, x:x + wide]
                if inside.mean() < .97:
                    continue
                busy = self.calm(x, y, wide, tall)
                if best is None or busy < best[0]:
                    best = busy, x, y
        # with nowhere calm left, one thing stands there rather than none
        return best and (best[0] < CALM or not avoid) and best[1:] or None


# The kinds ----------------------------------------------------------------------------------------------------------

def blades(w, x, y, tall):
    """One tuft of long grass."""
    for i in range(-3, 4):
        high, lean = tall - abs(i) * 1.4 + w.pick.uniform(-2, 1), i * .32 + w.pick.uniform(-.1, .1)
        for h in range(max(2, round(high))):
            w.dot(x + i * .8 + lean * h * .45, y - h, "437454" if h < 2 or i % 2 else "a5da74" if h > high * .6 else "54924f")


def grass(w):
    """A lawn to mow: tufts grown tall along the front, with dandelions."""
    x = w.left - 7
    while x <= w.right + 7:
        at, tall = w.foot + w.pick.randint(3, 7), w.pick.choice((8, 10, 13))
        if abs(x - w.width / 2) < 9:    # lower at the door, which stays in view
            tall = 6
        blades(w, x, at, tall)
        if w.pick.random() < .45:
            w.stamp(round(x) - 1, at - tall - 2, [" y ", "yoy", " y "], {"y": "f9cc69", "o": "e3b347"})
        x += w.pick.randint(6, 9)


LEAF = [["ab ", "bba", " c "], [" a", "ab", "bc"], ["aab", " bc"], ["a  ", "aba", " bc"]]
AUTUMN = [("f4964c", "d57c47", "8b5846"), ("f9cc69", "e3b347", "a57c5f"), ("e16052", "c34a48", "7c2938")]


def leaf(w, x, y):
    w.stamp(round(x), round(y), w.pick.choice(LEAF), dict(zip("abc", w.pick.choice(AUTUMN))))


def leaves(w):
    """Fallen leaves to sweep: drifts at both ends of the front, and some on whatever they came to lie on."""
    for side in (w.left - 1, w.right + 1):
        for _ in range(34):
            far = w.pick.gauss(0, 7)
            leaf(w, side + far - 1, w.foot + 4 - w.pick.uniform(0, max(1, 11 - abs(far))))
    for _ in range(round((w.right - w.left) / 7)):
        leaf(w, w.pick.uniform(w.left, w.right), w.foot + w.pick.randint(1, 8))
    for x, y in w.pick.sample(w.ledges(), min(len(w.ledges()), 9)):
        leaf(w, x - 1, y - 1)


# No letters or digits: what is written on a building means something in this town.
SPRAYED = [
    ["      oo      ", "     oppo     ", "     oppo     ", " ooooppppoooo ", "oppppppppppppo", " oppppppppppo ", "  oppppppppo  ", "   oppppppo   ", "  opppooopppo ", "  oppo   oppo ", "  ooo     ooo "],
    [" ooo   ooo ", "opppo opppo", "oppppoppppo", "opppppppppo", "opppppppppo", " opppppppo ", "  opppppo  ", "   opppo   ", "    opo    ", "     o     "],
    ["    ooooo    ", "  oopppppoo  ", " opppppppppo ", " oppkpppkppo ", "opppkpppkpppo", "opppppppppppo", "oppkpppppkppo", " oppkkkkkppo ", " opppprrpppo ", "  oopprrpoo  ", "    ooooo    "],
    ["       oooo", "      oppo ", "     oppo  ", "    oppo   ", "   oppooo  ", "  oppppppo ", "   ooopppo ", "    oppo   ", "   oppo    ", "  oppo     ", "  ooo      "],
    ["oo    oo    oo", "opo  oppo  opo", "oppo oppo oppo", "oppppoppppoppo", "oppppppppppppo", " oppppppppppo ", " oppppppppppo ", " oooooooooooo "],
]
PAINT = [("e16052", "faf3e0"), ("a5da74", "1e3841"), ("f9cc69", "461c7a"), ("7bb4e0", "171976"), ("d89898", "6f0f32")]


def scrawl(w, x, y, wide, tall, fill, edge):
    """One long zigzag of spray paint from end to end of the place, with a border to it, run down here and there."""
    across = np.linspace(x + 2, x + wide - 3, 2 * round(wide / 8) + 1)
    points = [(i, y + 2 + w.pick.randint(0, 2) if n % 2 else y + tall - 3 - w.pick.randint(0, 2)) for n, i in enumerate(across)]
    line = [(a[0] + (b[0] - a[0]) * s, a[1] + (b[1] - a[1]) * s) for a, b in zip(points, points[1:]) for s in np.linspace(0, 1, 30)]
    for reach, colour in ((2, edge), (1, fill)):
        for i, j in line:
            for di in range(-reach, reach + 1):
                for dj in range(-reach, reach + 1):
                    if abs(di) + abs(dj) <= reach:
                        w.dot(i + di, j + dj, colour, True)
    for i, j in points[::4]:
        for down in range(w.pick.randint(4, 7)):
            w.dot(i, j + down, fill, True)


def graffiti(w):
    """Graffiti to scrub off: a long scrawl and a drawing or two, sprayed where the front is plainest in the paint that shows best there."""
    for wide, tall in ((54, 14), (42, 13), (32, 12), (24, 11)):      # the longest that covers no sign
        at = w.plainest(wide, tall)
        if at and w.calm(*at, wide, tall) < CALM:
            break
    if not at:
        return
    x, y = at
    behind = w.grown[y:y + tall, x:x + wide].reshape(-1, 3).mean(0)
    fill, edge = max(PAINT, key=lambda p: np.abs(np.array([*bytes.fromhex(p[0])]) - behind).sum())
    scrawl(w, x, y, wide, tall, fill, edge)
    done = [at] + [(x + i, y) for i in range(8, wide, 8)]
    for drawing in w.pick.sample(SPRAYED, 2):
        spot = w.plainest(len(drawing[0]), len(drawing), done)
        if spot:
            done.append(spot)
            w.stamp(*spot, drawing, {"p": fill, "o": edge, "k": "10142b", "r": "c34a48"}, True)


def cobwebs(w):
    """Cobwebs to brush away: one hung from each side of the front, and dust along every ledge."""
    for x, y in w.ledges():
        if w.pick.random() < .7:
            w.dot(x, y, "c8c1c8")
        if w.pick.random() < .35:
            w.dot(x, y + 1, "b4abc2", True)
    # its upper corners: where it first is nearly as wide as it gets, for at least as far down as a web hangs
    wide = np.array([w.solid[y:y + 12].all(0).sum() for y in range(w.foot - 12)])
    top = int(np.argmax(wide >= .8 * wide.max()))
    across = np.nonzero(w.solid[top:top + 12].all(0))[0]
    for side in (1, -1):
        edge = across.min() if side > 0 else across.max()
        size = 17
        for i in range(size):       # the threads out of the corner, then those across them
            for run, fall in ((1, .12), (.8, .6), (.45, 1), (.05, 1)):
                w.dot(edge + side * i * run, top + i * fall, "faf3e0")
        for r in (6, 11, 16):
            for a in np.linspace(.08, 1.5, 3 * r):
                sag = r * (1 - .16 * abs(np.sin(a * 4)))
                w.dot(edge + side * sag * np.cos(a), top + sag * np.sin(a), "e6e3e3")
        x, y = edge + side * 8, top + 17
        for j in range(5):
            w.dot(x, y - 5 + j, "e6e3e3")
        w.stamp(x - 2, y, ["k k k", " kkk ", "kkkkk", " kkk ", "k   k"], {"k": "230820"})


def blob(w, x, y, size, wall):
    for j in range(-size, size + 1):
        for i in range(-size, size + 1):
            far = (i * i + j * j * 1.3) ** .5
            if far <= size - w.pick.uniform(0, .9):
                w.dot(x + i, y + j, "8b5846" if i + j < -size * .5 else "4e2c2f" if far > size - 1 else "5e3b32", wall)


def mud(w):
    """Mud to wash off: splashed up the front, and puddles before it."""
    for _ in range(round((w.right - w.left) / 7)):
        x, y, size = w.pick.randint(w.left + 2, w.right - 2), w.foot - w.pick.choice((3, 5, 7, 10, 15, 20)), w.pick.choice((2, 3, 3, 4))
        blob(w, x, y, size, True)
        for j in range(w.pick.randint(2, 6)):
            w.dot(x, y + size + j, "5e3b32", True)
        for _ in range(3):
            w.dot(x + w.pick.randint(-7, 7), y - w.pick.randint(1, 7), "5e3b32", True)
    for at in (w.left + (w.right - w.left) * .2, w.left + (w.right - w.left) * .84):
        wide = 13
        for j in range(-3, 4):
            reach = wide * (1 - (j / 3.6) ** 2) ** .5
            for i in range(-round(reach), round(reach) + 1):
                w.dot(at + i, w.foot + 5 + j, "4e2c2f" if abs(i) > reach - 1.5 or j == 3 else "a48976" if j == -1 and -7 < i < -1 else "724f40")


RUBBISH = [
    (["   oo   ", "  okko  ", "   oo   ", " okkkko ", "oklkkkko", "oklkkkko", "okkkkkko", "okkkkkko", " oooooo "], {"o": "10142b", "k": "4c3d48", "l": "8b7cac"}),
    (["ooooooooo", "obbblbbbo", "obbblbbbo", "ooooooooo", "obbbbbbbo", "obbbbbbbo", "ooooooooo"], {"b": "d7ae76", "l": "faf3e0", "o": "724f40"}),
    ([" oooo ", "owwlwo", "wwlwwl", "owlwwo", " oolo "], {"w": "faf3e0", "l": "c8c1c8", "o": "8b7cac"}),
    (["    r", "   r ", "wwwww", "orrro", "orrro", " www ", " ooo "], {"r": "e16052", "w": "faf3e0", "o": "7c2938"}),
    (["  b  ", "  y  ", " yyy ", "yyoyy", "y o y"], {"y": "f9cc69", "o": "c39d63", "b": "5e3b32"}),
    (["b  b", "bbbb", "bppb", "bbbb", "b  b"], {"b": "3d6db5", "p": "b0d3db"}),
    (["  ooo ", " owwo ", "owlwo ", "owwwo ", " ooo  "], {"w": "ffeea2", "l": "e3b347", "o": "a57c5f"}),
]


def litter(w):
    """Litter to pick up: bags and boxes heaped at both ends of the front, and paper, cups, peel and wrappers strewn before it."""
    large, small = RUBBISH[:2], RUBBISH[2:]
    for x in range(w.left - 6, w.right + 4, 6):
        w.stamp(x + w.pick.randint(-1, 1), w.foot + w.pick.randint(0, 6), *w.pick.choice(small))
    for x in (w.left - 9, w.left, w.right - 5, w.right + 2):      # heaped at both ends, clear of the door
        w.stamp(x, w.foot - 6 + w.pick.randint(0, 4), *w.pick.choice(large))


KINDS = {"grass": grass, "leaves": leaves, "graffiti": graffiti, "cobwebs": cobwebs, "mud": mud, "litter": litter}


def make(building, out, kind, name, upgrades=()):
    if kind not in KINDS:
        raise SystemExit(f"{name}: there is no upkeep {kind!r}, only {', '.join(KINDS)}")
    art = Image.open(building).convert("RGBA")
    grown = art.copy()
    for u in upgrades:
        grown.alpha_composite(Image.open(u).convert("RGBA"))
    w = Wear(np.array(art), name, np.array(grown))
    KINDS[kind](w)
    Image.fromarray(w.out).save(out, optimize=True)


def main(args):
    if not args:
        raise SystemExit(__doc__)
    subject, *skills = args
    if subject == "town-defaults":
        houses = sorted(p for p in HOUSES.glob("house-*.png") if not p.stem.endswith(("-ground", "-upkeep")))
        for i, p in enumerate(houses):
            make(p, p.with_name(f"{p.stem}-upkeep.png"), ("grass", "leaves", "litter")[i % 3], p.stem)
        return
    folders = ROOT / "game/content" / subject / "town/buildings"
    for folder in [folders / s.replace(":", "-") for s in skills] or sorted(p.parent for p in folders.glob("*/building.png")):
        about = folder / "building.json"
        said = json.loads(about.read_text()) if about.exists() else {}
        upgrades = [u for u in (folder / f"{u['id']}.png" for u in said.get("upgrades", [])) if u.exists()]
        make(folder / "building.png", folder / "upkeep.png", said.get("upkeep", "grass"), folder.name, upgrades)


if __name__ == "__main__":
    main(sys.argv[1:])
