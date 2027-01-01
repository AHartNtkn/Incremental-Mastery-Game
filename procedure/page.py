"""Programs as procedure/formal-definition.md defines them: rules that write symbols in the cells of a grid of unit squares.

A rule with "for" is read as the set of rules that it stands for. Since a move never changes a symbol, every filling that can
be reached lies within one largest filling as long as no two moves disagree. solve() works that filling out, in a random order,
and raises Clash if two moves disagree."""
import random
import re
from collections import namedtuple
from itertools import product

Rule = namedtuple("Rule", "name places holds body table given")
Program = namedtuple("Program", "symbols relations rules")


class Clash(Exception):
    """Two moves that can't both be made."""


def choices(text):
    """The choices that a "for" allows, each as the symbols it names, with the symbols that follow from them."""
    text, _, where = text.partition(" where ")
    text, _, only = text.partition(" if ")
    names, domains = [], []
    for part in text.split(","):
        name, _, domain = part.partition(" in ")
        lo, hi = domain.split("..")
        names.append(name.strip())
        domains.append(range(int(lo), int(hi) + 1))
    for row in product(*domains):
        env = dict(zip(names, row))
        if only and not eval(only, {}, env):
            continue
        for eq in filter(None, where.split(";")):
            name, _, value = eq.strip().partition(" = ")
            env[name] = eval(value, {"max": max, "min": min, "int": int}, dict(env))
        yield names, {n: str(v) for n, v in env.items()}


def parse(text):
    text = re.sub(r"^#.*$", "", text, flags=re.M)
    symbols, relations, rules = set(), {}, []
    for block in re.split(r"\n(?=\S)", text):
        words = block.split()
        if not words:
            continue
        if words[0] == "symbols":
            symbols = set(words[1:])
        elif words[0] == "relation":
            relations[words[1]] = tuple(w if w in ("any", ">0") else int(w) for w in words[2:])
        elif words[0] == "rule":
            rules.append(rule(block, symbols, relations))
        else:
            raise SyntaxError(block)
    return Program(symbols, relations, rules)


def rule(block, symbols, relations):
    head, _, rest = re.sub(r"\s+", " ", block)[5:].partition(": ")
    name, _, family = head.partition(" for ")
    rows = list(choices(family)) if family else [([], {})]
    given, known = rows[0][0], set(rows[0][1])
    cond, _, body = rest.partition(" ==> ")
    places, holds = [], {}
    for rel, p, q, v, s in re.findall(r"(\w+)\((\w+), (\w+)\)|(\w+):(\S+?)(?=,? |,?$)", cond):
        if rel:
            places.append((relations[rel], p, q))
        else:
            holds[v] = s
    body = dict(re.findall(r"(\w+):(\S+?)(?=,? |,?$)", body))
    used = {v for _, p, q in places for v in (p, q)} | set(holds)
    wrong = [s for s in (*holds.values(), *body.values()) if s not in symbols and s not in known]
    if wrong or not set(body) <= used or not body:
        raise SyntaxError(f"{name}: {wrong or 'a cell that no condition mentions'}")
    table = {tuple(env[n] for n in given): env for _, env in rows}
    if any(env[s] not in symbols for env in table.values() for s in body.values() if s in env):
        raise SyntaxError(f"{name}: writes something that is no symbol")
    return Rule(name, places, holds, body, table, given)


def count(program):
    """How many rules the program has, a "for" counted as all that it stands for."""
    return sum(len(r.table) for r in program.rules)


def matches(r, page, size):
    """Every way to place the rule on the page: (its cells, the choice)."""
    rows, columns = size

    def fits(at, env, v, cell):
        if not (0 <= cell[0] < rows and 0 <= cell[1] < columns):
            return None
        if v in r.holds:
            want, got = r.holds[v], page.get(cell)
            if got is None:
                return None
            if want in r.given:
                if env.setdefault(want, got) != got:
                    return None
            elif want != got:
                return None
        at[v] = cell
        return True

    def go(at, env, left):
        if not left:
            row = r.table.get(tuple(env.get(n) for n in r.given))
            if row is not None:
                yield at, row
            return
        # the condition that leaves the fewest cells to try
        def cost(c):
            (dr, dc), p, q = c
            fixed = isinstance(dr, int) and isinstance(dc, int)
            return 0 if p in at and q in at else 1 if fixed and (p in at or q in at) else 2 if p in at or q in at else 3
        c = min(left, key=cost)
        rest = [x for x in left if x is not c]
        (dr, dc), p, q = c
        if p in at and q in at:
            d = at[q][0] - at[p][0], at[q][1] - at[p][1]
            if d[0] == dr and (dc == "any" or d[1] == dc or dc == ">0" and d[1] > 0):
                yield from go(at, env, rest)
            return
        known, new, sign = (p, q, 1) if p in at else (q, p, -1)
        row, col = at[known]
        cols = [col + sign * dc] if isinstance(dc, int) else [x for x in range(columns) if dc == "any" or (x - col) * sign > 0]
        for x in cols:
            a, e = dict(at), dict(env)
            if fits(a, e, new, (row + sign * dr, x)):
                yield from go(a, e, rest)

    first = next(v for v, s in r.holds.items() if s not in r.given)
    for cell, s in list(page.items()):
        if s == r.holds[first]:
            at, env = {}, {}
            if fits(at, env, first, cell):
                yield from go(at, env, r.places)


def moves(program, page, size):
    """Every move from the page: (the rule's name, the cells, what it writes)."""
    for r in program.rules:
        for at, row in matches(r, page, size):
            writes = {at[v]: row.get(s, s) for v, s in r.body.items()}
            if any(page.get(c) != s for c, s in writes.items()):
                yield r.name, at, writes


def solve(program, problem, size, seed=0):
    """(the largest filling, the moves made, in a random order)"""
    rnd, page, made = random.Random(seed), dict(problem), []
    while True:
        todo = list(moves(program, page, size))
        if not todo:
            return page, made
        rnd.shuffle(todo)
        for name, at, writes in todo:
            new = {c: s for c, s in writes.items() if c not in page}
            for c, s in writes.items():
                if page.get(c, s) != s:
                    raise Clash(name, c, page[c], s)
            if new:
                page.update(new)
                made.append((name, at, writes))


def show(page):
    """The page as text, a blank cell as a space."""
    rows = [r for r, _ in page]
    cols = [c for _, c in page]
    return "\n".join(" ".join(page.get((r, c), " ").replace("_", "·") for c in range(min(cols), max(cols) + 1)).rstrip()
                     for r in range(min(rows), max(rows) + 1))
