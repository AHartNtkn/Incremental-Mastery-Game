#!/usr/bin/env python3
"""The problems done on the board, each with the walk through its solution, written to content/grade4/problems/.

    python3 content/grade4/methods/lessons.py            write every skill's file
    python3 content/grade4/methods/lessons.py ID ...     write only these
    python3 content/grade4/methods/lessons.py show ID N  print a skill's first N problems and what their walks say

A walk goes through the steps that the subject's program (program.py) takes, in its order. What is here is which numbers
each skill's problems use, how the squares are laid out, and how to say each kind of step. The format is interfaces/src/board/problem.ts. Every hard problem is checked against the usual wrong ways of
doing its skill: on each, a wrong way has to give a wrong answer.
"""
import json
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / "content/grade4/problems"
PLACE = {1: "one", 10: "ten", 100: "hundred", 1000: "thousand", 10000: "ten thousand", 100000: "hundred thousand"}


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


def problem(board, ask, answer, walk):
    return dict(board=[board] if type(board) is str else board, ask=ask, answer=str(answer), walk=walk)


# ---- counting: two rows, the numbers counted through and how many are left or done --------------------------------------
# Someone who does this well counts in their head, so the squares are held, not written.

def counting(cols, *more, under):
    return [dict(id="n", held=True), dict(id="u", held=True, label=under), *more]


def adding(a, b):
    """a + b by counting on from the larger. If that isn't the first, it is put first."""
    x, n = max(a, b), min(a, b)
    cols, walk = n + 1, []
    given = {f"n{n}": str(x), f"u{n}": str(n)}
    if x != a:
        walk.append(step("Start from the larger number. The other one is how many to count on.", (f"n{n}", x), (f"u{n}", n)))
        given = {}
    for k in range(1, n + 1):
        say = f"Count {n} on from {x}: one more on top, and one fewer left." if k == 1 else "One more on top, and one fewer left."
        walk.append(step(say, (f"u{n - k}", n - k), look=[f"n{n - k + 1}", f"u{n - k + 1}"], set={f"n{n - k}": str(x + k)}))
    return problem(f"{a}+{b}", "Add them.", a + b, dict(cols=cols, rows=counting(cols, under="left"), given=given, steps=walk, end=f"None are left. {a} + {b} = {a + b}."))


def up_to(w, x):
    """What must be added to w to reach x, by counting up."""
    n, walk = x - w, []
    for k in range(1, n + 1):
        say = f"Count up from {w} to {x}: one more on top, and one more counted." if k == 1 else "One more on top, and one more counted."
        walk.append(step(say, (f"u{n - k}", k), look=[f"n{n - k + 1}", f"u{n - k + 1}"], set={f"n{n - k}": str(w + k)}))
    return problem(f"{w}+?={x}", "What is missing?", n, dict(cols=n + 1, rows=counting(n + 1, under="counted"), given={f"n{n}": str(w), f"u{n}": "0"}, steps=walk, end=f"That is {x}. {w} + {n} = {x}."))


# ---- times: a row for every product on the way ----------------------------------------------------------------------------

def times(x, y):
    """x × y, from the products the program works out before it: half as many, or one fewer."""
    seen = [(y, x * y)]
    while (n := seen[0][0]) > 1:
        m = n - 1 if n % 2 else n // 2
        seen.insert(0, (m, x * m))
    rows = [dict(id=f"p{n}r", label=f"{n}×{x}") for n, _ in seen]
    walk = []
    for (m, _), (n, v) in zip(seen, seen[1:]):
        say = f"{n} times {x} is {m} times {x}, doubled." if n == 2 * m else f"{n} times {x} is {m} times {x}, and one more {x}."
        walk.append(step(say, *number(f"p{n}r", v), look=[k for k, _ in number(f"p{m}r", dict(seen)[m])]))
    return problem(f"{x}×{y}", "How much is it?", x * y, dict(cols=2, rows=rows, given={"p1r0": str(x)}, steps=walk, end=f"{x} × {y} = {x * y}.", answer=f"p{y}r"))


# ---- columns: a digit counts ones, tens, hundreds ---------------------------------------------------------------------------

def places(u, high):
    return f"{PLACE[u].capitalize()}s below the line, {PLACE[10 * u]}s on top." if high else f"Write the {PLACE[u]}s below the line."


def digit(n, i):
    s = str(n)[::-1]
    return int(s[i]) if i < len(s) else 0


def add_steps(x, y, carry=0, name=some):
    out, X, Y = [], str(x), str(y)
    for i in range(max(len(X), len(Y))):
        u, top = 10 ** i, carry
        total = top + digit(x, i) + digit(y, i)
        carry = total // 10
        given = [(f"{n}{i}", name(digit(v, i), u)) for n, v in (("c", y), ("a", x)) if i < len(str(v))]
        what = ([f"the {name(top, u)} on top"] if top else []) + [g for _, g in given]
        say = f"Only {what[0]} here." if len(what) == 1 else f"Add {', '.join(what[:-1])} and {what[-1]}."
        out.append(step(f"{say} {places(u, carry)}", (f"r{i}", total % 10), *([(f"k{i + 1}", carry)] if carry else []), look=[*([f"k{i}"] if top else []), *(g for g, _ in given)], col=i))
    if carry:
        out.append(step(f"Only the {some(carry, 10 * u)} on top is left. Write it below the line.", (f"r{i + 1}", carry), look=[f"k{i + 1}"], col=i + 1))
    return out


def add(x, y):
    first = step(f"Set {y} under {x}, ones under ones.", *number("c", y))
    rows = [dict(id="k", small=True), dict(id="a", given=True), dict(id="c", given=True), dict(id="r", line=True, gap=.15)]
    return problem(f"{x}+{y}", "Add them.", x + y, dict(cols=len(str(x + y)), rows=rows, given=dict(number("a", x)), steps=[first, *add_steps(x, y)], end=f"{x} + {y} = {x + y}.", answer="r"))


def multiply(x, y):
    """A product has squares of its own only when there is something to add to it."""
    walk, carry, n = [], 0, len(str(x))
    for i in range(n):
        u, d, top = 10 ** i, digit(x, i), carry
        product, side = d * y, {"p": f"{y}×{d}="}
        carry = (product + top) // 10
        does, where = f"{y} times {some(d, u)}.", places(u, carry)
        puts = [(f"r{i}", (product + top) % 10), *([(f"k{i + 1}", carry)] if carry else [])]
        if top:
            walk.append(step(f"{does} Write how many {PLACE[u]}s in the squares underneath.", *number("p", product), look=[f"a{i}", "c0"], col=i, show=side, clear=["p"]))
            walk.append(step(f"Add the {some(top, u)} on top. {where}", *puts, look=["p0", "p1", f"k{i}"], col=i, show=side))
        else:
            walk.append(step(f"{does} {where}", *puts, look=[f"a{i}", "c0"], col=i))
    if carry:
        walk.append(step(f"Only the {some(carry, 10 * u)} on top {'is' if carry == 1 else 'are'} left. Write {'it' if carry == 1 else 'them'} below the line.", (f"r{n}", carry), look=[f"k{n}"], col=n))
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


def into_two(x, y):
    """Does a 1 go on top of two digits?"""
    c = 0
    for i in range(max(len(str(x)), len(str(y)))):
        if c and i < min(len(str(x)), len(str(y))):
            return True
        c = int(digit(x, i) + digit(y, i) + c > 9)
    return False


def sums(carry):
    def draw(r):
        x, y = r.randrange(10000, 100000), r.randrange(10000 if carry else 11, 100000 if carry else 1000)
        x, y = (x // 10 ** r.randrange(3), y) if carry else (x, y)
        x, y = (x, y) if r.random() < .5 else (y, x)
        return (x, y) if into_two(x, y) == carry else None
    return draw


# ---- every skill's problems: the example, an easy one, a medium one and the hard ones ---------------------------------------------
# id: (how a problem is made, the example, easy, medium, the hard ones, the answers its usual wrong ways give)

SKILLS = {
    "onto.2": (adding, (5, 3), (7, 2), (8, 3), [(9, 5), (8, 6), (7, 5), (8, 4), (9, 7), (9, 3), (7, 6), (8, 7), (6, 5), (9, 8)], lambda a, b: near(a + b, a, b)),
    "sumof.1": (adding, (3, 8), (2, 7), (4, 6), [(4, 8), (5, 8), (6, 8), (7, 8), (4, 7), (5, 7), (6, 7), (5, 6), (2, 9), (3, 9)], lambda a, b: near(a + b)),
    "gap.2": (up_to, (5, 8), (4, 6), (7, 11), [(3, 8), (2, 8), (8, 14), (9, 15), (7, 13), (8, 15), (6, 13), (7, 15), (9, 17), (5, 12)], lambda w, x: near(x - w, x + w, x)),
    "group19.1": (times, (6, 4), (4, 2), (5, 4), [(7, 4), (3, 8), (8, 4), (4, 8), (9, 4), (5, 8), (6, 8), (7, 8), (8, 8), (9, 8)], lambda x, y: near(x * y, x + y, x * (y - 1), x * (y + 1), x * y // 2, 2 * x + 2)),
    "group52.1": (times, (6, 5), (4, 3), (3, 5), [(7, 5), (8, 5), (4, 7), (6, 7), (9, 7), (8, 7), (3, 7), (4, 9), (6, 9), (7, 9)], lambda x, y: near(x * y, x + y, x * (y - 1), x * (y + 1), x * (y - 1) + y)),
    "group40.1": (add, (386, 57), (48, 37), (463, 537), sums(True), wrong_sums),
    "sum.1": (add, (4732, 805), (52, 36), (683, 54), sums(False), wrong_sums),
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
    from benches import with_bench
    made = lambda h: with_bench(skill, h, make(*h))
    out = dict(skill=skill, example=made(example), easy=made(easy), medium=made(medium), pool=[made(h) for h in hard])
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
