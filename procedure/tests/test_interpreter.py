"""The interpreter does what procedure/formal-definition.md says, tried on the document's own example and on files it must refuse."""
import random
import sys
from itertools import product
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
from interpreter import Refused, Subject, right, same_answers, stuck  # noqa: E402

TEXT = (HERE / "examples/counting.txt").read_text()
COUNTING = Subject(TEXT)
FACT = "rule c : +, next(c, q), above(p, q), p : 5, q : 2, e : =, next(e, o) => o : 7\n"


def problem(i, j):
    return {"r1c2": str(i), "r2c1": "+", "r2c2": str(j), "r3c1": "="}


def out(f):
    return f.get("r3c2")


def test_the_example():
    assert len(COUNTING.program) == 91
    f, n = problem(5, 2), 0
    while moves := list(COUNTING.moves(f)):
        assert len(moves) == 1
        f, n = moves[0][2], n + 1
    assert n == 3
    assert f == problem(5, 2) | {"r1c3": "6", "r1c4": "7", "r2c3": "1", "r2c4": "0", "r3c2": "7"}
    assert COUNTING.answers(problem(5, 2), out) == {"7"}


def test_the_questions():
    X = [problem(i, j) for i, j in product(range(10), repeat=2) if i + j < 10]
    spec = lambda x: {str(int(x["r1c2"]) + int(x["r2c2"]))}
    assert right(COUNTING, X, out, spec)
    assert not right(COUNTING, X, out, lambda x: {"7"})
    assert not any(stuck(COUNTING, x, out) for x in X)
    assert stuck(COUNTING, problem(9, 9), out)
    more = Subject(TEXT + FACT)
    assert len(more.program) == 92 and same_answers(COUNTING, more, X, out)
    wrong = Subject(TEXT + FACT.replace("o : 7", "o : 8"))
    assert wrong.answers(problem(5, 2), out) == {"7", "8"} and not same_answers(COUNTING, wrong, X, out)


@pytest.mark.parametrize("line", [
    "rule c = count(D, t), c : + => c : +", "rule c : x => c : +", "rule c : + => q : 1", "rule c : + =>", "rule c : +, q != c, row(c, q) => q : 1",
    "rule row(c) => c : 1", "rule left(c, q) => c : 1", "rule c : + => c : 1+1", "rule c : {j} => c : 1", "for j in 0..9", "holds row r1c1",
    "holds row r1c1 r9c9", "cell a 0.5,0.5 : 0,0 1,0 1,1 0,1", "cell a 11.5,0.5 : 11,0 12,0 12,1 11,1", "symbols 5\u200b", "symbols x,", "rule c : +, d\u200b : + => c : +", "rule c : +, row(c, q) => row(c, q)", "rule c : + => c : + => c : 1", "holds", "sheet ١ ١", "sheet 5 5", "relation row 2"])
def test_refused(line):
    with pytest.raises(Refused):
        Subject(TEXT + line + "\n")


def test_any_symbol():
    s = Subject("sheet 2 1\ncell a 0.5,0.5 : 0,0 1,0 1,1 0,1\ncell b 1.5,0.5 : 1,0 2,0 2,1 1,1\nsymbols ( ) , : => 1,000 7:30 f(x)\nrelation n 2\nholds n a b\n"
                + "".join(f"rule p : {x}, n(p, q) => q : {y}\n" for x, y in (("(", ")"), (",", ":"), ("=>", "=>"), ("1,000", "7:30"), ("7:30", "f(x)"))))
    for x, y in (("(", ")"), (",", ":"), ("=>", "=>"), ("1,000", "7:30"), ("7:30", "f(x)")):
        assert [g for _, _, g in s.moves({"a": x})] == [{"a": x, "b": y}]


def test_the_page_is_only_read():
    def scribble(f):
        f["r1c1"] = "1"
    with pytest.raises(TypeError):
        COUNTING.answers(problem(1, 1), scribble)
    with pytest.raises(Refused):
        COUNTING.filling([("r1c1", "1"), ("r1c1", "2")])
    with pytest.raises(Refused):
        same_answers(COUNTING, Subject(TEXT.replace("holds next r1c1 r1c2\n", "")), [], out)


@pytest.mark.parametrize("cell, fine", [
    ("0.5,0.5 : 0,0 1,0 1,1 0,1", True), ("0.5,0.5 : 0,0 0.9,0 0.9,1 0,1", False), ("2,0.5 : 0,0 1,0 1,1 0,1", False),
    ("1,1 : 0,0 2,2 2,0 0,2", False), ("0.5,0.5 : 0,0 3,0 3,1 1,1 1,3 0,3", True), ("2,2 : 0,0 3,0 3,1 1,1 1,3 0,3", False),
    ("0.5,0.5 : 0,0 1,0 1,0.5 1,1 0,1", True), ("0.5,0.5 : 0,0 1,0", False)])
def test_cells(cell, fine):
    text = f"sheet 5 5\ncell a {cell}\n"
    if fine:
        Subject(text)
    else:
        with pytest.raises(Refused):
            Subject(text)


def test_overlap():
    ell = "cell a 0.5,0.5 : 0,0 3,0 3,1 1,1 1,3 0,3\n"
    Subject("sheet 5 5\n" + ell + "cell b 1.5,1.5 : 1,1 2,1 2,2 1,2\n")          # in the corner of the L, sharing two sides
    for b in ("0.7,1.5 : 0.2,1 1.2,1 1.2,2 0.2,2", "0.5,0.5 : 0,0 1,0 1,1 0,1", "2,2 : 0,0 4,0 4,4 0,4"):
        with pytest.raises(Refused):
            Subject("sheet 5 5\n" + ell + f"cell b {b}\n")


def brute(subject, f):
    """Every move, found by trying every rule on all cells"""
    for r in subject.program:
        vs = sorted(r.variables)
        for cs in product(subject.cells, repeat=len(vs)):
            g = subject.move(r, dict(zip(vs, cs)), f)
            if g is not None:
                yield r, frozenset(zip(vs, cs)), frozenset(g.items())


def test_every_move_is_found():
    """On small random subjects, where a variable can occur twice and two variables can be the same cell"""
    r, found = random.Random(1), 0
    cells = [f"c{i}" for i in range(4)]
    for _ in range(300):
        text = "sheet 4 1\n" + "".join(f"cell c{i} {i}.5,0.5 : {i},0 {i + 1},0 {i + 1},1 {i},1\n" for i in range(4)) + "symbols a b\nrelation P 2\nrelation R 1\nrelation T 3\n"
        for name, m in (("P", 2), ("R", 1), ("T", 3)):
            text += "".join(f"holds {name} {' '.join(r.choice(cells) for _ in range(m))}\n" for _ in range(5))
        for _ in range(3):
            some = [r.choice([f"{r.choice('uvw')} : {r.choice('ab')}", f"P({r.choice('uvw')}, {r.choice('uvw')})", f"R({r.choice('uvw')})", "T(u, v, w)"]) for _ in range(r.randrange(1, 4))]
            inside = [v for v in "uvw" if any(v in c.replace("P", "") for c in some)]
            text += f"rule {', '.join(some)} => {', '.join(f'{r.choice(inside)} : {r.choice("ab")}' for _ in range(r.randrange(1, 3)))}\n"
        s = Subject(text)
        f = {c: r.choice("ab") for c in cells if r.random() < 0.5}
        got = [(q, frozenset(t.items()), frozenset(g.items())) for q, t, g in s.moves(f)]
        assert len(got) == len(set(got)) and set(got) == set(brute(s, f))
        found += len(got)
    assert found > 300


def test_locked():
    """procedure/interpreter.lock says when these two files may change"""
    import hashlib
    lock = [line.split() for line in (HERE / "interpreter.lock").read_text().splitlines() if line.startswith("locked ")]
    hashes = [hashlib.sha256((HERE / name).read_bytes()).hexdigest() for name in ("formal-definition.md", "interpreter.py")]
    assert lock[-1][3:] == hashes, "changed without permission: read procedure/interpreter.lock"
    definitions = [line[3] for line in lock]
    assert len(set(definitions)) == len(definitions), "the interpreter changes only together with the definition"
