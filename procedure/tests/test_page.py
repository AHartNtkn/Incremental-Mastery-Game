"""The arithmetic page program gives the right answer on every sampled problem, whatever order the moves are made in.

python3 procedure/tests/test_page.py [how many problems of each shape]"""
import random
import sys
from collections import Counter
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "procedure"))
from page import parse, solve  # noqa: E402

PROGRAM = parse((ROOT / "content/grade4/methods/arithmetic.page").read_text())


def line(row, column, text):
    return {(row, column + i): s for i, s in enumerate(text) if s != " "}


def column(x, y, sign):
    """X over Y, the places lined up, with _ where nothing stands. Returns the problem, its size and the column of the last digit."""
    whole = max(len(n.split(".")[0]) for n in (x, y))
    after = max(len(n) - len(n.split(".")[0]) for n in (x, y))
    def padded(n):
        w = len(n.split(".")[0])
        return "__" + "_" * (whole - w) + n + "_" * (after - len(n) + w) + "_"
    width = whole + after + 4
    return {**line(1, 1, padded(x)), (2, 0): sign, **line(2, 1, padded(y))}, (7, width), width - 2


def number(page, row, last):
    """The number in the row that ends in the column, or None as long as a digit of it is missing."""
    text, c = "", last
    while page.get((row, c), "_") != "_":
        text, c = page[row, c] + text, c - 1
    return text if text and (row, c) in page else None


def problems(many):
    """(name, problem, size, how to read the answer, the right answer)"""
    for a in range(10):
        for b in range(10):
            yield "sum", line(0, 0, f"{a}+{b}="), (3, 12), lambda p: p.get((0, 4), "") + p.get((0, 5), ""), f"{a + b:02}"
            yield "missing", line(0, 0, f"{a}+?= {b}"), (8, 12), lambda p: p.get((0, 4), "") + p.get((1, 2), ""), f"{int(a > b)}{(b - a) % 10}"
    r = random.Random(4)
    def whole(n):
        return str(r.randrange(10 ** (n - 1) if n > 1 else 0, 10 ** n))
    def near(x):       # often the same digits, a 0 or a 9, where the special cases are
        return "".join(r.choice([d, d, "0", "9", r.choice("123456789")]) for d in x).lstrip("0") or "0"
    shapes = [(whole(i), whole(j), 0) for i in range(1, 6) for j in range(1, 6) for _ in range(many)]
    shapes += [(x, near(x), 0) for i in range(1, 6) for _ in range(5 * many) for x in [whole(i)]]
    def places(n):
        return "".join(r.choice("0123456789") for _ in range(n))
    shapes += [(f"{whole(i)}.{places(k)}", f"{whole(j)}.{places(m)}", 1) for i in (1, 2) for j in (1, 2) for k in (1, 2) for m in (1, 2) for _ in range(many)]
    shapes += [("1.5", "1.50", 1), ("20.70", "20.7", 1), ("3.4", "3.41", 1), ("3.41", "3.4", 1)]      # zeros that change nothing
    for x, y, decimal in shapes:
        a, b = Decimal(x), Decimal(y)
        for sign, want in (("+", str(a + b)), ("-", None if decimal or a < b else str(a - b)), ("?", "<" if a < b else "=" if a == b else ">")):
            if want is not None:
                page, size, last = column(x, y, sign)
                read = (lambda p: p.get((3, 0))) if sign == "?" else lambda p, last=last: number(p, 5, last)
                yield sign, page, size, read, want


def check(many):
    used, runs = Counter(), Counter()
    for k, (name, problem, size, read, want) in enumerate(problems(many)):
        page, made = solve(PROGRAM, problem, size, seed=k)      # raises Clash if two moves disagree
        assert read(page) == want, (name, problem, read(page), want)
        # no page on the way shows a wrong answer
        page = dict(problem)
        for rule, _, writes in made:
            got = read(page)
            assert got in (None, "", want) or name in ("sum", "missing") and len(got) < 2, (name, problem, got, want)
            page.update(writes)
            used[rule] += 1
        runs[name] += 1
    idle = [r.name for r in PROGRAM.rules if not used[r.name]]
    assert not idle, idle
    return runs


def test():
    check(6)


if __name__ == "__main__":
    print(dict(check(int(sys.argv[1]) if len(sys.argv) > 1 else 6)))
