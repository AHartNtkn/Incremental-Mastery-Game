"""Seed a subject's town layout (game/content/<subject>/town/layout.json) from its DAG.

    python3 game/tools/seed_layout.py <subject>

A starting point for the authored layout (decision 2026-11-23 "Fixed, authored town layout"), written once and
then edited by hand like any chosen input; it refuses to overwrite an existing layout.json. The town is a disc
of plots on an offset grid around the hall (the cells nearest the hall, so spacing is even), cut into one sector per district: the units' id prefix (`pv`, `frac`, ...). A composite
node (an id with no dot, a problem family) joins the district of the prefix most of its components share.
Within a sector, nodes take the cells nearest the hall in order of their depth in the DAG (the longest chain
of prerequisites below them), so the first lessons are built beside the hall and the town grows outward. Spacing leaves room for a building with all its upgrades
(game/TOWN.md: x within ±60, y within -95..34).
"""
import json, math, sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DX, DY = 135.0, 115.0   # grid spacing: room for a building and all its upgrades side by side and row on row
R_INNER = 200.0         # no plot nearer the hall than this, clear of the hall and the wonder
SQUASH = 0.8            # the disc is drawn a little flattened, as the town is seen at a slant


def main(subject: str) -> None:
    dag = json.loads((ROOT / "content" / subject / "dag.json").read_text())
    out = ROOT / "game" / "content" / subject / "town" / "layout.json"
    if out.exists():
        sys.exit(f"{out} exists; edit it by hand (this tool only seeds a layout)")
    nodes = dag["nodes"]
    prefix = lambda i: i.split(".")[0]
    steps = defaultdict(list)
    fams = defaultdict(list)
    for n in nodes:
        if "." in n["id"]:
            steps[prefix(n["id"])].append(n["id"])
    for n in nodes:
        if "." not in n["id"]:
            comps = [prefix(c) for c in n.get("components", []) if "." in c]
            home = Counter(comps).most_common(1)[0][0] if comps else n["id"]
            fams[home].append(n["id"])
    prereqs = {n["id"]: n.get("prereqs", []) for n in nodes}
    depth: dict = {}
    def deep(i):
        if i not in depth:
            depth[i] = 1 + max((deep(q) for q in prereqs.get(i, []) if q in prereqs), default=-1)
        return depth[i]
    districts = sorted(set(steps) | set(fams), key=lambda p: (-(len(steps[p]) + len(fams[p])), p))
    # Interleave big and small districts around the circle so no side is crowded.
    order = [p for pair in zip(districts[: (len(districts) + 1) // 2], reversed(districts[(len(districts) + 1) // 2 :])) for p in pair]
    order = list(dict.fromkeys(order + districts))
    # The cells: an offset grid, nearest the hall first (distance measured on the unflattened disc).
    cells, n = [], int(math.sqrt(len(nodes))) + 6
    for row in range(-n, n + 1):
        for col in range(-n, n + 1):
            x, y = (col + (row % 2) / 2) * DX, row * DY
            if math.hypot(x, y / SQUASH) >= R_INNER:
                cells.append((x, y))
    cells.sort(key=lambda c: (math.hypot(c[0], c[1] / SQUASH), math.atan2(c[1], c[0])))
    cells = sorted(cells[: len(nodes)], key=lambda c: math.atan2(c[1], c[0]))
    # Every district takes a run of cells by angle (a sector); within it, the shallowest nodes get the cells nearest the hall.
    plots, at = {}, 0
    for p in order:
        members = sorted(fams[p] + steps[p], key=lambda i: (deep(i), i))
        mine = sorted(cells[at : at + len(members)], key=lambda c: math.hypot(c[0], c[1] / SQUASH))
        at += len(members)
        for nid, (x, y) in zip(members, mine):
            plots[nid] = {"x": round(x), "y": round(y)}
    layout = {"hall": {"x": 0, "y": 0}, "wonder": {"x": 0, "y": -130}, "plots": plots}
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(layout, indent=1) + "\n")
    print(f"{out}: {len(plots)} plots in {len(order)} districts")


if __name__ == "__main__":
    main(sys.argv[1])
