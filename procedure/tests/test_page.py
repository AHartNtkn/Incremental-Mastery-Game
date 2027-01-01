"""The arithmetic page program gives the right answer to every kind of problem in problems.py.

No move changes a symbol, and solve() raises Clash if two moves disagree. So if it ends with the right answer, every other order of
moves leads there too, and nothing else can stand where the answer is read.

python3 procedure/tests/test_page.py [how many problems of each kind] [tasks ...]"""
import random
import sys
from collections import Counter, defaultdict
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "procedure"), str(ROOT / "content/grade4/methods")]
import problems as P  # noqa: E402
from chr.cover import filled, inputs  # noqa: E402
from page import count, parse, program, solve  # noqa: E402

PROGRAM = parse((ROOT / "content/grade4/methods/arithmetic.page").read_text())
SIGN = {"add": "+", "subtract": "-", "multiply": "*", "divide": "/", "compare": "<>"}


def put(row, column, signs):
    return {(row, column + i): str(s) for i, s in enumerate(signs)}


def number(row, text):
    """A number with its ones in column 7"""
    whole, point, part = str(text).partition(".")
    return put(row, 1, whole.rjust(7, "_") + (f".{part}_" if point else "_"))


def read(page, row):
    """The number in a row, or None as long as a cell of it is missing"""
    text = "".join(page.get((row, c), " ") for c in range(1, 9))
    if text[-1] == ".":
        text += "".join(page.get((row, c), " ") for c in (9, 10))
    return None if " " in text else text.strip("_")


def digits():
    """(task, problem, how to read the answer, the right answer) for the facts, worked out"""
    for a in range(10):
        for b in range(10):
            yield "sumof", [a, "+", b, "="], lambda p: p.get((0, 4), "") + p.get((0, 5), ""), f"{a + b:02}"
            yield "timesof", [a, "*", b, "="], lambda p: p.get((0, 4), "") + p.get((0, 5), ""), f"{a * b:02}"
            yield "missing", [a, "+", "?", "=", None, b], lambda p: p.get((0, 4), "") + p.get((1, 2), ""), f"{int(a > b)}{(b - a) % 10}"
            for d in range(a + 1, 10):
                yield "fitsin", [a, b, "/", d, "="], lambda p: p.get((0, 5)), str((10 * a + b) // d)


def page_of(task, givens):
    """The problem, and how to read the answer: a list of numbers, or one symbol"""
    def rows(*wanted):
        return lambda p: [read(p, r) for r in wanted]
    if task in SIGN:
        x, y = givens
        page = {**number(0, x), (1, 0): SIGN[task], **number(1, y)}
        return page, {"compare": lambda p: p.get((2, 0)), "divide": rows(2, 4)}.get(task, rows(2))
    page = {(0, 0): task}
    if task in ("worth", "round"):
        return page | number(1, givens[0]) | {(2, 7 - givens[1]): "^"}, rows(3)
    if task in ("symmetric", "mirror"):
        for r, (left, right) in enumerate(givens, 1):
            page |= put(r, 5, [*right, "_"]) if left is None else put(r, 4 - len(left), ["_", *reversed(left), *right, "_"])
        if task == "symmetric":
            return page, lambda p: p.get((5, 0))
        return page, lambda p: [[p.get((r, 4 - i)) for i in range(len(right))] for r, (_, right) in enumerate(givens, 1)]
    if task == "foursides":
        return page | put(1, 1, givens[0]) | put(2, 1, givens[1]) | put(3, 1, givens[2]), lambda p: p.get((4, 0))
    if task == "value":
        return page | put(1, 1, ["_", *givens[0], "_"]), rows(2)
    if task == "repeating":
        return page | put(1, 1, [*givens[0], "_"]) | number(2, givens[1]) | number(3, givens[2]), lambda p: p.get((4, 0))
    if task == "buildplot":
        n = len(givens[1])
        return (page | put(1, 1, [*givens[0], "_"]) | put(2, 1, [*givens[1], "_"]),
                lambda p: ["".join(p.get((3, i), " ") for i in range(n, 0, -1)) + ("" if (3, n + 1) in p else " ")])
    if task in ("plotrange", "plottotal"):
        page |= put(1, 1, [*givens[0], "_"]) | put(2, 1, [*givens[1], "_"])
        return (page, rows(3)) if task == "plotrange" else (page | number(3, givens[2]), rows(4, 5))
    if task == "unknown":
        a, s, b, c = (["?"] if g == ["?"] else g for g in givens)
        show_ = lambda g: "?" if g == ["?"] else g
        return page | number(1, show_(a)) | {(1, 9): s} | number(2, show_(b)) | number(3, c), rows(4)
    if task in ("tosmaller", "tolarger"):
        n, u, v = givens
        return page | number(1, n) | {(2, 0): "unit", (2, 9): u, (2, 10): v}, rows(3, 4) if task == "tolarger" else rows(3)
    if task == "joinunits":
        w, a, u, v = givens
        return page | number(1, w) | number(2, a) | {(3, 0): "unit", (3, 9): u, (3, 10): v}, rows(4)
    if task == "missingangle":
        t, a, b = givens
        return page | {(1, 0): "turn", (1, 9): t} | number(2, a) | number(3, b), rows(4)
    for r, g in enumerate(givens, 1):
        page |= number(r, g)
    n = len(givens) + 1
    if task == "fromdecimal":
        return page, rows(2, 4)
    if task == "factors":
        def pairs(p):
            if p.get((1, 9)) != "done":
                return None
            return sorted((int(p.get((r, 9), -1)), int(read(p, r) or -1)) for r in range(2, 11) if p.get((r, 0)) == "y")
        return page, pairs
    if task == "expanded":
        return page, lambda p: None if None in (out := [read(p, r) for r in range(2, 9)]) else sorted(int(x) for x in out if x)
    if task in P.ONE:
        return page, lambda p: p.get((n, 0))
    return page, rows(*range(n, n + 1 + (task in P.TWO)))


def problems(only=()):
    """(number, task, givens, conditions) of every kind"""
    for i, (task, givens, takes) in enumerate(P.kinds()):
        if not only or task in only:
            yield i, task, givens, takes


# Cases that a few random problems can miss: (task, what is given)
RARE = [("compare", ("3.40", "3.4")), ("compare", ("20.70", "20.7")), ("divide", ("950", "210")), ("lowest", ("11", "33")),
        ("lowest", ("26", "39")), ("lowest", ("77", "100")), ("symmetric", (("ox", "ox"),) * 4), ("prime", ("97",)), ("prime", ("49",)),
        ("factors", ("36",)), ("factors", ("81",)), ("factors", ("72",)), ("multiple", ("96", "6")), ("multiply", ("103", "20")),
        ("multiply", ("12", "307")), ("addmixed", tuple("23145")), ("addmixed", tuple("21125")), ("subtractmixed", tuple("52145")),
        ("comparefractions", tuple("2334")), ("comparefractions", tuple("3423")), ("comparefractions", tuple("2436"))]


def right(task, shown):
    """The answer, found without the program"""
    after = max((len(x.partition(".")[2]) for x in shown if isinstance(x, str)), default=0)
    values = [P.Fraction(x) if isinstance(x, str) and "." in x else int(x) if isinstance(x, str) and x.isdigit() else x for x in shown]
    if task == "fromdecimal":
        return [str(int(values[0] * 10 ** after)), str(10 ** after)]
    want = [P.point(sum(values), after)] if task == "add" else P.ANSWERS[task](*values)
    return [str(w) for w in want] if isinstance(want, list) and task not in ("factors", "expanded", "mirror") else want


def try_all(task, givens):
    """Solve problems of a task: (task, how many, what went wrong, the rules used, the last row and column used)"""
    used, wrong, size, done = Counter(), [], (0, 0), 0
    for n, shown in enumerate(givens):
        problem, answer = page_of(task, shown)
        try:
            page, made = solve(PROGRAM, problem, n)
        except Exception as e:
            wrong.append((task, shown, repr(e)))
            continue
        used.update(name for name, _ in made)
        size = max(size[0], *(r for r, _ in page)), max(size[1], *(c for _, c in page))
        done += 1
        if answer(page) != right(task, shown):
            wrong.append((task, shown, right(task, shown), answer(page)))
    return task, done, wrong, used, size


def try_kind(job):
    i, many = job
    _, task, givens, takes = KINDS[i]
    squares = [s for k, g in enumerate(givens) if not isinstance(g, P.Place) for s in P.squares_of(f"given{k}", g)]
    d, root = inputs(squares, [t(givens) for t in takes])
    problems = []
    for chosen in [] if root is False else d.sample(root, random.Random(i), many):
        signs = dict(filled(squares, chosen))
        seen = type("B", (), {"signs": signs})()
        def text(k):
            out = [str(signs[f, p]) for f, p in sorted(signs, key=lambda s: -s[1]) if f == f"given{k}"]
            return "".join(c for c in out if c != "_")
        problems.append([text(k) if isinstance(g, P.N) else str(g) if type(g) is int else P.seen(seen, f"given{k}", g)
                         for k, g in enumerate(givens)])
        if task == "mirror":
            problems[-1] = [(None, row) for row, in problems[-1]]
    return try_all(task, problems)


def try_digits(task):
    """Work out the facts of a kind without knowing them"""
    fact = {"sumof": "sum.fact", "missing": "missing.fact", "timesof": "times.fact", "fitsin": "fits.fact"}[task]
    without = program(PROGRAM.symbols, [r for r in PROGRAM.rules if r.name != fact])
    used, wrong, done = Counter(), [], 0
    for _, line, answer, want in (x for x in digits() if x[0] == task):
        row = {(0, i): str(s) for i, s in enumerate(line) if s is not None} | {(0, 6): "how"}
        try:
            page, made = solve(without, row)
        except Exception as e:
            wrong.append((task, line, repr(e)))
            continue
        used.update(name for name, _ in made)
        done += 1
        if answer(page) != want:
            wrong.append((task, line, want, answer(page)))
    return task, done, wrong, used, (0, 0)


def do(job):
    return try_digits(job) if isinstance(job, str) else try_kind(job) if isinstance(job[0], int) else try_all(job[0], [job[1]])


KINDS = {k[0]: k for k in problems()}


def check(many, only=()):
    """`many` of each kind of problem, and at least ten times as many of each task"""
    runs, wrong, used, sizes = Counter(), [], Counter(), defaultdict(lambda: (0, 0))
    kinds = Counter(k[1] for k in KINDS.values())
    jobs = [t for t in ("fitsin", "timesof", "sumof", "missing") if not only or t in only]
    jobs += [(i, max(many, -(-10 * many // kinds[t]))) for i, t, *_ in KINDS.values() if not only or t in only]
    jobs += [(t, givens) for t, givens in RARE if not only or t in only]
    with Pool() as pool:
        for task, done, bad, names, size in pool.imap_unordered(do, jobs, 2):
            runs[task] += done
            wrong += bad
            used += names
            sizes[task] = max(size[0], sizes[task][0]), max(size[1], sizes[task][1])
    return runs, wrong, [] if only else [r.name for r in PROGRAM.rules if not used[r.name]], sizes


def test():
    runs, wrong, idle, _ = check(1)
    assert not wrong, wrong[:5]
    assert set(runs) == set(P.TASKS), set(P.TASKS) ^ set(runs)
    assert not idle, idle


if __name__ == "__main__":
    runs, wrong, idle, sizes = check(int(sys.argv[1]) if len(sys.argv) > 1 else 4, sys.argv[2:])
    print(count(PROGRAM), "rules;", sum(runs.values()), "problems of", len(runs), "tasks;", len(wrong), "wrong")
    print({t: (n, sizes[t]) for t, n in runs.items()})
    seen = Counter(w[0] for w in wrong)
    print(seen, *[next(w for w in wrong if w[0] == t) for t in seen], sep="\n")
    print("idle:", idle)
