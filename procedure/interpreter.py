#!/usr/bin/env python3
"""An interpreter for the language of procedure/formal-definition.md.

    python3 procedure/interpreter.py FILE                            check that FILE is a grid, relations, symbols and a program
    python3 procedure/interpreter.py FILE solve CELL:SYMBOL ...      and make moves from this problem until none is left, in one of the
                                                                     orders that a person could choose. Another order can end differently.

Nothing in a file is run as code. Every line is one of these, in any order:

    sheet W H                                     the width and the height of the sheet
    cell NAME X,Y : X,Y X,Y X,Y ...               a polygon by its corners in order, after the center of a circle of diameter 1 in it
    relation NAME M                               a relation that takes M cells
    holds NAME CELL ... CELL                      it is true of these cells, and of no others than those listed like this
    symbols S S S ...
    rule C, C, ... => V : S, V : S, ...           each C is  V : S  or  NAME(V, ..., V)  with a relation's name

Anything else is refused, apart from empty lines. A line that is there twice counts once, except that a second sheet, cell or relation
of the same name is refused. There is no notation for several rules in one, for any symbol, or for a calculation.

Some of what the definition allows can't be written in such a file, and is refused: a corner or a center whose numbers aren't whole
numbers, decimals or fractions, so no exact regular hexagon; a relation that takes no cell. A symbol is spelled without spaces, and if
it is longer than one sign it doesn't end in a comma. Other names also do without , : ( and ). Signs that Python counts as
not printable are refused, though a few that look blank still pass. Solving with a rule of many hundreds of cells can end in an error.

What the definition says and this program does NOT check, because it can't or because it doesn't know:

- "Its width w and height h are the same for all subjects." The definition gives no numbers, and each file states its own.
- A relation "is defined from the shapes and positions of the cells". It is given as the list of the cells it is true of. A list
  could hold anything, such as a table of sums, so somebody has to look at what the relations are.
- The definition says nothing about what a symbol looks like. Whether a person can write it in a cell, and tell it from the others, isn't
  checked.
- "It is stated without using the program." X, out and spec are not in the file. right, same_answers and stuck take them as Python
  values, and take them as they are. out(f) is None where out is undefined. An out that works something out, instead of reading an
  answer off the page, isn't noticed.

The definition doesn't limit how many cells one rule looks at, so a file can pass here and still have a rule that does a lot of work
at once. The most variables and the most conditions that any rule has are printed for that reason.

This file is locked: see procedure/interpreter.lock."""
import re
import sys
from fractions import Fraction
from itertools import combinations
from types import MappingProxyType


class Refused(Exception):
    """The file says something that the definition doesn't allow."""


def need(true, why):
    if not true:
        raise Refused(why)


# ---- 1. The grid and the symbols ------------------------------------------------------------------------------------------

def cross(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def on_segment(p, a, b):
    return cross(a, b, p) == 0 and min(a[0], b[0]) <= p[0] <= max(a[0], b[0]) and min(a[1], b[1]) <= p[1] <= max(a[1], b[1])


def sides(polygon):
    return list(zip(polygon, polygon[1:] + polygon[:1]))


def is_polygon(points):
    """At least three corners, and sides that meet only where one ends and the next begins"""
    if len(points) < 3 or len(set(points)) < len(points):
        return False
    edges = sides(points)
    for (i, (a, b)), (j, (c, d)) in combinations(enumerate(edges), 2):
        if j == i + 1 or (i == 0 and j == len(edges) - 1):
            shared, one, other = (b, a, d) if j == i + 1 else (a, b, c)
            if on_segment(one, shared, other) or on_segment(other, shared, one):
                return False
        elif (cross(a, b, c) > 0) != (cross(a, b, d) > 0) and (cross(c, d, a) > 0) != (cross(c, d, b) > 0) \
                or any((on_segment(c, a, b), on_segment(d, a, b), on_segment(a, c, d), on_segment(b, c, d))):
            return False
    return True


def triangles(polygon):
    """The polygon cut into triangles"""
    points = polygon if sum(a[0] * b[1] - a[1] * b[0] for a, b in sides(polygon)) > 0 else polygon[::-1]
    out = []
    while len(points) > 3:
        for i in range(len(points)):
            a, b, c = points[i - 1], points[i], points[(i + 1) % len(points)]
            if cross(a, b, c) == 0:
                break
            if cross(a, b, c) > 0 and not any(min(cross(a, b, p), cross(b, c, p), cross(c, a, p)) >= 0 for p in points if p not in (a, b, c)):
                out.append((a, b, c))
                break
        points = points[:i] + points[i + 1:]
    return out + [tuple(points)] * (cross(*points) != 0)


def triangles_overlap(s, t):
    """Both go round the same way. They don't overlap exactly when a side of one has all of the other on its outer side."""
    return not any(all(cross(a, b, p) <= 0 for p in other) for one, other in ((s, t), (t, s)) for a, b in sides(list(one)))


def holds_circle(polygon, center):
    """Does the circle of diameter 1 around the center lie in the polygon?"""
    inside, (x, y) = False, center
    for a, b in sides(polygon):
        if (a[1] > y) != (b[1] > y) and x < a[0] + (y - a[1]) * (b[0] - a[0]) / (b[1] - a[1]):
            inside = not inside
        dx, dy = b[0] - a[0], b[1] - a[1]
        t = max(Fraction(0), min(Fraction(1), ((x - a[0]) * dx + (y - a[1]) * dy) / (dx * dx + dy * dy)))
        if (a[0] + t * dx - x) ** 2 + (a[1] + t * dy - y) ** 2 < Fraction(1, 4):
            return False
    return inside


def check_grid(width, height, cells, centers):
    """"The sheet is a rectangle in the plane." "A grid is a finite set Q of polygons that lie on the sheet and don't overlap.
    The polygons are called cells. Each cell contains a circle of diameter 1." """
    need(width > 0 and height > 0, "the sheet is no rectangle")
    boxes = []
    for name, polygon in cells.items():
        need(is_polygon(polygon), f"cell {name} is no polygon")
        need(all(0 <= x <= width and 0 <= y <= height for x, y in polygon), f"cell {name} doesn't lie on the sheet")
        need(holds_circle(polygon, centers[name]), f"cell {name} doesn't contain the circle of diameter 1 around the point given")
        xs, ys = zip(*polygon)
        boxes.append((min(xs), max(xs), min(ys), max(ys), name, triangles(polygon)))
    boxes.sort(key=lambda b: b[0])
    near = []
    for box in boxes:
        near = [b for b in near if b[1] > box[0]]
        for b in near:
            if b[2] < box[3] and box[2] < b[3]:
                need(not any(triangles_overlap(s, t) for s in b[5] for t in box[5]), f"cells {b[4]} and {box[4]} overlap")
        near.append(box)


# ---- 2. Rules, and the file ------------------------------------------------------------------------------------------------

class Rule:
    """cond(r) => body(r). `at` is the set of conditions v : s, `where` the set of conditions l(v1, ..., vm), and `body` the set
    of expressions v : s. V(r) is the set of variables in the conditions."""
    def __init__(self, at, where, body):
        self.at, self.where, self.body = frozenset(at), frozenset(where), frozenset(body)
        self.variables = frozenset(v for v, _ in self.at) | frozenset(v for _, vs in self.where for v in vs)
        self.key = self.at, self.where, self.body

    def __eq__(self, other):
        return self.key == other.key

    def __hash__(self):
        return hash(self.key)


class Subject:
    """A grid Q, a set L of relations, a set of symbols and a program. The tasks of a subject are not in the file. cells: {name: polygon}, relations: {name: (m, set of m cells)}"""
    def __init__(self, text):
        size, self.cells, centers, self.relations, self.symbols, rules = None, {}, {}, {}, set(), []
        held = []
        for n, line in enumerate(text.split("\n"), 1):
            word, _, rest = line.strip().partition(" ")
            try:
                if word == "sheet":
                    need(size is None, "a second sheet")
                    size = [number(x) for x in rest.split()]
                    need(len(size) == 2, "a sheet has a width and a height")
                elif word == "cell":
                    left, _, corners = rest.partition(" : ")
                    name, center = left.split()
                    need(checked(name) not in self.cells, f"a second cell {name}")
                    self.cells[name], centers[name] = [point(p) for p in corners.split()], point(center)
                elif word == "relation":
                    name, m = rest.split()
                    need(name not in self.relations and re.fullmatch(r"[1-9][0-9]*", m), f"relation {rest}")
                    self.relations[checked(name)] = int(m), set()
                elif word == "holds":
                    held.append(rest.split() or [""])
                elif word == "symbols":
                    need(rest.isprintable(), "a symbol that can't be seen")
                    need(not any(len(s) > 1 and s.endswith(",") for s in rest.split()), "a symbol that ends in a comma")
                    self.symbols |= set(rest.split())
                elif word == "rule":
                    rules.append((n, rest))
                elif line.strip():
                    raise Refused(f"no line begins with {word}")
            except (Refused, ValueError, ZeroDivisionError) as e:
                raise Refused(f"line {n}: {e}") from None
        need(size is not None, "there is no sheet")
        self.sheet = size
        check_grid(*size, self.cells, centers)
        for name, *cells in held:
            need(name in self.relations and len(cells) == self.relations[name][0] and set(cells) <= set(self.cells), f"holds {name} {cells}")
            self.relations[name][1].add(tuple(cells))
        self.program = {self.rule(text, n) for n, text in rules}          # "A program is a finite set of rules."
        self.partial = {}

    def rule(self, text, n):
        """"cond(r) is a finite set of conditions, in which every variable in V(r) occurs. A condition has one of two forms. The form
        v : s, where v is a variable and s is a symbol [...]. The form l(v1, ..., vm), where l is a relation in L that takes m cells."
        "body(r) is a finite, nonempty set of expressions v : s." """
        at, where, writes, rest, body = [], [], [], text.strip(), False
        while True:
            m = re.match(r"([^\s:,()]+)\(([^()]*)\)(?=,\s| => |$)", rest)
            if m:
                variables = tuple(checked(v.strip()) for v in m[2].split(","))
                need(not body, f"line {n}: {m[0]} can't be written")
                need(m[1] in self.relations and len(variables) == self.relations[m[1]][0], f"line {n}: {m[0]} is no relation with so many cells")
                where.append((m[1], variables))
            else:
                m = re.match(r"([^\s:,()]+) : (\S+?)(?=,\s| => |$)", rest)
                need(m and m[2] in self.symbols, f"line {n}: {rest!r} doesn't begin with v : s, with a symbol s, or a relation between cells")
                (writes if body else at).append((checked(m[1]), m[2]))
            rest = rest[m.end():]
            if rest.startswith(" => "):
                need(not body, f"line {n}: a second =>")
                body, rest = True, rest[4:].strip()
            elif rest:
                rest = rest[1:].strip()
            else:
                break
        need(body, f"line {n}: a rule without =>")
        rule = Rule(at, where, writes)
        need({v for v, _ in writes} <= rule.variables, f"line {n}: a variable of the body is in no condition")
        return rule

    # ---- 4. Solving a problem ----------------------------------------------------------------------------------------------

    def filling(self, f):
        """"A filling is a partial function from Q to Sigma." """
        pairs = list(f.items() if hasattr(f, "items") else f)
        f = dict(pairs)
        need(len(f) == len(pairs), "two symbols in one cell")
        need(set(f) <= set(self.cells) and set(f.values()) <= self.symbols, "no filling of this grid with these symbols")
        return f

    def move(self, rule, theta, f):
        """The filling g that the instance (rule, theta) is a move to from f, or None if it isn't a move"""
        need(rule in self.program and set(theta) == rule.variables and set(theta.values()) <= set(self.cells), "no instance of a rule of the program")
        # "For each condition v : s of r, f(theta(v)) = s."
        if any(f.get(theta[v]) != s for v, s in rule.at):
            return None
        # "For each condition l(v1, ..., vm) of r, l is true of theta(v1), ..., theta(vm)."
        if any(tuple(theta[v] for v in vs) not in self.relations[l][1] for l, vs in rule.where):
            return None
        # "For each v : s in body(r), g(theta(v)) = s." "g agrees with f wherever f is defined, and g is defined at no other cells
        # except the cells theta(v) with v : s in body(r)."
        g = dict(f)
        for v, s in rule.body:
            if g.setdefault(theta[v], s) != s:
                return None
        # "g is not equal to f."
        return g if g != f else None

    def instances(self, rule, f):
        """Every theta for which all conditions of the rule are true"""
        held = {}
        for c, s in f.items():
            held.setdefault(s, []).append(c)
        if any(s not in held for _, s in rule.at):
            return
        symbol, sorts = {}, sorted(rule.where)
        for v, s in rule.at:
            if symbol.setdefault(v, s) != s:
                return

        def rows(l, vs, theta):
            """The cells that the relation is true of and that agree with theta"""
            known = tuple(i for i, v in enumerate(vs) if v in theta)
            if (l, known) not in self.partial:
                table = self.partial[l, known] = {}
                for cells in self.relations[l][1]:
                    table.setdefault(tuple(cells[i] for i in known), []).append(cells)
            return self.partial[l, known].get(tuple(theta[vs[i]] for i in known), ())

        def go(theta, left):
            if len(left) > 0:
                best = min(left, key=lambda c: len(rows(*c, theta)))
                free = [v for v in symbol if v not in theta]
                lone = min(free, key=lambda v: len(held[symbol[v]]), default=None)
                if lone is not None and len(held[symbol[lone]]) < len(rows(*best, theta)):
                    for c in held[symbol[lone]]:
                        yield from go({**theta, lone: c}, left)
                    return
                for cells in rows(*best, theta):
                    new = dict(theta)
                    if all(new.setdefault(v, c) == c for v, c in zip(best[1], cells)) and all(f.get(new[v]) == s for v, s in symbol.items() if v in new):
                        yield from go(new, [c for c in left if c != best])
                return
            free = next((v for v in symbol if v not in theta), None)
            if free is None:
                yield theta
                return
            for c in held[symbol[free]]:
                yield from go({**theta, free: c}, left)
        seen = set()
        for theta in go({}, sorts):
            key = frozenset(theta.items())
            if key not in seen:
                seen.add(key)
                yield theta

    def moves(self, f):
        """Every move from f: (rule, theta, g)"""
        f = self.filling(f)
        for rule in self.program:
            for theta in self.instances(rule, f):
                g = self.move(rule, theta, f)
                if g is not None:
                    yield rule, theta, g

    def follow(self, problem, steps):
        """The filling that these instances lead to, one after the other. Refused if one of them isn't a move."""
        f = self.filling(problem)
        for rule, theta in steps:
            f = self.move(rule, theta, f)
            need(f is not None, f"no move: {write(rule)} with {theta}")
        return f

    def reached(self, problem):
        """"A filling g can be reached from a problem x if there is a finite sequence of moves that starts at x and ends at g. The
        sequence may be empty." All of them, so this ends soon only for small problems."""
        start = self.filling(problem)
        seen, todo = {frozenset(start.items())}, [start]
        while todo:
            f = todo.pop()
            yield MappingProxyType(f)            # to look at, not to change
            for _, _, g in self.moves(f):
                if frozenset(g.items()) not in seen:
                    seen.add(frozenset(g.items()))
                    todo.append(g)

    def answers(self, problem, out):
        """"P(x) is the set of all answers out(g), where g can be reached from x and out(g) is defined." Here None is undefined."""
        return {out(g) for g in self.reached(problem)} - {None}


# ---- 5. Questions about a program ------------------------------------------------------------------------------------------

def right(subject, problems, out, spec):
    """"for every x in X, P(x) is not empty and is a subset of spec(x)" """
    def answers(x):
        need(isinstance(spec(x), (set, frozenset)), "spec(x) is no set")
        return spec(x)
    return all(a and a <= answers(x) for x in problems for a in [subject.answers(x, out)])


def same_answers(one, other, problems, out):
    """"P(x) = P'(x) for every x in X", for two programs of one subject"""
    need((one.sheet, one.cells, one.relations, one.symbols) == (other.sheet, other.cells, other.relations, other.symbols), "not the same grid, relations and symbols")
    return all(one.answers(x, out) == other.answers(x, out) for x in problems)


def stuck(subject, problem, out):
    """"some filling g can be reached from x such that out(g) is undefined and there is no move from g" """
    return any(out(g) is None and next(subject.moves(g), None) is None for g in subject.reached(problem))


# ---- reading and writing ---------------------------------------------------------------------------------------------------

def number(text):
    need(re.fullmatch(r"-?[0-9]+(\.[0-9]+|/[0-9]+)?", text), f"{text} is no number")
    return Fraction(text)


def point(text):
    x, y = text.split(",")
    return number(x), number(y)


def checked(name):
    need(re.fullmatch(r"[^\s:,()]+", name) and name.isprintable(), f"{name!r} can't be a name")
    return name


def write(rule):
    at = [f"{v} : {s}" for v, s in sorted(rule.at)]
    return ", ".join(at + [f"{l}({', '.join(vs)})" for l, vs in sorted(rule.where)]) + " => " + ", ".join(f"{v} : {s}" for v, s in sorted(rule.body))


def main(path, solve=None, *problem):
    need(solve in (None, "solve"), "after the file comes the word solve, and then the problem")
    with open(path, encoding="utf-8") as file:
        subject = Subject(file.read())
    print(f"{len(subject.cells)} cells, {len(subject.relations)} relations, {len(subject.symbols)} symbols, {len(subject.program)} rules. "
          f"No rule has more than {max((len(r.variables) for r in subject.program), default=0)} variables "
          f"and {max((len(r.at) + len(r.where) for r in subject.program), default=0)} conditions.")
    if not solve:
        return
    need(all(":" in p for p in problem), "a problem is given as CELL:SYMBOL CELL:SYMBOL ...")
    f = subject.filling([p.split(":", 1) for p in problem])
    while found := next(subject.moves(f), None):
        rule, theta, f = found
        print(write(rule), " with ", ", ".join(f"{v} = {c}" for v, c in sorted(theta.items())))
    print("One way to the end, where no move is left:", " ".join(f"{c}:{s}" for c, s in f.items()))


if __name__ == "__main__":
    try:
        if len(sys.argv) < 2:
            sys.exit(__doc__)
        main(*sys.argv[1:])
    except (Refused, OSError, UnicodeDecodeError) as e:
        sys.exit(f"refused: {e}")
