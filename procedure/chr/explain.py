"""Walkthrough text made from a trace of a subject's CHR program (procedure/content-creation.md, "Walkthrough text can come
from the program").

Every number or digit counts some unit. The givens' units are declared, and one entry for each kind of step says what it
does to the units and how to put it in words. The engine carries the units along the trace, and refuses a step that puts
together two counts of different units. The engine knows nothing about the subject.
"""
from collections import defaultdict
from copy import copy
from functools import lru_cache

from .language import parse
from .run import Board


@lru_cache(maxsize=4)
def compiled(program):
    return Board(parse(program))


def ran(program, start, signs):
    """The board after the program's work. Compiling takes most of the time, and is done once."""
    b = copy(compiled(program))
    b.run([start, ("right", (0,))], signs)
    return b


class Step:
    """One mark of a trace, as an entry sees it."""
    def __init__(self, b, unit, args, asker):
        self.b, self.unit, self.args, self.asker = b, unit, args, asker

    def value(self, k):
        a = self.args[k]
        if type(a) is tuple and (a in self.b.signs or a not in self.b.lines):
            return self.b.known(a)
        line = self.b.lines.get(a)
        return a if line is None else int("".join(str(line[i]) for i in sorted(line, reverse=True) if line[i] != "_"))

    def of(self, k):
        return self.unit.get(self.args[k])

    def gives(self, k, unit):
        """Argument k counts this unit. If its unit is known already, the two have to agree."""
        a = self.args[k]
        if type(a) is int:
            return
        if self.unit.setdefault(a, unit) != unit and self.value(k):
            raise ValueError(f"{self.value(k)} would count {unit}, and counts {self.unit[a]}")

    def alike(self, j, k):
        """The two have to count the same unit."""
        if self.of(j) != self.of(k):
            raise ValueError(f"{self.value(j)} counts {self.of(j)}, and {self.value(k)} counts {self.of(k)}")


def explain(program, start, signs, unit, entries):
    """Yields the text of each step. An entry is found by the step's name, or by who asked for it and its name. An entry
    marked whole is not looked into: it is a skill the player has."""
    b = ran(program, start, signs)
    kids = defaultdict(list)
    for (par, piece, child), wrote in zip(b.links, b.wrote):
        if child is not None:
            kids[par[0]].append(child)
        elif b.pieces[piece][0] == "rule":              # a rule can also write in a square itself
            kids[par[0]].append(("write", (wrote,)))
    def visit(m):
        said, after = [], []
        for k in kids[m]:
            name, args = b.marks[k] if type(k) is int else k
            e = entries.get((b.marks[m][0], name)) or entries.get(name)
            if e:
                text = e["say"](Step(b, unit, args, b.marks[m]))
                if text:
                    said.append(text)
            if type(k) is int and not (e and e.get("whole")):
                after.append(k)
        if said:
            yield said if type(said[0]) is dict else " ".join(said)
        for k in after:
            yield from visit(k)
    yield from visit(0)


def steps(program, start, signs):
    """Every step of a trace, from the first one down, each with what it asked for right after it: (name, Step)."""
    b = ran(program, start, signs)
    kids = defaultdict(list)
    for par, _, child in b.links:
        if child is not None:
            kids[par[0]].append(child)
    def visit(m, asker):
        name, args = b.marks[m]
        yield name, Step(b, {}, args, asker)
        for k in kids[m]:
            yield from visit(k, b.marks[m])
    yield from visit(0, None)
