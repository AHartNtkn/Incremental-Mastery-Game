"""Tests of game/tools/place_plots.py. Run: python3 -m pytest game/tools/test_place_plots.py"""
import importlib.util
import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("place_plots", HERE / "place_plots.py")
P = importlib.util.module_from_spec(spec)
spec.loader.exec_module(P)

TOWN = HERE.parent / "content/grade4/town/layout.json"
SKILLS = HERE.parents[1] / "content/grade4/dag.json"


def node(*prereqs):
    return {"prereqs": list(prereqs), "components": list(prereqs)}


def layout(plots):
    return {"neighborhoods": {"a": {"spots": [{"x": 10, "y": 0}, {"x": 30, "y": 0}]}, "b": {"spots": [{"x": -20, "y": 0}, {"x": -40, "y": 0}]}}, "plots": plots}


def test_a_new_skill_joins_its_kin_and_nothing_moves():
    old = {"k": {"x": -40, "y": 0, "neighborhood": "b"}, "gone": {"x": 10, "y": 0, "neighborhood": "a"}}
    plots, placed, dropped = P.place(layout(old), {"k": node(), "new": node("k")})
    assert plots == {"k": old["k"], "new": {"x": -20, "y": 0, "neighborhood": "b"}}
    assert (placed, dropped) == (["new"], ["gone"])


def test_a_skill_whose_kin_live_in_a_full_neighborhood_goes_to_the_nearest_free_spot():
    old = {"k": {"x": -20, "y": 0, "neighborhood": "b"}, "l": {"x": -40, "y": 0, "neighborhood": "b"}}
    plots, _, _ = P.place(layout(old), {"k": node(), "l": node(), "new": node("k")})
    assert plots["new"] == {"x": 10, "y": 0, "neighborhood": "a"}


def test_a_full_neighborhood_is_refused():
    full = {i: {"neighborhood": "a"} for i in "xyz"}
    try:
        P.place(layout(full), {i: node() for i in "xyz"})
    except SystemExit as e:
        assert "no free spot" in str(e)
    else:
        raise AssertionError("three skills on two spots")


def test_the_city_has_a_plot_on_a_spot_for_every_skill_and_streets_to_every_door():
    town, skills = json.loads(TOWN.read_text()), {n["id"] for n in json.loads(SKILLS.read_text())["nodes"]}
    spots = {(s["x"], s["y"]): h for h, v in town["neighborhoods"].items() for s in v["spots"]}
    assert set(town["plots"]) == skills
    assert len({(p["x"], p["y"]) for p in town["plots"].values()}) == len(skills)
    assert all(spots[p["x"], p["y"]] == p["neighborhood"] for p in town["plots"].values())
    beside = {}
    for a, b in town["streets"]["links"]:
        beside.setdefault(a, set()).add(b)
        beside.setdefault(b, set()).add(a)
    seen, queue = {0}, [0]
    while queue:
        for n in beside[queue.pop()] - seen:
            seen.add(n)
            queue.append(n)
    assert seen == set(range(len(town["streets"]["points"])))
    assert all(s["door"] in seen for h in town["neighborhoods"].values() for s in [*h["spots"], h["square"]])


def test_a_plot_takes_a_spot_of_its_own_width():
    town = {"neighborhoods": {"a": {"spots": [{"x": 10, "y": 0, "width": 8}, {"x": 30, "y": 0, "width": 12}]}}, "plots": {"k": {"neighborhood": "a", "width": 12}}}
    assert P.place(town, {"k": node()})[0]["k"] == {"x": 30, "y": 0, "neighborhood": "a", "width": 12}


def test_every_plot_in_the_city_is_as_wide_as_its_spot_and_nothing_stands_on_a_green():
    town = json.loads(TOWN.read_text())
    spots = {(s["x"], s["y"]): s["width"] for v in town["neighborhoods"].values() for s in v["spots"]}
    assert all(spots[p["x"], p["y"]] == p["width"] for p in town["plots"].values())
    for g in town["greens"]:
        assert g["w"] >= 80 and g["h"] >= 50
        for s in [*town["props"], *(s for v in town["neighborhoods"].values() for s in v["spots"])]:   # each stands 40 below its place
            assert not (abs(s["x"] - g["x"]) < g["w"] / 2 and abs(s["y"] + 40 - g["y"]) < g["h"] / 2), (s, g)


def test_neighbors_are_a_short_walk_apart():
    import heapq
    town = json.loads(TOWN.read_text())
    points, beside = town["streets"]["points"], {}
    for a, b in town["streets"]["links"]:
        d = ((points[a][0] - points[b][0]) ** 2 + (points[a][1] - points[b][1]) ** 2) ** .5
        beside.setdefault(a, []).append((b, d))
        beside.setdefault(b, []).append((a, d))
    def walk(start):
        far, queue = {start: 0}, [(0, start)]
        while queue:
            d, n = heapq.heappop(queue)
            for m, e in beside[n]:
                if d == far[n] and d + e < far.get(m, 1e9):
                    far[m] = d + e
                    heapq.heappush(queue, (d + e, m))
        return far
    for h in town["neighborhoods"].values():
        for s in h["spots"]:
            far = walk(s["door"])
            for t in h["spots"]:
                if abs(s["x"] - t["x"]) < 60 and abs(s["y"] - t["y"]) < 100:
                    assert far[t["door"]] < 420, (s, t, far[t["door"]])


def test_landmarks_and_the_widest_buildings_stand_in_view():
    """What hides in a landmark can be found, and what goes on before a wide building can be seen."""
    town = json.loads(TOWN.read_text())
    plots = town["plots"].values()
    before = lambda x, y, half: sum(max(0, min(half * 2, half + p["width"] * 5 - abs(p["x"] - x))) for p in plots if 0 < p["y"] - y < 75)
    marks = [p for p in town["props"] if p["art"].startswith("mark-")]
    assert len(marks) == len(town["neighborhoods"])
    for m in marks:
        assert not before(m["x"], m["y"], 17), m
    for p in plots:
        if p["width"] == 12:
            assert before(p["x"], p["y"], 60) <= 50, p
