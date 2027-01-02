"""The grade 4 program gives right answers, and the locked interpreter allows every move that it makes."""
import os
import random
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "procedure"), str(ROOT / "content/grade4/methods")]
import sheets  # noqa: E402
from interpreter import Subject  # noqa: E402
from spell import problem, replay, steps, write_out  # noqa: E402

KINDS = range(len(sheets.T.KINDS))


def one_of_each():
    return [(sheets.T.KINDS[i][0], ask) for i in KINDS for ask in sheets.asks(i, 1)]


def test_answers():
    for task, ask in one_of_each():
        assert sheets.solve(task, ask)[1] == sheets.right(task, ask), ask


def test_any_order():
    """Moves in random order never lead to a wrong answer, and never use up the boxes as long as each work takes the smallest box that is large enough"""
    for n, (task, ask) in enumerate(one_of_each()):
        assert sheets.solve(task, ask, rng=random.Random(n))[1] == sheets.right(task, ask), ask


# The problems that take the most boxes of each size, and the longest division
HARD = [("addfractions", ("8", "10", "9", "100")), ("addfractions", ("7", "9", "7", "7")), ("addfractions", ("3", "10", "27", "100")), ("subtractfractions", ("9", "10", "1", "100")),
        ("lowest", ("11", "99")), ("lowest", ("89", "100")), ("lcm", ("98", "88")), ("gcd", ("98", "88")), ("factors", ("96",)), ("factors", ("84",)),
        ("divide", ("9999", "90")), ("divide", ("8643", "19")), ("plottotal", ("12345678", "11111211", "8")), ("buildplot", ("88", "12345678"))]


def test_hard_ones_fit():
    for task, given in HARD:
        ask = sheets.T.SIGN.get(task, task), *given
        assert sheets.solve(task, ask)[1] == sheets.right(task, ask), ask


def test_interpreter():
    """On the sheet as it is, with the rules that these problems need"""
    speller, pages = sheets.speller(), {}
    for task, ask in one_of_each():
        pages.setdefault(task, sheets.solve(task, ask)[0])
    for task, given in HARD:
        pages[task, given] = sheets.solve(task, (sheets.T.SIGN.get(task, task), *given))[0]
    seen = {rule.text() for page in pages.values() for _, rule, _ in steps(speller, page)}
    assert seen <= {rule.text() for _, rule in speller.every()}
    subject, rules = Subject(write_out(speller, *sheets.SHEET, sorted(seen))), {}
    for task, page in pages.items():
        end = replay(speller, subject, page, rules)
        assert end == problem(speller, page) | {speller.place(page, *at): s for at, s in page.cells.items()}, task


WIDE = """
import random, sys
from math import gcd
sys.path[:0] = ["content/grade4/methods", "procedure"]
import rules
rules.NUMBERS.extend(map(chr, range(0x4E00, 0x6000)))
import sheets
r = random.Random(1)
big = lambda n: r.randrange(10 ** (n - 1), 10 ** n)
for _ in range(3):
    a, b, c, d = big(30), big(r.randint(5, 29)), big(8), big(r.randint(2, 7))
    for task, ask, want in (("add", (a, b), a + b), ("subtract", (a, b), a - b), ("compare", (b, a), "<"), ("multiply", (c, d), c * d)):
        assert sheets.solve(task, (task, *map(str, ask)), boxes=(8,) * 2000)[1] == (str(want),), ask
    assert sheets.solve("divide", ("/", str(c), str(d)), boxes=(8,) * 2000)[1] == tuple(map(str, divmod(c, d))), (c, d)
for _ in range(3):
    g, a, b = big(3), big(5), big(5)
    a, b = sorted((a, b))
    k = gcd(a, b)
    assert sheets.solve("gcd", ("gcd", str(g * a), str(g * b)), boxes=(8,) * 2000)[1] == (str(g * k),), (g, a, b)
    assert sheets.solve("lowest", ("lowest", str(g * a), str(g * b)), boxes=(8,) * 2000)[1] == (str(a // k), str(b // k)), (g, a, b)
"""


def test_larger_numbers():
    """The methods don't depend on how long a number is. This is tried with longer rows than the sheet has."""
    subprocess.run([sys.executable, "-c", WIDE], cwd=ROOT, env={**os.environ, "PLACES": "40"}, check=True)
