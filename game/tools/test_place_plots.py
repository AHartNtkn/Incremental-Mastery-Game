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
