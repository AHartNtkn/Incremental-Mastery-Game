"""Give every skill without a plot a spot in its subject's town, and take back the plots of skills the graph no longer has.

    python3 game/tools/place_plots.py <subject>

The town's plan is already there (game/content/<subject>/town/layout.json): neighborhoods, each with its spots. A plot is one
spot given to one skill. This never moves a plot that stands. A new skill joins the neighborhood its plot already names, or
else the one where most of the skills it contains (dag.json `components`, then `prereqs`) have theirs, and takes that
neighborhood's free spot nearest the hall (one of its own `width`, if its plot names one). When there are several to place, the ones a player can reach soonest choose first,
so each neighborhood fills outward from the middle of the town. When that neighborhood is full, the skill takes the free spot
nearest the buildings of the skills it contains. A full neighborhood that its plot names stops it: its plan needs more spots.
"""
import json
import math
import random
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def soonest(nodes, orders=300):
    """Each skill's place in the order skills are learned, averaged over random orders that respect the prerequisites."""
    pick, total = random.Random(0), Counter()
    for _ in range(orders):
        waiting, known = set(nodes), set()
        for turn in range(len(nodes)):
            i = pick.choice(sorted(i for i in waiting if known.issuperset(nodes[i]["prereqs"])))
            waiting.remove(i)
            known.add(i)
            total[i] += turn
    return {i: total[i] / orders for i in nodes}


def place(layout, nodes):
    """The layout's plots with every skill of `nodes` placed; returns them, the ones placed and the ones dropped."""
    hoods = layout.get("neighborhoods", {})
    if not any(h.get("spots") for h in hoods.values()):
        raise SystemExit("this town has no plan yet: layout.json needs neighborhoods with spots")
    plots = {i: p for i, p in layout.get("plots", {}).items() if i in nodes}
    dropped = [i for i in layout.get("plots", {}) if i not in nodes]
    taken = {(p["x"], p["y"]) for p in plots.values() if "x" in p}
    new = [i for i in nodes if "x" not in plots.get(i, {})]
    when = soonest(nodes) if new else {}
    for i in sorted(new, key=lambda i: (when[i], i)):
        home, near = plots.get(i, {}).get("neighborhood"), None
        named = home
        for kin in ("components", "prereqs"):
            homes = Counter(plots[c]["neighborhood"] for c in nodes[i].get(kin, []) if c != i and "neighborhood" in plots.get(c, {}))
            home = home or (homes.most_common(1)[0][0] if homes else None)
            kins = [plots[c] for c in nodes[i].get(kin, []) if c != i and "x" in plots.get(c, {})]
            near = near or kins and (sum(p["x"] for p in kins) / len(kins), sum(p["y"] for p in kins) / len(kins))
        width = plots.get(i, {}).get("width")
        def spots(hs):
            return [s for h in hs for s in hoods[h]["spots"] if (s["x"], s["y"]) not in taken and width in (None, s.get("width"))]
        free, middle = spots([home] if home else hoods), (0, 0)
        if not free and not named:
            free, home, middle = spots(hoods), None, near or (0, 0)
        if not free:
            raise SystemExit(f"{i}: {home or 'the town'} has no free spot{f" {width} wide" if width else ""}; add some to its plan")
        spot = min(free, key=lambda s: (math.hypot(s["x"] - middle[0], s["y"] - middle[1]), s["x"]))
        home = home or next(h for h in hoods if spot in hoods[h]["spots"])
        taken.add((spot["x"], spot["y"]))
        plots[i] = {"x": spot["x"], "y": spot["y"], "neighborhood": home, **({"width": spot["width"]} if "width" in spot else {})}
    return plots, new, dropped


def main(subject):
    path = ROOT / "game/content" / subject / "town/layout.json"
    layout = json.loads(path.read_text())
    nodes = {n["id"]: n for n in json.loads((ROOT / "content" / subject / "dag.json").read_text())["nodes"]}
    layout["plots"], placed, dropped = place(layout, nodes)
    write(path, layout)
    print(f"placed {len(placed)}: {', '.join(placed) or 'none'}; dropped {len(dropped)}: {', '.join(dropped) or 'none'}")


def write(path, layout):
    """One spot, street or plot a line, so that a change to one reads as one."""
    def lines(v, depth):
        inside = list(v.values()) if isinstance(v, dict) else v if isinstance(v, list) else []
        if not any(isinstance(i, (dict, list)) for i in inside) or isinstance(v, list) and all(isinstance(i, list) for i in v):
            return json.dumps(v, ensure_ascii=False)
        items = [f"{json.dumps(k, ensure_ascii=False)}: {lines(i, depth + 1)}" for k, i in v.items()] if isinstance(v, dict) else [lines(i, depth + 1) for i in v]
        a, b = "{}" if isinstance(v, dict) else "[]"
        return a + "\n" + ",\n".join(" " * (depth + 1) + i for i in items) + "\n" + " " * depth + b
    path.write_text(lines(layout, 0) + "\n")


if __name__ == "__main__":
    main(sys.argv[1])
