"""Where the wildlife lives: homes on clear meadow, beside trees, on the river and out in the bay, read off the same map the
ground is painted from (ground.py), so none ends up in a street, a building or the wrong element.

    python3 game/content/grade4/town/wildlife.py

makes wildlife.json. Run it after ground.py.
"""
import json
import math
import random
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parents[2] / "tools/art")]
import ground                    # noqa: E402
import plan                      # noqa: E402

X0, Y0, X1, Y1 = plan.EDGE
CX, CY, CW, CH = plan.CITY       # the view keeps to this, so nothing lives outside it


class Trees:
    """Stands in for the drawing kit, to learn where ground.py plants its trees."""

    def __init__(self):
        self.at = []

    def tree(self, x, y, z, kind, size):
        self.at.append((x * ground.PER, -y * ground.FLAT))


def survey():
    hoods, paths = plan.city()
    m = ground.Map()
    ground.country(m)
    ground.city(m, hoods, plan.network(hoods, paths)[0], paths)
    trees = Trees()
    ground.woods(trees, m, hoods)
    marks = np.array(m.image)
    of = lambda *mats: np.isin(marks, [i for i, (mat, _) in enumerate(m.styles) if mat in mats])
    town = Image.new("1", m.image.size)
    d = ImageDraw.Draw(town)
    for q in plan.QUARTERS:
        d.polygon(m.at(ground.ground_of(q, hoods[q]["lanes"])), 1)
    d.polygon(m.at([*plan.WEST_BANK, *plan.EAST_BANK[::-1]]), 1)
    return of("meadow", "grass"), of("water"), np.array(town), trees.at


def main():
    grass, water, town, trees = survey()
    layout = json.loads((HERE / "layout.json").read_text())
    # the landmarks and the hall hide surprises of their own
    kept = [(layout["hall"]["x"], layout["hall"]["y"])] + [(p["x"], p["y"]) for p in layout["props"] if p["art"].startswith("mark-")]
    pick, homes = random.Random(8), []

    def whole(mask, x, y, left, right, up, down):
        a, b = round(x) - X0, round(y) - Y0
        box = mask[b - up:b + down, a - left:a + right]
        return box.shape == (up + down, left + right) and box.all()

    def under_tree(x, y, wide, tall):
        return any(abs(x - u) < 16 + wide and y - tall - 4 < v and v - 46 < y + 4 for u, v in trees)

    def free(x, y, apart):
        return CX + 30 < x < CX + CW - 30 and CY + 50 < y < CY + CH - 20 and all(math.hypot(x - h["x"], y - h["y"]) > apart for h in homes) and all(math.hypot(x - u, y - v) > 90 for u, v in kept)

    def scatter(kind, groups, size, spread, fits, apart):
        """`groups` groups of `size`, each member within `spread` of the first."""
        made = tries = 0
        while made < groups:
            tries += 1
            if tries > 40000:
                raise SystemExit(f"{kind}: only room for {made} of {groups} groups")
            x, y = pick.uniform(CX, CX + CW), pick.uniform(CY, CY + CH)
            if not (free(x, y, apart) and fits(x, y)):
                continue
            group = [(x, y)]
            for _ in range(400):
                if len(group) == size:
                    break
                u, v = x + pick.uniform(-spread[0], spread[0]), y + pick.uniform(-spread[1], spread[1])
                if fits(u, v) and all(abs(u - a) > spread[0] * .45 or abs(v - b) > spread[1] * .45 for a, b in group):
                    group.append((u, v))
            if len(group) < size:
                continue
            for n, (u, v) in enumerate(group):
                homes.append({"kind": kind, "x": round(u), "y": round(v), "n": made * size + n})
            made += 1

    meadow = grass & ~town
    open_meadow = lambda wide, up, down: lambda x, y: whole(meadow, x, y, wide, wide, up, down) and not under_tree(x, y, wide, up)
    afloat = lambda wide, up, down: lambda x, y: whole(water, x, y, wide, wide, up, down)
    out_at_sea = lambda x, y: y > np.interp(x, ground.COAST[:, 0], ground.COAST[:, 1]) + 40 and whole(water, x, y, 46, 46, 30, 12)
    clear_of_bridges = lambda y: all(not -46 < y - b.y < 30 for b in plan.BRIDGES.values())      # fish would be drawn over them
    on_river = lambda wide, up, down: lambda x, y: clear_of_bridges(y) and abs(x - plan.x_at(plan.WATER, y)) < plan.RIVER and y < 660 and afloat(wide, up, down)(x, y)

    scatter("dolphin", 5, 1, (0, 0), out_at_sea, 140)
    scatter("duck", 4, 3, (8, 34), on_river(12, 18, 16), 150)
    scatter("fish", 7, 1, (0, 0), on_river(11, 18, 16), 68)
    scatter("fish", 6, 1, (0, 0), lambda x, y: out_at_sea(x, y), 80)
    scatter("deer", 7, 3, (50, 26), open_meadow(34, 26, 10), 220)
    scatter("songbird", 12, 3, (34, 16), open_meadow(30, 34, 6), 150)
    # squirrels keep to the foot of a tree, out in the country and in the town's own parks
    feet = [(x, y) for x, y in trees] + [(p["x"], p["y"] + plan.FRONT) for p in layout["props"] if p["art"].startswith("tree-")]
    pick.shuffle(feet)
    made = 0
    for u, v in feet:
        x, y = u + pick.choice((-13, 13)), v + 4
        hidden = any(abs(x - a) < 24 and y + 3 < b < y + 48 for a, b in feet)      # behind a nearer tree's leaves
        if made < 34 and not hidden and free(x, y, 90) and whole(grass, x, y, 22, 22, 6, 6):
            homes.append({"kind": "squirrel", "x": round(x), "y": round(y), "n": made})
            made += 1

    homes.sort(key=lambda h: (h["y"], h["x"]))
    (HERE / "wildlife.json").write_text("[\n" + ",\n".join(f"  {json.dumps(h)}" for h in homes) + "\n]\n")
    print({k: sum(h["kind"] == k for h in homes) for k in sorted({h["kind"] for h in homes})})


if __name__ == "__main__":
    main()
