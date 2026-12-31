#!/usr/bin/env python3
"""The problems done on the board, each with the walk through its solution, written to content/grade4/problems/.

    python3 content/grade4/methods/lessons.py            write every skill's file
    python3 content/grade4/methods/lessons.py ID ...     write only these
    python3 content/grade4/methods/lessons.py show ID N  print a skill's first N problems and what their walks say

A walk is made from a trace of the subject's program solving the problem (procedure/chr/explain.py). What is here is what
the trace doesn't have: which numbers each skill's problems use, how the squares are laid out, and how to say each kind
of step. The format is interfaces/src/board/problem.ts. Every hard problem is checked against the usual wrong ways of
doing its skill: on each, a wrong way has to give a wrong answer.
"""
import json
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "procedure"))
from chr.explain import explain, steps   # noqa: E402

PROGRAM = (ROOT / "content/grade4/methods/program.chr").read_text()
OUT = ROOT / "content/grade4/problems"
PLACE = {1: "one", 10: "ten", 100: "hundred", 1000: "thousand", 10000: "ten thousand", 100000: "hundred thousand"}


def trace(name, *args, **signs):
    """The program's steps on a task about single digits. An argument that is a name is a square; its value, once known."""
    marks = (name, tuple((a, 0) if type(a) is str else a for a in args))
    return [(n, [s.value(k) for k in range(len(s.args))]) for n, s in steps(PROGRAM, marks, [((k, 0), v) for k, v in signs.items()])]


def some(v, u):
    return f"{v} {PLACE[u]}{'' if v == 1 else 's'}"


def step(say, *open_, **more):
    return dict(say=say, open=[[k, str(v)] for k, v in open_], **more)


def number(row, v):
    """A number's digits in a row's squares."""
    return [(f"{row}{i}", c) for i, c in enumerate(str(v)[::-1])]


def slots(board, ask, parts, walk, **more):
    """A problem with slots of its own, and what each has to hold."""
    if len(parts) > 1:
        walk = {k: v for k, v in walk.items() if k != "answer"}
    return dict(problem(board, ask, "|".join(map(str, parts)), walk), **more)


def work(board, ask, answer, rows, end, given=()):
    """A walk whose steps each use a skill the player has: a row for each result, written whole. rows: (label, value, say)."""
    each = [(f"g{k}n", lab, v, None) for k, (lab, v) in enumerate(given)] + [(f"w{k}n", lab, v, say) for k, (lab, v, say) in enumerate(rows)]
    out = [dict(id=i, **(dict(label=lab) if lab else {}), **(dict(given=True) if say is None else {}), **(dict(line=True, gap=.15) if given and i == "w0n" else {})) for i, lab, _, say in each]
    last = dict(answer=each[-1][0]) if str(each[-1][2]) == str(answer) else {}
    return problem(board, ask, answer, dict(cols=max(len(str(v)) for _, _, v, _ in each), rows=out, given=dict(x for i, _, v, say in each if say is None for x in number(i, v)),
                   steps=[step(say, *number(i, v)[::-1]) for i, _, v, say in each if say], end=end, **last))


def say_list(vs):
    return f"{', '.join(map(str, vs[:-1]))} and {vs[-1]}"


def problem(board, ask, answer, walk):
    return dict(board=[board] if type(board) is str else board, ask=ask, answer=str(answer), walk=walk)


# ---- counting: two rows, the numbers counted through and how many are left or done --------------------------------------
# Someone who does this well counts in their head, so the squares are held, not written.

def counting(cols, *more, under):
    return [dict(id="n", held=True), dict(id="u", held=True, label=under), *more]


def count_on(t, cols):
    """From the program's steps of counting on: each goes to the next number, with one fewer left."""
    seen = [v for n, v in t if n == "onto"]
    out, at = [], cols - 1
    for (a, n, *_), (b, m, *_) in zip(seen, seen[1:]):
        at -= 1
        say = f"Count {n} on from {a}: one more on top, and one fewer left." if not out else "One more on top, and one fewer left."
        out.append(step(say, (f"n{at}", b), (f"u{at}", m), look=[f"n{at + 1}", f"u{at + 1}"]))
    a, n, tens, ones = seen[-1]
    if n:                                       # the program stops at nine with some left: the next one makes a ten
        out.append(step(f"One more than {a} makes ten: write 1 for the ten. Those left after it are the ones.", ("r1", tens), ("r0", ones), look=[f"n{at}", f"u{at}"]))
    return out, seen


def adding(a, b, name="onto"):
    """a + b by counting on: from a (onto), or from the larger (sumof)."""
    t = trace(name, "a", "b", "t", "o", a=a, b=b)
    seen = [v for n, v in t if n == "onto"]
    cols = max(len(seen), 2)
    walk, _ = count_on(t, cols)
    (start, left, *_), past = seen[0], seen[-1][1] > 0
    given = {f"n{cols - 1}": str(start), f"u{cols - 1}": str(left)}
    if name == "sumof":
        walk.insert(0, step("Start from the larger number. The other one is how many to count on.", (f"n{cols - 1}", start), (f"u{cols - 1}", left)))
        given = {}
    row = [dict(id="r", line=True, gap=.2, only=[0, 1])] if past else []
    return problem(f"{a}+{b}", "Add them.", a + b, dict(cols=cols, rows=counting(cols, *row, under="left"), given=given, steps=walk,
                   end=f"{'' if past else 'None are left. '}{a} + {b} = {a + b}.", **(dict(answer="r") if past else {})))


def count_up(t, cols, name, goal, first=0):
    """From the program's steps of counting up to a number (gap) or to ten (toten): each goes one up, and counts it."""
    seen = [v for n, v in t if n == name]
    k = 1 if name == "toten" else 2                         # which argument holds the count
    out, at = [], cols - 1
    for v, w in zip(seen, seen[1:]):
        at -= 1
        say = f"Count up from {v[0]} to {goal}: one more on top, and one more counted." if not out else "One more on top, and one more counted."
        out.append(step(say, (f"n{at}", w[0]), (f"u{at}", w[k]), look=[f"n{at + 1}", f"u{at + 1}"]))
    if name == "toten":
        at -= 1
        out.append(step(f"One more than {seen[-1][0]} is ten. Count it too.", (f"u{at}", seen[-1][2]), look=[f"n{at + 1}", f"u{at + 1}"], set={f"n{at}": "10"}))
    return out, len(out) + 1, f"u{at}"


def start_count(w, cols):
    return {f"n{cols - 1}": str(w), f"u{cols - 1}": "0"}


def up_to(w, x):
    t = trace("gap", "w", "x", "c", "d", "s", w=w, x=x, c=0, s="<")
    n = x - w + 1
    walk, cols, _ = count_up(t, n, "gap", x)
    return problem(f"{w} → {x}", f"How many steps up is it from {w} to {x}?", x - w,
                   dict(cols=cols, rows=counting(cols, under="counted"), given=start_count(w, cols), steps=walk, end=f"That is {x}. It took {t[-1][1][3] if t[-1][0] == 'gap' else x - w} steps."))


def up_to_ten(w):
    t = trace("toten", "w", "c", "k", w=w, c=0)
    cols = 11 - w
    walk, _, _ = count_up(t, cols, "toten", "ten")
    return problem(f"{w}+?=10", "How many more make ten?", 10 - w,
                   dict(cols=cols, rows=counting(cols, under="counted"), given=start_count(w, cols), steps=walk, end=f"{w} + {10 - w} = 10."))


def one_missing(w, x, cols):
    """The steps from w up to a number that ends in x, laid out in `cols` columns, and the square that ends with the count."""
    t = trace("missing", "w", "x", "d", "t", w=w, x=x)
    d, tens = t[0][1][2], t[0][1][3]
    walk, n, last = count_up(t, cols, "toten" if tens else "gap", "ten" if tens else x)
    return walk, d, tens, last


def missing(w, total):
    """w + ? = total, a number of one digit or one past ten."""
    x, need = total % 10, 11 - w if total > 9 else total - w + 1
    walk, d, tens, last = one_missing(w, x, need)
    rows, more = counting(need, under="counted"), {}
    if tens:
        walk.append(step(f"Go on from 10 to {total}. Add that to what is counted.", ("r0", d), look=[last]))
        rows.append(dict(id="r", line=True, gap=.2, only=[0]))
        more = dict(answer="r")
    return problem(f"{w}+?={total}", "What is missing?", d, dict(cols=need, rows=rows, given=start_count(w, need), steps=walk, end=f"{w} + {d} = {total}.", **more))


def missing_digits(w1, w2, x):
    """Two sums that end in x, each lacking a digit: one stays below ten and the other passes it."""
    need = max(11 - w if w > x else x - w + 1 for w in (w1, w2))
    walk, got = [], []
    for k, w in enumerate((w1, w2)):
        part, d, tens, last = one_missing(w, x, need)
        got.append(d)
        first = step(f"{'First' if not k else 'Now'} {w}. If it can count up to {x}, put 0 before the {x}; if it has to pass ten first, put 1.", ("t1", tens),
                     clear=["n", "u", "t"], set={**start_count(w, need), "t0": str(x)})
        end = (step(f"Go on from 10 to {10 + x}. Add that to what is counted, and write it below.", (f"r{1 - k}", d), look=[last]) if tens else
               step("What is counted is the missing digit. Write it below.", (f"r{1 - k}", d), look=[last]))
        walk += [first, *part, end]
    rows = [dict(id="t", label="up to", only=[0, 1]), *counting(need, under="counted"), dict(id="r", line=True, gap=.2, only=[0, 1])]
    rows[1]["gap"] = .2
    ends = [f"{w} + {d} = {w + d}" for w, d in zip((w1, w2), got)]
    return problem([f"{w1}+?=■{x}", f"{w2}+?=■{x}"], "Which digits go at the question marks? Hand in both together, the top one first.", f"{got[0]}{got[1]}",
                   dict(cols=max(need, 2), rows=rows, given={}, steps=walk, end=f"{ends[0]}, and {ends[1]}.", answer="r"))


# ---- times: a row for every product on the way ----------------------------------------------------------------------------

def times(x, y):
    """x × y, from the products the program works out before it: half as many, or one fewer."""
    t = trace("timesof", "x", "y", "t", "o", x=x, y=y)
    seen = sorted((v[1], 10 * v[2] + v[3]) for n, v in t if n == "timesof")
    if seen[0][0] != 1:
        raise ValueError(seen)
    rows = [dict(id=f"p{n}r", label=f"{n}×{x}") for n, _ in seen]
    walk = []
    for (m, _), (n, v) in zip(seen, seen[1:]):
        say = f"{n} times {x} is {m} times {x}, doubled." if n == 2 * m else f"{n} times {x} is {m} times {x}, and one more {x}."
        walk.append(step(say, *number(f"p{n}r", v), look=[k for k, _ in number(f"p{m}r", dict(seen)[m])]))
    return problem(f"{x}×{y}", "How much is it?", x * y, dict(cols=2, rows=rows, given={"p1r0": str(x)}, steps=walk, end=f"{x} × {y} = {x * y}.", answer=f"p{y}r"))


def add_and_compare(d, limit, starts):
    """The largest of several numbers that d can be added to without going past the limit."""
    r, x = divmod(limit, 10)
    walk, rows, fits = [], [], []
    for k, s in enumerate(starts):
        t = trace("onemorefits", r, x, d, s // 10, s % 10, 0, "q")
        (e, f), (tens, ones) = next(v[3:] for n, v in t if n == "another"), [v[2] for n, v in t if n == "order"][:2]
        rows.append(dict(id=f"s{k}n", label=f"{s}+{d}"))
        walk.append(step(f"Add {d} to {s}.", *number(f"s{k}n", 10 * e + f)))
        if tens == "<" or tens == "=" and ones != ">":
            fits.append(10 * e + f)
    best = max(fits)
    rows.append(dict(id="r", line=True, gap=.2))
    walk.append(step(f"Compare each with {limit}, tens first. Write the largest that isn't past it.", *number("r", best), look=[f"s{k}n{i}" for k in range(len(starts)) for i in (0, 1)]))
    return problem([str(s) for s in starts], f"Add {d} to each. Which is the largest that isn't past {limit}?", best,
                   dict(cols=2, rows=rows, given={}, steps=walk, end=f"{best} is the largest that isn't past {limit}.", answer="r"))


def how_many_fit(n, d):
    """How many times d fits in n, by adding d until it is too much."""
    t = trace("fitsin", "r", "x", "d", "q", r=n // 10, x=n % 10, d=d)
    sums = [10 * v[3] + v[4] for k, v in t if k == "another"]
    q = t[0][1][3]
    rows, walk = [], []
    for i, s in enumerate(sums, 1):
        rows.append(dict(id=f"s{i}n", only=[0, 1, 3], **({} if i > 1 else dict(label="how many"))))
        say = (f"Write down one {d}. It isn't past {n}, so count it on the left." if i == 1 else
               f"Add another {d}. It isn't past {n}, so count it on the left." if i <= q else f"Add another {d}. This one is past {n}, so it doesn't count.")
        walk.append(step(say, *number(f"s{i}n", s), *([(f"s{i}n3", i)] if i <= q else [])))
    return problem(f"{d}s in {n}", f"How many {d}s fit in {n}?", q, dict(cols=4, rows=rows, given={}, steps=walk, end=f"{sums[-1]} is past {n}, so {q} of them fit."))


# ---- columns: a digit counts ones, tens, hundreds ---------------------------------------------------------------------------

def digits(**numbers):
    return [s for n, v in numbers.items() for s in [*(((n, i), int(c)) for i, c in enumerate(str(v)[::-1])), ((n, len(str(v))), "_")]]


def square(a):
    """k is a square on top, a a digit of the first number, c of the second, p of a product, r below the line."""
    return {"X": "a", "Y": "c", "C": "k", "K": "k", "R": "r", "Z": "r"}[a[0]] + str(a[1])


def places(u, high):
    return f"{PLACE[u].capitalize()}s below the line, {PLACE[10 * u]}s on top." if high else f"Write the {PLACE[u]}s below the line."


def add_filled(s):
    s.gives(1, s.of(0))
    if s.value(0) != "_":
        return dict(digit=s.value(0), square=square(s.args[0]))


def add_plus(s):
    """The first adds what is on top to the lower digit, the second adds the upper digit to that."""
    u = s.of(0)
    s.gives(1, u), s.gives(2, 10 * u), s.gives(3, u)
    out = dict(unit=u)
    if s.args[1][0] == "K" and s.value(1):
        out.update(top=s.value(1), square=square(s.args[1]))
    if s.args[3][0] == "Z":
        out.update(low=(square(s.args[3]), s.value(3)), col=s.args[3][1])
    return out


def add_either(s):
    s.gives(1, s.of(0)), s.gives(2, s.of(0))
    return dict(high=(square(s.args[2]), s.value(2))) if s.value(2) else dict()


def add_write(s):
    a, (_, (_, _, K, _, i)) = s.args[0], s.asker
    if a[0] == "Z" and s.value(0) != "_":
        return dict(last=(square(a), s.value(0)), unit=s.unit[K, i], look=square((K, i)), col=i)


ADD = {"filled": dict(say=add_filled), "plus": dict(say=add_plus), "either": dict(say=add_either), "write": dict(say=add_write)}


def add_steps(x, y, carry=0, name=some):
    signs = digits(X=x, Y=y) + [(("K", 0), carry)]
    unit = {**{(n, i): 10 ** i for n in "XY" for i in range(9)}, ("K", 0): 1}
    out = []
    for said in explain(PROGRAM, ("sum", ("X", "Y", "K", "Z", 0)), signs, unit, ADD):
        e = {k: v for s in said for k, v in s.items() if k not in ("digit", "square")}
        u, look = e["unit"], [s["square"] for s in said if "square" in s]
        if "last" in e:
            out.append(step(f"Only the {some(e['last'][1], u)} on top is left. Write it below the line.", e["last"], look=[e["look"]], col=e["col"]))
            continue
        given = [name(s["digit"], u) for s in said if "digit" in s][::-1]          # the lower digit comes first
        what = ([f"the {name(e['top'], u)} on top"] if "top" in e else []) + given
        say = f"Only {what[0]} here." if len(what) == 1 else f"Add {', '.join(what[:-1])} and {what[-1]}."
        out.append(step(f"{say} {places(u, 'high' in e)}", e["low"], *([e["high"]] if "high" in e else []), look=look, col=e["col"]))
    return out


def add_column(carry, x, y):
    """One column of a sum, with what was carried into it."""
    walk, total = add_steps(x, y, carry, lambda v, u: str(v))[:1], carry + x + y
    rows = [dict(id="k", small=True), dict(id="a", only=[0]), dict(id="c", only=[0]), dict(id="r", line=True, gap=.15, only=[0])]
    return problem([" 1", f" {x}", f"+{y}"], "Add this column, with the 1 on top. How much does it make?", total,
                   dict(cols=2, rows=rows, given={"k0": str(carry), "a0": str(x), "c0": str(y)}, steps=walk, end=f"{carry} + {y} + {x} = {total}."))


def add(x, y):
    first = step(f"Set {y} under {x}, ones under ones.", *number("c", y))
    rows = [dict(id="k", small=True), dict(id="a", given=True), dict(id="c", given=True), dict(id="r", line=True, gap=.15)]
    return problem(f"{x}+{y}", "Add them.", x + y, dict(cols=len(str(x + y)), rows=rows, given=dict(number("a", x)), steps=[first, *add_steps(x, y)], end=f"{x} + {y} = {x + y}.", answer="r"))


def multiply_times(s):
    u = s.of(0)
    s.gives(2, 10 * u), s.gives(3, u)
    return dict(x=s.value(0), y=s.value(1), unit=u, col=s.args[0][1], look=[square(s.args[0]), "c0"], product=10 * s.value(2) + s.value(3))


def multiply_plus(s):
    u, to = s.of(0), s.args[3]
    s.gives(1, u), s.gives(2, 10 * u), s.gives(3, u)
    return dict(adds=s.value(1), top=s.args[1][0] == "C" and square(s.args[1]), unit=u, puts=[(square(to), s.value(3))] if to[0] == "R" or to[0] == "C" and s.value(3) else [])


def multiply_same(s):
    s.gives(1, s.of(0))
    if s.args[0][0] == "C":
        v = s.value(0)
        return dict(last=step(f"Only the {some(v, s.of(0))} on top {'is' if v == 1 else 'are'} left. Write {'it' if v == 1 else 'them'} below the line.", (square(s.args[1]), v),
                              look=[square(s.args[0])], col=s.args[1][1]))


MULTIPLY = {"times": dict(say=multiply_times), "plus": dict(say=multiply_plus), "same": dict(say=multiply_same)}


def multiply(x, y):
    """A product has squares of its own only when there is something to add to it."""
    walk = []
    for said in explain(PROGRAM, ("along", ("X", y, "C", "R", 0, 0)), digits(X=x) + [(("C", 0), 0)], {**{("X", i): 10 ** i for i in range(9)}, ("C", 0): 1}, MULTIPLY):
        if "last" in said[0]:
            walk.append(said[0]["last"])
            continue
        t, low, high = said
        u, does, side = t["unit"], f"{t['y']} times {some(t['x'], t['unit'])}.", {"p": f"{t['y']}×{t['x']}="}
        puts, where = low["puts"] + high["puts"], places(u, high["puts"])
        if low["adds"]:
            walk.append(step(f"{does} Write how many {PLACE[u]}s in the squares underneath.", *number("p", t["product"]), look=t["look"], col=t["col"], show=side, clear=["p"]))
            walk.append(step(f"Add the {some(low['adds'], u)} on top. {where}", *puts, look=["p0", "p1", low["top"]], col=t["col"], show=side))
        else:
            walk.append(step(f"{does} {where}", *puts, look=t["look"], col=t["col"]))
    rows = [dict(id="k", small=True), dict(id="a", given=True), dict(id="c", given=True), dict(id="r", line=True, gap=.15), dict(id="p", gap=.35, only=[0, 1], held=True)]
    return problem(f"{x}×{y}", "Multiply.", x * y, dict(cols=len(str(x * y)), rows=rows, given={**dict(number("a", x)), "c0": str(y), "c1": "×"}, steps=walk, end=f"{x} × {y} = {x * y}.", answer="r"))


# ---- the usual wrong ways ------------------------------------------------------------------------------------------------------

def columns(x, y, column, last=lambda c: c, order=1):
    """x and y worked column by column: column(i, a, b, both, carry) gives what is written and what is carried."""
    a, b, c, out = str(x)[::-1], str(y)[::-1], 0, []
    n = max(len(a), len(b))
    for i in range(n)[::order]:
        put, c = column(i, int(a[i]) if i < len(a) else 0, int(b[i]) if i < len(b) else 0, i < min(len(a), len(b)), c)
        out.append(str(put))
    end = [str(last(c))] if last(c) else []
    return int("".join((out + end)[::-1] if order == 1 else out))


def both(v):
    return v % 10, v // 10


def wrong_sums(x, y):
    n = max(len(str(x)), len(str(y)))
    return {
        "carries nothing": columns(x, y, lambda i, a, b, two, c: ((a + b) % 10, 0)),
        "writes whole sums": columns(x, y, lambda i, a, b, two, c: (a + b, 0)),
        "lines up the front": int(str(x).ljust(n, "0")) + int(str(y).ljust(n, "0")),
        "loses the last carry": columns(x, y, lambda i, a, b, two, c: both(a + b + c), last=lambda c: 0),
        "carries only where both have digits": columns(x, y, lambda i, a, b, two, c: both(a + b + (c if two else 0))),
        "always carries one": columns(x, y, lambda i, a, b, two, c: both(a + b + (1 if i else 0))),
        "a carry never carries": columns(x, y, lambda i, a, b, two, c: ((a + b + c) % 10, (a + b) // 10)),
        "works from the left": columns(x, y, lambda i, a, b, two, c: both(a + b + c), last=lambda c: 0, order=-1)}


def wrong_products(x, y):
    def run(column, **k):
        return columns(x, 0, lambda i, d, _, two, c: column(i, d, c), **k)
    return {
        "carries nothing": run(lambda i, d, c: (d * y % 10, 0)),
        "writes whole products": run(lambda i, d, c: (d * y, 0)),
        "loses the last carry": run(lambda i, d, c: both(d * y + c), last=lambda c: 0),
        "adds the carry first": run(lambda i, d, c: both((d + c) * y)),
        "always carries one": run(lambda i, d, c: ((d * y + c) % 10, int(d * y + c > 9))),
        "a zero stays zero": run(lambda i, d, c: both(d * y + c if d else 0)),
        "a zero counts as one": run(lambda i, d, c: both((d or 1) * y + c)),
        "carries the wrong digit": run(lambda i, d, c: (d * y + c, 0) if d * y + c < 10 else both(d * y + c)[::-1]),
        "an old carry stays": run(lambda i, d, c: ((d * y + c) % 10, (d * y + c) // 10 or c)),
        "multiplies only the ones": x - x % 10 + x % 10 * y,
        "multiplies the ones and adds the rest": run(lambda i, d, c: both(d * y if i == 0 else d + c)),
        "a carry never carries": run(lambda i, d, c: ((d * y + c) % 10, d * y // 10)),
        "works from the left": run(lambda i, d, c: both(d * y + c), last=lambda c: 0, order=-1)}


def near(v, *more):
    """One too few, one too many, and some others."""
    return {"one too few": v - 1, "one too many": v + 1, **{str(m): m for m in more}}


# ---- every skill's problems: the example, an easy one, a medium one and the hard ones ---------------------------------------------
# id: (how a problem is made, the example, easy, medium, the hard ones, the answers its usual wrong ways give)

SKILLS = {
    "onto.2": (adding, (5, 3), (7, 2), (3, 3), [(4, 4), (3, 5), (6, 3), (5, 4), (4, 5), (4, 3), (3, 4), (2, 5), (2, 6), (3, 6)], lambda a, b: near(a + b, a, b)),
    "onto.3": (adding, (9, 4), (9, 2), (9, 3), [(9, n) for n in (5, 6, 7, 8, 9, 1)], lambda a, b: near(a + b, b)),
    "sumof.1": (lambda a, b: adding(a, b, "sumof"), (3, 8), (2, 7), (4, 6), [(4, 8), (5, 8), (6, 8), (7, 8), (4, 7), (5, 7), (6, 7), (5, 6), (2, 9), (3, 9)], lambda a, b: near(a + b)),
    "gap.2": (up_to, (5, 8), (4, 6), (2, 5), [(3, 8), (2, 8), (4, 9), (1, 6), (3, 9), (2, 7), (5, 9), (1, 7), (4, 8), (3, 7)], lambda w, x: near(x - w, x + w, x)),
    "toten.2": (up_to_ten, (7,), (8,), (6,), [(5,), (4,), (3,), (2,), (1,)], lambda w: near(10 - w)),
    "way.1": (missing, (4, 7), (6, 8), (5, 8), [(2, 9), (3, 8), (1, 8), (4, 9), (2, 8), (3, 9), (5, 9), (1, 7), (2, 7), (1, 9)], lambda w, x: near(x - w, x + w)),
    "way.2": (missing, (8, 14), (9, 12), (7, 14), [(8, 15), (7, 15), (6, 14), (7, 13), (5, 13), (6, 13), (9, 16), (7, 16), (8, 17), (6, 12)], lambda w, x: near(x - w, abs(x % 10 - w), 10 - w, x % 10)),
    "missing.1": (missing_digits, (8, 3, 5), (9, 2, 4), (3, 8, 6), [(7, 1, 3), (1, 9, 5), (8, 1, 2), (2, 9, 6), (7, 1, 4), (3, 8, 7), (6, 1, 5), (2, 8, 4), (9, 5, 7), (4, 7, 6)],
                  lambda a, b, x: {"takes the smaller from the larger": 10 * abs(a - x) + abs(b - x), "always passes ten": 10 * (x + 10 - a) + x + 10 - b, "never does": 10 * abs(x - a) + abs(x - b), "swaps them": 10 * ((x - b) % 10) + (x - a) % 10}),
    "group19.1": (times, (6, 4), (4, 2), (5, 4), [(7, 4), (3, 8), (8, 4), (4, 8), (9, 4), (5, 8), (6, 8), (7, 8), (8, 8), (9, 8)], lambda x, y: near(x * y, x + y, x * (y - 1), x * (y + 1), x * y // 2, 2 * x + 2)),
    "group52.1": (times, (6, 5), (4, 3), (3, 5), [(7, 5), (8, 5), (4, 7), (6, 7), (9, 7), (8, 7), (3, 7), (4, 9), (6, 9), (7, 9)], lambda x, y: near(x * y, x + y, x * (y - 1), x * (y + 1), x * (y - 1) + y)),
    "group33.1": (lambda d, limit, *s: add_and_compare(d, limit, s), (6, 23, 15, 18, 9), (4, 19, 11, 17, 14), (7, 32, 25, 28, 16),
                  [(8, 31, 24, 22, 15), (9, 43, 27, 35, 33), (6, 53, 48, 45, 37), (7, 64, 58, 49, 56), (8, 42, 35, 33, 25), (9, 71, 63, 54, 61), (6, 35, 28, 31, 19), (8, 53, 47, 36, 44), (9, 26, 18, 9, 16), (7, 45, 39, 29, 37)],
                  lambda d, limit, *s: {"adds to the largest": max(s) + d, "adds to the smallest": min(s) + d, "the limit": limit, "the start, not the sum": max(v for v in s if v + d <= limit)} | near(max(v + d for v in s if v + d <= limit))),
    "room.1": (how_many_fit, (23, 6), (17, 8), (20, 5), [(47, 7), (38, 6), (31, 4), (52, 8), (40, 6), (29, 4), (58, 9), (44, 7), (63, 9), (34, 5)],
               lambda n, d: near(n // d, n % d, n - d)),
    "group40.1": (add_column, (1, 8, 5), (1, 4, 3), (1, 6, 3), [(1, 7, 6), (1, 5, 9), (1, 8, 8), (1, 9, 9), (1, 4, 7), (1, 6, 5), (1, 9, 7), (1, 7, 8), (1, 3, 8), (1, 9, 4)],
                  lambda k, a, b: {"forgets the 1": a + b, "adds it twice": a + b + 2, "puts it in front": 100 + a + b, "the ones only": (a + b + 1) % 10}),
    "sum.1": (add, (386, 57), (6804, 9), (463, 537), [(95275, 9068), (99956, 72), (4060, 96003), (94536, 7463), (8163, 92841), (5386, 97250), (5347, 99433), (92933, 7507), (98200, 2566), (5324, 97237)], wrong_sums),
    "along.1": (multiply, (283, 6), (126, 3), (4070, 8), [(19068, 6), (50290, 7), (70776, 8), (12504, 8), (60517, 9), (12904, 9), (30867, 6), (14059, 8), (20785, 7), (11706, 9)], wrong_products),
}


# How many hard problems are drawn where a skill gives a way to draw them, as many as the longest lists above have.
POOL = 10


def drawn(skill, draw, wrong, make, before):
    """Hard problems drawn at random, the same each time, keeping those on which every usual wrong way gives a wrong answer."""
    r, out, seen = random.Random(skill), [], {repr(tuple(b)) for b in before}
    for _ in range(20000):
        h = draw(r)
        if h is None or repr(tuple(h)) in seen:
            continue
        seen.add(repr(tuple(h)))
        p = make(*h)
        if p["answer"] not in map(str, wrong(*h).values()):
            out.append(h)
        if len(out) == POOL:
            return out
    raise ValueError(f"{skill}: only {len(out)} hard problems")


def skill_set(skills, skill):
    make, example, easy, medium, hard, wrong = skills[skill]
    if callable(hard):
        hard = drawn(skill, hard, wrong, make, (example, easy, medium))
    out = dict(skill=skill, example=make(*example), easy=make(*easy), medium=make(*medium), pool=[make(*h) for h in hard])
    every = [out["example"], out["easy"], out["medium"], *out["pool"]]
    names = ["example", "easy", "medium", *(f"hard{i + 1}" for i in range(len(hard)))]
    if len({json.dumps([p["board"], p["ask"], p.get("figure")]) for p in every}) < len(every):
        raise ValueError(f"{skill}: a problem is there twice")
    for h, p in zip(hard, out["pool"]):
        passes = [how for how, got in wrong(*h).items() if str(got) == p["answer"]]
        if passes:
            raise ValueError(f"{skill} {p['board']}: this wrong way passes: {', '.join(passes)}")
    for name, p in zip(names, every):
        p["id"] = name
    from lessons_numbers import AFTER
    return {**out, **({"after": AFTER[skill]} if skill in AFTER else {})}


def main():
    import lessons_digits, lessons_figures, lessons_numbers, lessons_products
    skills = {**SKILLS, **lessons_digits.SKILLS, **lessons_products.SKILLS, **lessons_numbers.SKILLS, **lessons_figures.SKILLS}
    if sys.argv[1:2] == ["show"]:
        s = skill_set(skills, sys.argv[2])
        for p in [s["example"], s["easy"], s["medium"], *s["pool"]][:int((sys.argv[3:] or [99])[0])]:
            print(f"\n{' / '.join(p['board'])}   {p['ask']}   = {p['answer']}")
            for w in p["walk"]["steps"]:
                print("   ", w["say"], *(f"{k}={v}" for k, v in w["open"]))
            print("   ", p["walk"]["end"])
        return
    for skill in sys.argv[1:] or skills:
        (OUT / f"{skill}.json").write_text(json.dumps(skill_set(skills, skill), ensure_ascii=False, separators=(",", ":")) + "\n")


if __name__ == "__main__":
    main()
