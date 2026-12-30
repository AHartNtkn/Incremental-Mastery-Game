"""The CHR dialect (procedure/chr) and procedure/decompose.py, on small programs, and every stored problem done again."""
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "procedure"))
import decompose as D

SUBJECTS = sorted(p.parent for p in ROOT.glob("content/*/methods/program.chr"))
PROGRAM = '''
facts next(a, b) for a in 0..8 where b = a + 1
facts same(a, b) for a in 0..9 where b = a
count(X, Z), cell(i) ==> next(X[i], Z[i]).
twice(X, Z) ==> count(X, Y), count(Y, Z).
back(X, Z), cell(i) ==> next(Z[i], X[i]).
ask count(X -> Z)
ask twice(X -> Z)
ask back(X -> Z)
'''
PROBLEMS = '''
TASKS = {"count": "count on", "twice": "count on twice", "back": "count back"}
PRUNE = {}
def problems():
    for task, by in (("count", 1), ("twice", 2), ("back", -1)):
        for n in range(1, 8):
            def check(b):
                return None if b.signs.get(("out", 0)) == n + by else (task, n, b.signs.get(("out", 0)))
            yield task, [("cell", (0,)), (task, ("in", "out"))], [(("in", 0), n)], check
'''


def subject(tmp_path, program=PROGRAM):
    (tmp_path / "program.chr").write_text(program)
    (tmp_path / "problems.py").write_text(PROBLEMS)
    return tmp_path


def test_small_subject(tmp_path):
    W = D.build(subject(tmp_path))
    assert W["up"] == {"next:a": set(), "next:b": set(), "twice.1": {"next:a"}}
    assert W["also"] == {"next:a": ["count"], "next:b": ["back"]}          # a task that is one skill gives it its name


def test_a_wrong_answer_is_refused(tmp_path):
    with pytest.raises(AssertionError, match="wrong answer"):
        D.build(subject(tmp_path, PROGRAM.replace("count(Y, Z).", "count(X, Z).")))


def test_a_square_holds_one_value(tmp_path):
    with pytest.raises(AssertionError, match="holds"):
        D.build(subject(tmp_path, PROGRAM.replace("count(X, Y), count(Y, Z).", "Z[0] = 1, Z[0] = 2.")))


def test_the_dialect_takes_a_diagram():
    """Points and circles, with no squares at all: the marks are the relations of a constraint diagram."""
    prog = D.parse("""
circle(C, A, P), on(Q, C) ==> equal(A, P, A, Q).
equal(A, B, C, D) \\ equal(A, B, C, D) <=> true.
equal(A, B, C, D) ==> equal(C, D, A, B).
equal(A, B, C, D), equal(C, D, E, F) ==> equal(A, B, E, F).
on(P, C), on(P, D) ==> C != D | meet(P, C, D).
meet(P, C, D), wanted(R) ==> found(R, P).
found(R, P) ==> entry(R, P).
""")
    D.find_square_args(prog)
    b = D.Board(prog).run([("circle", ("c", "a", "p")), ("circle", ("d", "b", "q")), ("on", ("x", "c")), ("on", ("x", "d")),
                           ("on", ("y", "c")), ("wanted", ("r",))], [])
    assert ("entry", ("r", "x")) in b.marks and ("entry", ("r", "y")) not in b.marks
    assert ("equal", ("a", "x", "a", "y")) in b.marks          # through a, p


def run(program, marks):
    prog = D.parse(program)
    D.find_square_args(prog)
    b = D.Board(prog).run(marks, [])
    return sorted(m for m, alive in zip(b.marks, b.alive) if alive)


def test_simpagation_and_guards():
    assert run("""
leq(A, B) \\ leq(A, B) <=> true.
leq(A, B) <=> A = B | true.
leq(A, B), leq(B, C) ==> leq(A, C).
""", [("leq", tuple(x)) for x in ("ab", "bc", "cd", "cc")]) == \
        [("leq", tuple(x)) for x in ("ab", "ac", "ad", "bc", "bd", "cd")]
    assert run("best(n) \\ best(m) <=> n >= m | true.", [("best", (n,)) for n in (3, 8, 5, 8)]) == [("best", (8,))]


COINS = """
penny(K), penny(K), penny(K) <=> nickel(K).
nickel(K), nickel(K) <=> dime(K).
six(K) <=> three(K), three(K).
three(K) <=> penny(K), penny(K), penny(K).
ask six(K)
"""


def test_a_program_that_uses_constraints_up():
    """The store is a multiset, and unfolding and sharing keep the number of each constraint."""
    prog = D.parse(COINS)
    for p in (prog, D.unfold(prog), D.share(D.unfold(prog))):
        assert run("".join(D.show(r) + ".\n" for r in p.rules), [("six", ("k",))]) == [("dime", ("k",))]


def test_the_decomposition_of_a_program_that_uses_constraints_up(tmp_path):
    (tmp_path / "program.chr").write_text(COINS)
    (tmp_path / "problems.py").write_text("""
TASKS, PRUNE = {"six": "six"}, {}
def problems():
    yield "six", [("six", ("k",))], [], lambda b: None if [m for m, a in zip(b.marks, b.alive) if a] == [("dime", ("k",))] else "no"
""")
    assert D.build(tmp_path)["up"] == {
        "nickel.1": set(), "penny.1": {"nickel.1"}, "group0.1": {"nickel.1", "penny.1"}, "six.1": {"group0.1", "nickel.1", "penny.1"}}


def test_rules_for_one_mark_that_write_the_same_are_one_piece():
    prog = D.parse("f(X, r), X[0] = 1 ==> g(X, Y), h(Y, r).\nf(Z, s), Z[0] = 2 ==> g(Z, W), h(W, s).\nf(X, r), X[0] = 3 ==> h(X, r).\ng(X, Y) ==> Y[0] = 0.\nh(X, r) ==> r = 1.")
    assert D.rule_ids(prog) == ["f.1", "f.1", "f.2", "g.1", "h.1"]


@pytest.mark.parametrize("folder", SUBJECTS, ids=lambda p: p.parent.name)
def test_stored_files_are_current_and_replay(folder):
    W = D.build(folder)
    nodes = {n["id"]: n for n in json.loads((folder.parent / "dag.json").read_text())["nodes"]}
    stored = json.loads((folder / "problems.json").read_text())
    assert {b: set(n["prereqs"]) for b, n in nodes.items()} == {b: set(p) for b, p in D.near(W["up"]).items()}
    assert set(stored) == set(nodes) and all(stored.values())
    # A stored problem, put on a board of its own with nothing else, comes out as stored.
    b = D.Board(W["prog"])
    for ps in stored.values():
        for p in ps:
            args = tuple(tuple(a) if isinstance(a, list) else a for a in p["on"])
            squares = [((r, int(i)), v) for r, cells in p["start"].items() for i, v in cells.items()]
            b.run([*((r, tuple(a)) for r, *a in p["given"]), (p["do"], args)], squares)
            assert sum(m[0] == "entry" for m in b.marks) == len(p["made"]), p      # possibly none: no more pairs
            for r, cells in p["end"].items():
                for i, v in cells.items():
                    assert b.signs[r, int(i)] == v, p
