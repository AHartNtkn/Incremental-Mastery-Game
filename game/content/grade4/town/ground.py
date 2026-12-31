"""The ground of the classroom city (plan.py): the teacher's desk, and on it the city's streets, neighborhoods, canal and plaza,
with the shadows of everything that always stands there.

    python3 game/content/grade4/town/ground.py

makes scenery/ground.png. Run it after plan.py, and after changing the drawing of anything plan.py's props use.
"""
import json
import random
import runpy
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parents[2] / "tools/art")]
import plan                      # noqa: E402
from kit import Kit              # noqa: E402
from look import AWAY, PER, UP, paint, save_flat   # noqa: E402

FLAT, TALL = PER * AWAY, PER * UP    # pixels down the picture for a unit of ground, and of height
RISE = plan.RAISED / TALL            # the terrace's height


def back(y, z=0.0):
    """How far away the ground is that is seen at y, standing z high."""
    return -y / FLAT - z * TALL / FLAT


def slab(k, mat, x0, y0, x1, y1, z=0.0, thick=.2, **kw):
    """A flat piece whose top, z above the paving, is seen from (x0, y0) to (x1, y1)."""
    near, far = back(y1, z), back(y0, z)
    k.box(mat, (x0 + x1) / 2 / PER, near, z - thick, (x1 - x0) / PER, far - near, thick, **kw)


LANES = {"board": "#54736b", "blocks": "#7b9fd6", "garden": "#e4bd83", "science": "#cfe0ea", "art": "#f6cfc6", "sharpen": "#f4d9a8", "supplies": "#cfc0e2", "measure": "#faf3e0", "lunch": "#f7efe4"}


def city(k):
    slab(k, "desk", plan.EDGE[0] - 400, plan.EDGE[1] - 600, plan.EDGE[2] + 400, plan.EDGE[3] + 400, -1.1, 1)
    # paving under everything that is town
    pave = lambda *r: slab(k, "cork", *r, 0, 1.1)
    for q in plan.QUARTERS:
        x0, y0, x1, y1 = plan.bounds(q)
        pave(x0 - 30, y0 - 22, x1 + 26, y1 + 26)
    pave(-816, -262, 772, 160)
    pave(plan.WEST - 14, -600, plan.FAR + 14, 846)
    # the neighborhoods' own ground, with a lane before each row of doors
    k.at(0, 0)
    for q, spec in plan.QUARTERS.items():
        x0, y0, x1, y1 = plan.bounds(q)
        z = RISE if q == "board" else .12
        slab(k, spec[6], x0, y0, x1, y1, z, z + .1)
        for r in range(spec[5]):
            lane = spec[3] + r * plan.DY + 58 + plan.FRONT + plan.LANE
            slab(k, "lane", x0 + 8, lane - 9, x1 - 8, lane + 9, z + .04, .04, colour=LANES[q])
        # the open square
        sx, sy = plan.spots(q)[spec[7]]
        k.cyl("cream", sx / PER, back(sy + 14, z), z, 4.1, .08)
        k.cyl("spokes", sx / PER, back(sy + 14, z), z, 3.7, .12)
        k.cyl("cream", sx / PER, back(sy + 14, z), z, 1.7, .16)
    # Blackboard Heights stands behind a wall of books, with steps up
    x0, _, x1, y1 = plan.bounds("board")
    wall, pick, x = back(y1, RISE), random.Random(7), x0 / PER
    steps = plan.STAIRS / PER
    while x < x1 / PER - .3:
        w = min(pick.choice((.7, .9, 1.1, 1.3)), x1 / PER - x)
        if abs(x + w / 2 - steps) > 1.8:
            h = RISE + pick.choice((0, 0, .15, .3))
            k.box(pick.choice(("red", "blue", "green", "purple", "orange", "teal", "darkwood", "yellow")), x + w / 2, wall - .7, 0, w - .04, .7, h)
            for z in (.35, h * .72):
                k.box("cream", x + w / 2, wall - .74, z, w - .04, .1, .13)
        x += w
    for i in range(6):
        k.box("chalk" if i % 2 else "cream", steps, wall - .42 * (6 - i), 0, 3.4, .42 * (6 - i) + .1, RISE * (i + 1) / 6)
    # the canal: a glass of water tipped over on the desk, running the length of the city
    mid = plan.CANAL / PER
    slab(k, "water", plan.CANAL - 14, -622, plan.CANAL + 14, 846, .1, .02)
    for side in (-1, 1):
        slab(k, "cream", plan.CANAL + side * 16 - 2, -622, plan.CANAL + side * 16 + 2, 846, .3, 1.3)
    for dx, y, r in ((0, -640, 5.6), (-4, -654, 4), (0, 890, 9), (3, 912, 7)):
        k.cyl("water", mid + dx, back(y), -1.1, r, .12)
    glass = back(-672)
    k.rod("glass", mid + 8.2, glass, 2.9, 4, 12)
    k.rod("white", mid + 2.2, glass, 2.9, 4.15, .4)
    k.rod("water", mid + 1.95, glass, 2.9, 3.6, .24)
    k.rod("navy", mid + 1.8, glass, 2.4, 2.6, .24)
    k.rod("white", mid + 14, glass, 2.9, 4.1, .5)
    for y in plan.BRIDGES:
        half = 15 if y == 62 else 11
        near, far = back(y + half), back(y - half)
        k.box("ruler", mid, near, .3, 6.4, far - near, .16)
        for edge in (near - .1, far - .06):
            k.box("lightwood", mid, edge, .46, 6.4, .16, .4)
            for post in (-3, -1, 1, 3):
                k.box("red", mid + post, edge - .04, .3, .28, .24, .9)
    # the green behind the hall, and the plaza before it
    slab(k, "cream", -168, -141, 168, -55, .08, .1)
    slab(k, "grass", -165, -138, 165, -58, .12, .1)
    for mat, r, h in (("cream", 12.6, .1), ("spokes", 11.8, .14), ("cream", 8.6, .18), ("spokes", 8, .22)):
        k.cyl(mat, 0, back(44), 0, r, h)


def on_the_desk(k):
    """What the teacher has left lying around the city."""
    low = -1.1
    here = lambda x, y: (x / PER, back(y, low), low)
    k.turned("lined", *here(-980, -420), 18, 24, .2, -.14)
    k.turned("lined", *here(-960, -380), 18, 24, .3, .07)
    k.turned("yellow", *here(930, 420), 10, 10, .3, .2)
    k.turned("pink", *here(945, 520), 10, 10, .3, -.1)
    k.turned("ruler", *here(-890, 700), 34, 5, .4, .05)
    k.turned("eraser", *here(-520, 660), 11, 5.5, 3, -.12)
    k.turned("lightwood", *here(-520, 660), 11, 5.5, .1, -.12)
    k.turned("graph", *here(620, 850), 26, 18, .2, .1)
    k.turned("sheet", *here(-560, 850), 24, 17, .2, -.08)
    for x, y, length, mat in ((-520, -760, 46, "yellow"), (640, -740, 30, "red"), (-700, 540, 34, "blue"), (640, 720, 30, "green")):
        cx, cy, cz = here(x, y)
        k.pencil_lying(cx, cy, cz, length, mat, 1.25)
    for x, y, mat in ((-960, 60, "red"), (-930, 100, "blue"), (900, -480, "purple"), (920, -430, "orange")):
        cx, cy, cz = here(x, y)
        k.rod("cream", cx, cy, cz + 1, 1.02, 7)
        k.rod(mat, cx, cy, cz + 1, 1, 9.5)
        k.rod(mat, cx + 5.4, cy, cz + 1, .6, 1.6)
    x, y, z = here(930, -120)
    k.cyl("teal", x, y, z, 7.5, 8)
    k.cyl("white", x, y, z + 7.7, 7.6, .5)
    k.cyl("darkwood", x, y, z + 8, 6.7, .25)
    k.turned("redblock", *here(-930, 330), 6, 6, 6, .4)
    k.turned("yellowblock", *here(-1000, 380), 6, 6, 6, -.3)


def shadows(k, layout):
    """The hall and the props, only as the shadows they cast."""
    standing = [("hall", layout["hall"])] + [(p["art"], p) for p in layout["props"]]
    draws = {name: runpy.run_path(str(HERE / "scenery" / f"{name}.py"))["draw"] for name in {n for n, _ in standing}}
    x0, y0, x1, y1 = plan.bounds("board")
    for name, at in standing:
        x, y = at["x"], at["y"] + plan.FRONT
        z = RISE if x0 < x < x1 and y0 < y < y1 else 0
        k.base = (x / PER, back(y, z), z)
        k.at(0, 0)
        before = len(k.solids)
        draws[name](k)
        for s in k.solids[before:]:
            s["cast_only"] = True


def main():
    k = Kit("ground")
    k.tag = "ground"
    city(k)
    on_the_desk(k)
    shadows(k, json.loads((HERE / "layout.json").read_text()))
    x0, y0, x1, y1 = plan.EDGE
    picture = paint(k.solids, x1 - x0, y1 - y0, -x0, -y0)
    save_flat(picture, HERE / "scenery/ground.png")


if __name__ == "__main__":
    main()
