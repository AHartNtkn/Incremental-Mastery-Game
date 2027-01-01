"""Programs as procedure/formal-definition.md defines them: rules that write symbols in the cells of a grid of unit squares.

    rule add.sum: k at 1..10; t in 0 1; o in 0..9
      + _ (2,k) 0 (13-k,4) t o ==> (1,k) o (2,k-1) t

The cells of a rule are given by how many rows down and columns right of its first cell they lie, which is (0,0) and holds the
first symbol. More symbols go in the cells to the right. "in" lists symbols, and the rule stands for one rule for each choice.
"at" lists places: the same rule holds at each of them, so they are part of the relation between its cells. "if" leaves choices
or places out, and "x = ..." names what follows from a choice.

    plan perimeter
      + 6: 1 2
      3 = 7

stands for rules that copy rows. Row r is r rows below the word "perimeter", with a number in columns 1 to 7. "+ 6: 1 2" writes +
in row 6, with row 1 above it and row 2 behind it. A word instead of a sign has what follows it in the rows below. "3 = 7" copies
row 7 to row 3, "r+c" starts c columns further right, and #90 is the number 90. "when 10,0 < >:" in front asks for one of these
symbols in row 10, column 0.

Since a move never changes a symbol, every filling that can be reached lies within one largest filling as long as no two moves
disagree. solve() works that filling out, in a random order, and raises Clash if two moves disagree."""
import random
import re
from collections import defaultdict, namedtuple
from itertools import product

# cells and writes: (row, column, symbol or name); spots: the choices of places; table: {choice of symbols: all names}
Rule = namedtuple("Rule", "name cells writes spots names table")
Program = namedtuple("Program", "symbols rules index")
ROW = 100000
CELL = re.compile(r"\(([^(),\s]+),([^(),\s]+)\)")
SIGNS = ["+", "-", "*", "/", "<>"]


class Clash(Exception):
    """Two moves that can't both be made."""


def listed(text):
    out = []
    for w in text.split():
        lo, dots, hi = w.partition("..")
        out += range(int(lo), int(hi) + 1) if dots else [int(w) if w.isdigit() else w]
    return out


def choices(names, domains, test=None, follow=()):
    for row in product(*domains):
        env = dict(zip(names, row))
        if test and not eval(test, {"int": int}, env):
            continue
        for name, value in follow:
            env[name] = eval(value, {"int": int, "str": str, "max": max, "min": min}, dict(env))
        yield env


def cells(text):
    row, col, n, out = "0", "0", 0, []
    for w in text.split():
        m = CELL.fullmatch(w)
        if m:
            row, col, n = m[1], m[2], 0
        else:
            out.append((row, f"{col}+{n}" if n else col, w))
            n += 1
    return out


def rule(name, head, conditions, writes, symbols):
    places, symbolic, follow, tests = [], [], [], []
    for part in filter(None, (p.strip() for p in head.split(";"))):
        if part.startswith("if "):
            tests.append(part[3:])
        elif " at " in part:
            n, _, d = part.partition(" at ")
            places += [(x, listed(d)) for x in n.split()]
        elif re.match(r"[\w ]+ in ", part) and not re.match(r"\w+ = ", part):
            n, _, d = part.partition(" in ")
            symbolic += [(x, listed(d)) for x in n.split()]
        else:
            n, _, v = part.partition(" = ")
            follow.append((n, v))
    at, names = [n for n, _ in places], [n for n, _ in symbolic]
    chosen = set(names)        # what depends on the choice of symbols
    def uses(t):
        return any(re.search(rf"\b{n}\b", t) for n in chosen)
    for n, v in follow:
        if uses(v):
            chosen.add(n)
    spots = list(choices(at, [d for _, d in places], " and ".join(f"({t})" for t in tests if not uses(t)),
                         [f for f in follow if f[0] not in chosen]))
    at += [n for n, _ in follow if n not in chosen]
    follow = [f for f in follow if f[0] in chosen]
    rows = list(choices(names, [d for _, d in symbolic], " and ".join(f"({t})" for t in tests if uses(t)), follow))
    table = {tuple(str(env[n]) for n in names): {n: str(v) for n, v in env.items()} for env in rows}
    have, write = cells(conditions), cells(writes)
    known = {*at, *names, *(n for n, _ in follow)}
    wrong = {s for _, _, s in have + write if s not in known and s not in symbols}
    wrong |= {env[n] for env in table.values() for n in env if env[n] not in symbols and any(s == n for _, _, s in write)}
    if wrong or not write or have[0][2] in known or any(n not in [s for _, _, s in have] for n in names):
        raise SyntaxError(f"{name}: {wrong or 'not a rule'}")
    code = [(compile(r, name, "eval"), compile(c, name, "eval")) for r, c, _ in have + write]
    def placed(env):
        offs = [eval(r, {}, env) * ROW + eval(c, {}, env) for r, c in code]
        syms = [str(env[s]) if s in at else s for _, _, s in have + write]
        return list(zip(offs, syms))
    n = len(have)
    return Rule(name, have, write, [(p[:n], p[n:]) for p in map(placed, spots)], names, table)


def plan(block, symbols):
    """The rules that the lines of a plan stand for."""
    head, *lines = block.strip().split("\n")
    for task in head.split()[1:]:
        for number, line in enumerate(lines, 1):
            line = line.strip()
            head, have = "", task
            m = re.match(r"when (.*?): (.*)", line)
            if m:
                line = m[2]
                for i, one in enumerate(m[1].split(" & ")):
                    cell, *syms = one.split()
                    head += f"w{i} in {' '.join(syms)}; "
                    have += f" ({cell}) w{i}"
            def copy(a, b):
                (r, _, c), (q, _, d) = a.partition("+"), b.partition("+")
                return rule(f"{task}.{number}.{b}", head + "k at 1..8; s in 0..9 _", f"{have} ({r},{c or 0}+k) s", f"({q},{d or 0}+k) s", symbols)
            if " = " in line:
                b, a = line.split(" = ")
                yield copy(a, b)
                continue
            if line.startswith("put "):
                yield rule(f"{task}.{number}", head, have, line[4:], symbols)
                continue
            sign, where, args = re.fullmatch(r"(\S+) ([\d+]+): (.*)", line).groups()
            r, _, c = where.partition("+")
            r, c = int(r), int(c or 0)
            write = f"({r},{c}) {sign}"
            for i, a in enumerate(args.split()):
                to = r + i + (0 if sign not in SIGNS else -1) + (sign not in SIGNS)
                if a[0] == "#":
                    write += f" ({to},{c + 1}) " + " ".join(a[1:].rjust(7, "_")) + " _"
                else:
                    yield copy(a, f"{to}+{c}")
            yield rule(f"{task}.{number}", head, have, write, symbols)


def parse(text):
    text = re.sub(r"^#.*$", "", text, flags=re.M)
    symbols, rules = set(), []
    for block in re.split(r"\n(?=\S)", text):
        words = block.split()
        if not words:
            continue
        if words[0] == "symbols":
            symbols |= {str(s) for s in listed(" ".join(words[1:]))}
        elif words[0] == "plan":
            rules += plan(block, symbols)
        elif words[0] == "rule":
            first, _, rest = block.partition("\n")
            name, _, head = first[5:].partition(":")
            conditions, _, writes = rest.partition(" ==>")
            rules.append(rule(name, head, conditions, writes, symbols))
        else:
            raise SyntaxError(block)
    names = [r.name for r in rules]
    if len(set(names)) < len(names):
        raise SyntaxError(f"the same name twice: {[n for n in names if names.count(n) > 1]}")
    return program(symbols, rules)


def program(symbols, rules):
    # {a symbol: {(how far its cell is from the first one, the first symbol): the rules and places where it is so}}
    index = defaultdict(lambda: defaultdict(list))
    for r in rules:
        for spot in r.spots:
            for off, s in spot[0]:
                for t in {env[s] for env in r.table.values()} if s in r.names else [s]:
                    index[t][off, spot[0][0][1]].append((r, spot))
    return Program(symbols, rules, {s: list(d.items()) for s, d in index.items()})


def count(program):
    """How many rules the program has, each choice of symbols counted."""
    return sum(len(r.table) for r in program.rules)


def solve(program, problem, seed=0):
    """(the largest filling, the moves made, in a random order: the rule, the cells it filled and the cells it looked at)"""
    rnd, page, made, todo = random.Random(seed), {}, [], []

    def write(new):
        page.update(new)
        for cell, symbol in new.items():
            for (off, first), found in program.index.get(symbol, ()):
                base = cell - off
                if page.get(base) != first:
                    continue
                for r, (have, writes) in found:
                    env = {}
                    for o, s in have:
                        got = page.get(base + o)
                        if got is None or (env.setdefault(s, got) if s in r.names else s) != got:
                            break
                    else:
                        env = r.table.get(tuple(env[n] for n in r.names))
                        if env is not None:
                            todo.append((r.name, {base + o: env.get(s, s) for o, s in writes}, [base + o for o, _ in have]))

    write({r * ROW + c: s for (r, c), s in problem.items()})
    while todo:
        i = rnd.randrange(len(todo))
        todo[i], todo[-1] = todo[-1], todo[i]
        name, writes, reads = todo.pop()
        new = {}
        for cell, s in writes.items():
            old = page.get(cell)
            if old is None:
                if cell < 0 or cell % ROW > ROW // 2:
                    raise Clash(name, "off the sheet")
                new[cell] = s
            elif old != s:
                raise Clash(name, divmod(cell, ROW), old, s)
        if new:
            made.append((name, tuple(new), reads))
            write(new)
    return {divmod(c, ROW): s for c, s in page.items()}, made


def show(page, rows=range(100), columns=range(60)):
    """A part of the page as text, a blank cell as a space."""
    lines = [" ".join(page.get((r, c), " ").replace("_", "·")[0] for c in columns).rstrip() for r in rows]
    return "\n".join(f"{r:3} {t}" for r, t in zip(rows, lines) if t)
