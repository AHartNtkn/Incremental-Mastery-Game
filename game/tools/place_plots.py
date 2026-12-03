"""Give every DAG node without a plot a place in its subject's town, and drop the plots of nodes the DAG no
longer has (game/content/<subject>/town/layout.json).

    python3 game/tools/place_plots.py <subject>

The layout is a chosen input (design.md, the player's screen: the layout is ours), seeded once by
seed_layout.py; this tool keeps it whole when the DAG grows or is recut, without moving any plot that
stands. The game refuses a plot for a node the DAG lacks (game/TOWN.md), so those go. A new node takes
the free cell of seed_layout's grid nearest the middle of the plots of its components (the skills its
work calls, dag.json `components`), so a composite skill stands among the buildings of the skills it
puts together, as seed_layout groups a district; a node none of whose components stands yet takes the
free cell nearest the hall. Nodes are placed shallowest first (seed_layout's depth), so each one's
components are already placed where they can be. A cell is free when no plot stands on it.
"""
import json, math, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from seed_layout import DX, DY, R_INNER, SQUASH   # noqa: E402  the one grid every plot stands on

ROOT = Path(__file__).resolve().parents[2]


def main(subject: str) -> None:
    dag = json.loads((ROOT / "content" / subject / "dag.json").read_text())
    path = ROOT / "game" / "content" / subject / "town" / "layout.json"
    layout = json.loads(path.read_text())
    nodes = {n["id"]: n for n in dag["nodes"]}
    plots = {k: v for k, v in layout["plots"].items() if k in nodes}
    dropped = sorted(set(layout["plots"]) - set(plots))
    depth: dict = {}

    def deep(i):
        if i not in depth:
            depth[i] = 1 + max((deep(q) for q in nodes[i].get("prereqs", []) if q in nodes), default=-1)
        return depth[i]

    taken = {(v["x"], v["y"]) for v in plots.values()}
    n = int(math.sqrt(len(nodes))) + 10
    cells = []
    for row in range(-n, n + 1):
        for col in range(-n, n + 1):
            x, y = round((col + (row % 2) / 2) * DX), round(row * DY)
            if math.hypot(x, y / SQUASH) >= R_INNER and (x, y) not in taken:
                cells.append((x, y))
    placed = []
    for i in sorted((i for i in nodes if i not in plots), key=lambda i: (deep(i), i)):
        near = [plots[c] for c in nodes[i].get("components", []) if c in plots]
        cx = sum(p["x"] for p in near) / len(near) if near else 0.0
        cy = sum(p["y"] for p in near) / len(near) if near else 0.0
        best = min(cells, key=lambda c: (math.hypot(c[0] - cx, (c[1] - cy) / SQUASH), math.hypot(c[0], c[1] / SQUASH), c))
        cells.remove(best)
        plots[i] = {"x": best[0], "y": best[1]}
        placed.append(i)
    layout["plots"] = plots      # standing plots keep their order, new ones follow
    path.write_text(json.dumps(layout, indent=1) + "\n")
    print(f"{path}: placed {len(placed)} ({', '.join(placed)}); dropped {len(dropped)} ({', '.join(dropped)})")


if __name__ == "__main__":
    main(sys.argv[1])
