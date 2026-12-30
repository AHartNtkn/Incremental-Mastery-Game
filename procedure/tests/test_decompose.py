"""procedure/decompose.py on a small made-up subject, and every problem of every subject played again."""
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "procedure"))
import decompose as D

SUBJECTS = sorted(p.parent for p in ROOT.glob("content/*/methods/methods.txt"))
BOARD = '''
class Board:
    def __init__(self): self.rows, self.shelf = {}, []
    def row(self, x): return self.rows.setdefault(x, {})
    def picture(self, x): return tuple(sorted(self.row(x).items()))
    def look(self, what, x, i=None):
        r = self.row(x)
        return r.get(i, 0) if what == "cell" else sum(1 for k in r if what == "row" or (k > i if what == "left" else k < i))
def eat(b, x, i): b.row(x).pop(i, None)
def fill(b, x, i): b.row(x)[i] = 1
MOVES = {"eat": ("empty a cell", eat, None), "fill": ("fill a cell", fill, None)}
def put(n): return {k: 1 for k in range(n)}
def read(b, x): return len(b.row(x))
def expected(task, given, want): return want
def problems():
    for n in range(1, 30):
        yield "empty", [n], {0: 0}, []
        yield "swap", [n, 0], {0: 0, 1: 1}, []
'''
METHODS = '''
task empty(X) "empty a row"
task swap(X, Y) "empty a row and fill another"
empty(X): walk(X, 0).
walk(X, i) when X[>i] = 0: eat(X, i).
walk(X, i) when X[>i] != 0: eat(X, i), walk(X, i+1).
swap(X, Y): walk(X, 0), fill(Y, 0).
'''


def subject(tmp_path, methods=METHODS):
    (tmp_path / "board.py").write_text(BOARD)
    (tmp_path / "methods.txt").write_text(methods)
    return tmp_path


def test_small_subject(tmp_path):
    W = D.build(subject(tmp_path))
    assert W["up"]["walk.2"] == {"walk.1", "eat"}
    assert W["up"]["swap.1"] == {"walk.1", "walk.2", "eat", "fill"}
    assert W["also"]["walk.2"] == ["empty"]            # a task that is only another skill gives it its name


def test_a_cue_nothing_answers_is_refused(tmp_path):
    with pytest.raises(AssertionError, match="0 rules answer walk"):
        D.build(subject(tmp_path, METHODS.replace("walk(X, i) when X[>i] = 0: eat(X, i).\n", "")))


def test_a_cue_two_rules_answer_is_refused(tmp_path):
    with pytest.raises(AssertionError, match="2 rules answer walk"):
        D.build(subject(tmp_path, METHODS.replace("when X[>i] = 0", "when X[>i] = 0 or X[>i] != 0")))


def test_a_wrong_result_is_refused(tmp_path):
    with pytest.raises(AssertionError, match="instead of"):
        D.build(subject(tmp_path, METHODS.replace("eat(X, i), walk(X, i+1)", "walk(X, i+1)")))


def test_repeated_steps_are_named_once():
    rules, tasks, _ = D.parse("a(X): p(X, 0), q(X, 1), r(X).\nb(Y, i): q(Y, i), p(Y, i), q(Y, i+1), r(Y).\nc(Z): p(Z, 3), q(Z, 4), r(Z), r(Z).")
    out = D.share(rules, tasks)
    group = next(r for r in out if r.head.name == "group1")
    assert [s.name for s in group.body] == ["p", "q", "r"]
    assert [str(r.body[-2 if r.head.name == "c" else -1]) for r in out[:3]] == ["group1(X, 0)", "group1(Y, i)", "group1(Z, 3)"]


@pytest.mark.parametrize("folder", SUBJECTS, ids=lambda p: p.parent.name)
def test_stored_problems_play_as_stored(folder):
    W = D.build(folder)
    skills = {s["id"]: s for s in json.loads((folder.parent / "dag.json").read_text())["nodes"]}
    stored = json.loads((folder / "problems.json").read_text())
    assert set(skills) == set(W["up"]) == set(stored)
    w, pruned = D.Worker(W["domain"], W["rules"]), {m for m, v in W["domain"].MOVES.items() if v[2]} | set(W["pruned"])
    for b, ps in stored.items():
        assert ps
        for p in ps:
            board = W["domain"].Board()
            board.rows = {r: {int(i): v for i, v in cells.items()} for r, cells in p["start"].items()}
            took, _ = w.do(board, p["do"], p["on"], [])
            gone = {r.id for r in W["rules"] if r.body} - set(skills)
            assert b in took and took - pruned - gone <= W["up"][b] | {b}
            assert {r: {str(i): v for i, v in board.picture(r)} for r in p["end"]} == p["end"]
