"""The CHR dialect (procedure/chr) and procedure/decompose.py, on small programs."""
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "procedure"))
import decompose as D
from chr.cover import Free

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
def starts():
    for task, by in (("count", 1), ("twice", 2), ("back", -1)):
        for n in range(1, 8):
            def check(b, task=task, n=n, by=by):
                return None if b.signs.get(("out", 0)) == n + by else (task, n, b.signs.get(("out", 0)))
            yield task, [("cell", (0,)), (task, ("in", "out"))], [(("in", 0), n)], [], check
'''


def subject(tmp_path, program=PROGRAM):
    (tmp_path / "program.chr").write_text(program)
    (tmp_path / "problems.py").write_text(PROBLEMS)
    return tmp_path


def test_small_subject(tmp_path):
    W = D.build(subject(tmp_path))
    assert W["up"] == {"twice.1": set()}                                    # a fact is a card, not a skill
    assert [c["given"] + c["answer"] for c in W["cards"] if c["skills"]] == [[a, a + 1] for a in range(9)]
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
def starts():
    yield "six", [("six", ("k",))], [], [], lambda b: None if [m for m, a in zip(b.marks, b.alive) if a] == [("dime", ("k",))] else "no"
""")
    assert D.build(tmp_path)["up"] == {
        "nickel.1": set(), "penny.1": {"nickel.1"}, "group0.1": {"nickel.1", "penny.1"}, "six.1": {"group0.1", "nickel.1", "penny.1"}}


def test_rules_for_one_mark_that_write_the_same_are_one_piece():
    prog = D.parse("f(X, r), X[0] = 1 ==> g(X, Y), h(Y, r).\nf(Z, s), Z[0] = 2 ==> g(Z, W), h(W, s).\nf(X, r), X[0] = 3 ==> h(X, r).\ng(X, Y) ==> Y[0] = 0.\nh(X, r) ==> r = 1.")
    assert D.rule_ids(prog) == ["f.1", "f.1", "f.2", "g.1", "h.1"]


@pytest.mark.parametrize("folder", SUBJECTS, ids=lambda p: p.parent.name)
def test_the_stored_graph_is_current(folder):
    nodes = {n["id"]: n for n in json.loads((folder.parent / "dag.json").read_text())["nodes"]}
    assert {b: set(n["prereqs"]) for b, n in nodes.items()} == {b: set(p) for b, p in D.near(D.build(folder)["up"]).items()}


def test_a_skill_can_be_told_to_wait(tmp_path):
    folder = subject(tmp_path)
    (folder / "program.chr").write_text(PROGRAM.replace("back(X, Z), cell(i) ==> next(Z[i], X[i]).", "back(X, Z), cell(i) ==> next(Y[i], X[i]), next(V[i], Y[i]), next(Y[i], W[i]), next(V[i], Z[i])."))
    (folder / "problems.py").write_text(PROBLEMS.replace("range(1, 8)", "range(2, 8)") + 'LATER = {"twice.1": ["back.1"]}\n')
    assert D.build(folder)["up"]["twice.1"] == {"back.1"}


WORKED = """
facts next(a, b) for a in 0..8 where b = a + 1
facts two(a, b) for a in 0..7 where b = a + 2
addtwo(a, b) ==> next(a, c), next(c, b).
four(X, Z), cell(i) ==> two(X[i], Y[i]), two(Y[i], Z[i]).
ask addtwo(a -> b)
ask four(X -> Z)
"""


def test_a_fact_that_can_be_worked_out_stands_for_the_skill_that_does(tmp_path):
    (tmp_path / "program.chr").write_text(WORKED)
    (tmp_path / "problems.py").write_text("""
TASKS, PRUNE, KEEP = {"addtwo": "add two", "four": "add four"}, {"next": "assumed"}, {"addtwo.1"}
WORKED, CARDS = {"two:a": "addtwo"}, {"two:a": lambda a, b: a > 0}
def starts():
    for n in range(5):
        yield "addtwo", [("addtwo", (("in", 0), ("out", 0)))], [(("in", 0), n)], [], lambda b, n=n: None if b.signs["out", 0] == n + 2 else n
        yield "four", [("cell", (0,)), ("four", ("in", "out"))], [(("in", 0), n)], [], lambda b, n=n: None if b.signs["out", 0] == n + 4 else n
""")
    W = D.build(tmp_path)
    assert W["up"] == {"addtwo.1": set(), "four.1": {"addtwo.1"}}
    assert [(c["given"], c["skills"]) for c in W["cards"]] == [([a], ["addtwo.1"]) for a in range(1, 8)]


def test_shared_steps_keep_their_names():
    prog = D.parse("""
group3(X, Y) <=> f(X, Z), g(Z, Y).
group1(X) <=> h(X, r), X[1] = 0.
group2(X) <=> f(X, Z), group1(Z).
a(X, Y) ==> group3(X, Y), group2(X).
""")
    kept = D.keep_names(prog, ["group7(v0, v1) <=> g(v2, v1), f(v0, v2)", "group3(v0) <=> group9(v1), f(v0, v1)", "group9(v0) <=> v0[1] = 0, h(v0, v1)"])
    assert [r.head[0].rel for r in kept.rules] == ["group7", "group9", "group3", "a"]
    assert [i.rel for i in kept.rules[3].body] == ["group7", "group3"]


# the inputs that cover a program ----------------------------------------------------

COMPARE = """
facts order(a, b, c) for a in 0..9, b in 0..9 where c = '<' if a < b else '>' if a > b else '='
facts same(a, b) for a in ('<', '=', '>') where b = a
compare(X, Y, r) ==> at(X, Y, r, 1).
at(X, Y, r, i) ==> order(X[i], Y[i], c), then(X, Y, r, i, c).
then(X, Y, r, i, c), c != '=' ==> same(c, r).
then(X, Y, r, 0, c), c = '=' ==> same(c, r).
then(X, Y, r, i, c), c = '=', i != 0 ==> at(X, Y, r, i-1).
ask compare(X, Y -> r)
"""


def covering(program, marks, squares, takes=()):
    prog = D.parse(program)
    D.find_square_args(prog)
    d, left = D.inputs(squares, takes)
    return list(D.ways(D.Tracing(prog), marks, squares, d, left)), d, left


def two_numbers():
    free = Free(tuple(range(10)))
    return [((line, i), free) for line in "xy" for i in (1, 0)]


def test_one_input_for_each_way():
    """Comparing takes the way of the first pair of digits that differ, and whether it is smaller or larger makes no difference to these rules."""
    found, _, _ = covering(COMPARE, [("compare", ("x", "y", ("r", 0)))], two_numbers())
    first = lambda q: next((i for i in (1, 0) if q["x", i] != q["y", i]), None)
    assert len(found) == len({first(q) for q in found}) == 3


def test_conditions_leave_ways_out():
    """With x > y, the way that finds no difference can't happen."""
    takes = [({("x", 1): 10, ("x", 0): 1, ("y", 1): -10, ("y", 0): -1}, 0, ">")]
    found, _, _ = covering(COMPARE, [("compare", ("x", "y", ("r", 0)))], two_numbers(), takes)
    assert len(found) == 2
    assert all(q["x", 1] * 10 + q["x", 0] > q["y", 1] * 10 + q["y", 0] for q in found)


def every_use(prog, ids, marks, inputs_):
    """What the uses are when every input is tried."""
    b, out = D.Board(prog), set()
    for q in inputs_:
        out |= {(x, "F:" + a.split(":")[0] if ":" in a else a) for x, t in
                D.study(b, ids, [("", marks, list(q.items()), lambda _: None)]) for a in t}
    return out


LOOP = """
facts order(a, b, c) for a in 0..9, b in 0..9 where c = '<' if a < b else '>' if a > b else '='
facts less(a, b, c) for a in 0..9, b in 0..9 where c = a - b if a >= b else 0
facts next(a, b) for a in 0..9 where b = (a + 1) % 10
down(X, Y, r) ==> order(X[0], Y[0], c), turn(X, Y, r, c).
turn(X, Y, r, c), c = '<' ==> end(X, r).
turn(X, Y, r, c), c = '=' ==> r = 0.
turn(X, Y, r, c), c = '>' ==> less(X[0], Y[0], Z[0]), down(Z, Y, r).
end(X, r), X[0] != 9 ==> next(X[0], r).
end(X, r), X[0] = 9 ==> r = 0, never(X).
never(X) ==> mark(X).
ask down(X, Y -> r)
"""


def test_the_search_finds_exactly_the_uses_that_can_happen():
    """X is made smaller by Y as often as it goes. It can end at 9 only if Y is larger, which one digit never is."""
    from itertools import product
    prog = D.parse(LOOP)
    D.find_square_args(prog)
    ids, marks = D.rule_ids(prog), [("down", ("x", "y", ("r", 0)))]
    squares = [(("x", 0), Free(tuple(range(10)))), (("y", 0), Free(tuple(range(1, 10))))]
    d, left = D.inputs(squares)
    uses, b, n = D.Uses(prog, ids), D.Board(prog), 0
    for x in D.ways(D.Tracing(prog), marks, squares, d, left, uses):
        uses.saw(D.study(b, ids, [("", marks, D.filled(squares, x), lambda _: None)]))
        n += 1
    seen = every_use(prog, ids, marks, [{("x", 0): x, ("y", 0): y} for x, y in product(range(10), range(1, 10))])
    allowed = {(p, a) for p, r in uses.reach.items() for a in r}
    assert uses.open == allowed - seen and ("down.1", "never.1") in uses.open
    assert n < 60 and not uses.undecided


def test_a_search_that_stops_early_says_what_is_undecided():
    prog = D.parse(LOOP)
    D.find_square_args(prog)
    ids, marks = D.rule_ids(prog), [("down", ("x", "y", ("r", 0)))]
    squares = [(("x", 0), Free(tuple(range(10)))), (("y", 0), Free(tuple(range(1, 10))))]
    d, left = D.inputs(squares)
    uses = D.Uses(prog, ids)
    assert not list(D.ways(D.Tracing(prog), marks, squares, d, left, uses, 0))
    assert ("down.1", "never.1") in uses.undecided


def test_sets_of_inputs_against_a_plain_list():
    import random
    from itertools import product
    weights = {("x", 1): 10, ("x", 0): 1, ("y", 1): -20, ("y", 0): -3}
    for how in ("<", "<=", ">", ">=", "==", "!="):
        d, left = D.inputs(two_numbers(), [(weights, 7, how)])
        fits = lambda q: eval(f"{7 + sum(w * q[s] for s, w in weights.items())} {how} 0")
        every = [q for q in (dict(zip(d.order, v)) for v in product(range(10), repeat=4)) if fits(q)]
        assert d.count(left)[0] == len(every)
        drawn = d.sample(left, random.Random(1), 50)
        assert len(drawn) == min(50, len(every)) and all(map(fits, drawn))


def test_covering_finds_a_rare_mistake(tmp_path):
    """One pair of numbers in ten thousand gets a wrong answer. A random choice would miss it."""
    program = COMPARE.replace("compare(X, Y, r) ==>", """compare(X, Y, r), X[1] = 4, X[0] = 7, Y[1] = 1, Y[0] = 3 ==> r = '='.
compare(X, Y, r), X[1] != 4 ==> at(X, Y, r, 1).
compare(X, Y, r), X[1] = 4, X[0] != 7 ==> at(X, Y, r, 1).
compare(X, Y, r), X[1] = 4, X[0] = 7, Y[1] != 1 ==> at(X, Y, r, 1).
compare(X, Y, r), X[1] = 4, X[0] = 7, Y[1] = 1, Y[0] != 3 ==>""")
    (tmp_path / "program.chr").write_text(program)
    (tmp_path / "problems.py").write_text("""
from chr.cover import Free
TASKS, PRUNE = {"compare": "compare"}, {}
def check(b):
    x, y = (b.signs[n, 1] * 10 + b.signs[n, 0] for n in "xy")
    right = "<" if x < y else ">" if x > y else "="
    return None if b.signs["r", 0] == right else (x, y)
def starts():
    yield "compare", [("compare", ("x", "y", ("r", 0)))], [((n, i), Free(tuple(range(10)))) for n in "xy" for i in (1, 0)], [], check
""")
    with pytest.raises(AssertionError, match=r"wrong answer: \(47, 13\)"):
        D.build(tmp_path)


def test_inputs_left_over_are_listed():
    prog = D.parse(LOOP)
    D.find_square_args(prog)
    ids, marks = D.rule_ids(prog), [("down", ("x", "y", ("r", 0)))]
    squares = [(("x", 0), Free(tuple(range(10)))), (("y", 0), Free(tuple(range(1, 10))))]
    d, left = D.inputs(squares)
    uses = D.Uses(prog, ids)
    assert list(D.ways(D.Tracing(prog), marks, squares, d, left, uses, 0, 90)) == []
    listed = [(x["x", 0], x["y", 0]) for _, xs in uses.rest for x in xs]
    assert sorted(listed) == [(x, y) for x in range(10) for y in range(1, 10)]


def test_signs_are_followed_from_rule_to_rule():
    """The digit K is always 2 or 3, so the rule for 5 is never used, which running can't prove."""
    prog = D.parse("""
facts next(a, b) for a in 0..8 where b = a + 1
go(X, r) ==> K[0] = 2, K[1] = '_', try(X, K, r).
try(X, K, r), K[0] = 2, K[1] = '_' ==> next(K[0], L[0]), L[1] = '_', try(X, L, r).
try(X, K, r), K[0] = 3 ==> r = 0.
try(X, K, r), K[0] = 5 ==> r = 1.
try(X, K, r), K[1] != '_' ==> r = 1.
ask go(X -> r)
""")
    D.find_square_args(prog)
    assert D.Uses(prog, D.rule_ids(prog)).reach["go.1"] == {"go.1", "try.1", "try.2", "F:next"}
