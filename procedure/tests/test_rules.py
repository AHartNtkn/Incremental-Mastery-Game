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

KINDS = range(len(sheets.OLD.KINDS))


def one_of_each():
    return [(sheets.OLD.KINDS[i][0], ask) for i in KINDS for ask in sheets.asks(i, 1)]


def test_answers():
    for task, ask in one_of_each():
        assert sheets.solve(task, ask)[1] == sheets.right(task, ask), ask


def test_any_order():
    """Moves in random order never lead to a wrong answer. They can use up the boxes."""
    for n, (task, ask) in enumerate(one_of_each()):
        try:
            assert sheets.solve(task, ask, rng=random.Random(n))[1] == sheets.right(task, ask), ask
        except MemoryError:
            assert task in ("addfractions", "subtractfractions", "lowest")


def test_interpreter():
    """On a smaller sheet, with the rules that these problems need"""
    boxes = (8,) * 12 + (6,) * 8 + (5,) * 8 + (4,) * 6
    speller, pages, seen = sheets.speller(boxes), {}, set()
    for task, ask in one_of_each():
        if task not in pages or len(pages[task].moves) < 300:
            try:
                pages[task] = sheets.solve(task, ask, boxes=boxes)[0]
            except MemoryError:
                continue
    for page in pages.values():
        seen |= {rule.text() for _, rule, _ in steps(speller, page)}
    assert len(pages) > 45
    assert seen <= {rule.text() for _, rule in speller.every()}
    subject, rules = Subject(write_out(speller, 75, 105, sorted(seen))), {}
    for task, page in pages.items():
        end = replay(speller, subject, page, rules)
        assert end == problem(speller, page) | {f"{page.number(b)}{r}{c}": s for (b, r, c), s in page.cells.items()}, task


WIDE = """
import random, sys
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
"""


def test_larger_numbers():
    """The methods don't depend on how long a number is. This is tried with longer rows than the sheet has."""
    subprocess.run([sys.executable, "-c", WIDE], cwd=ROOT, env={**os.environ, "PLACES": "40"}, check=True)
