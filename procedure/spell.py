"""Writes out the rules of procedure/rules.py one by one, in the language of procedure/interpreter.py, with the sheet and the relations
that they use. write_out() gives the whole file, and replay() has the interpreter make every move of a Page, rule by rule."""
import itertools
import re
from collections import defaultdict

from rules import BLANK, DIGITS, FOR, FROM, HALF, HOW, HOW1, HOW2, LETTER, NUMBERS, OP, PLACES, ROW1, ROW2, ROWS, SECOND, TALL, TALL_ROWS, TOP, Book, Page

WIDTH, GAP = PLACES + 3, 1
# The sheet has strips of 13 columns with a free column between them, and every line of a strip is used in the same way: three squares in
# front and ten behind them. Which lines are the first rows of boxes is only printed on the paper, as the numbers and letters in front.
SHAPES = dict(
    at="at{k}(l, v): in one line of a strip, l is the first square and v is {k} squares from the right end",
    row="row(l, v): in one line of a strip, l is the first square and v is one of the last ten",
    under="under{k}(n, l): n and l are first squares of lines of one strip, and l is {k} lines below n",
    left="left{k}(v, w): in one strip, at most 31 lines apart, v is {k} columns further left than w, or for 0 straight above or below",
    before="before(v, w): in one line of a strip, v is further left than w",
    upto="upto(v, w): in one line of a strip, v is further left than w, or v is w",
    together="together(v, u, w): in one line of a strip, v is as far left of u as w is from the right end",
    even="even(v, w): v and w are in two lines, at the same place of their strips")


class Rule:
    """One rule that is being written: its variables, and where each of them is: (box, row, a sum of column variables and a number)"""
    def __init__(self):
        self.at, self.where, self.body, self.seen = {}, [], [], {}

    def var(self, name, box, row, columns=(), off=0):
        self.seen[name] = box, row, columns, off
        return name

    def says(self, v, symbol):
        assert self.at.get(v, symbol) == symbol, (v, symbol)
        self.at[v] = symbol

    def holds(self, *fact):
        if fact not in self.where:
            self.where.append(fact)

    def text(self):
        conditions = [f"{v} : {s}" for v, s in self.at.items()] + [f"{l}({', '.join(vs)})" for l, *vs in self.where]
        return ", ".join(conditions) + " => " + ", ".join(f"{v} : {s}" for v, s in self.body)

    # ---- squares of a box

    def box(self, box, sign=None, number=None):
        """Its first square, and what it says there and for what it works out"""
        n = self.var(box, box, "0", (), LETTER)
        if number:
            self.says(n, number)
        if sign:
            self.says(self.fixed(box, "0", OP), sign)
        return n

    def front(self, box, row):
        """The square in front of a row"""
        if row == "0":
            return self.box(box)
        name = f"{box}{row}"
        if name not in self.seen:
            self.var(name, box, row, (), LETTER)
            self.holds(f"under{TALL_ROWS.index(row) + 1}", self.box(box), name)
            self.says(name, row)
        return name

    def fixed(self, box, row, k):
        name = f"{box}{row}{k}"
        if name not in self.seen:
            self.var(name, box, row, (), k)
            self.holds(f"at{k}", self.front(box, row), name)
        return name

    def some(self, box, row, v, off=0):
        """A square in this row at the place v + off. Two with the same v are tied to each other."""
        name = f"{box}{row}{v}{off if off else ''}".replace("-", "m")
        if name not in self.seen:
            other = next((n for n, (b, _, c, _) in self.seen.items() if b == box and c == (v,)), None)
            self.var(name, box, row, (v,), off)
            self.holds("row", self.front(box, row), name)
            if other:
                o = self.seen[other][3]
                self.holds(f"left{abs(off - o)}", *((name, other) if off >= o else (other, name)))
        return name

    def square(self, box, row, columns, off):
        if not columns:
            return self.fixed(box, row, off)
        if len(columns) == 1:
            return self.some(box, row, columns[0], off)
        name = f"{box}{row}{''.join(columns)}"
        if name not in self.seen:
            assert off == 0 and len(columns) == 2, columns
            self.var(name, box, row, columns, 0)
            self.holds("together", name, *(self.some(box, row, v) for v in columns))
        return name

    def place(self, box, condition):
        """A condition on places, such as c > 0 or c <= e < 5"""
        parts = re.split(r"\s*(<=|>=|<|>)\s*", condition)
        spot = lambda x: self.fixed(box, "0", int(x)) if x.isdigit() else self.some(box, "0", x)
        for a, sign, b in zip(parts[::2], parts[1::2], parts[2::2]):
            if ">" in sign:
                a, sign, b = b, sign.replace(">", "<"), a         # a is less than b: b is further left
            if a.isdigit() and sign == "<=":
                a, sign = str(int(a) - 1), "<"
            if a != "-1" and b != str(PLACES):
                self.holds("before" if sign == "<" else "upto", spot(b), spot(a))


def rows_of(size):
    return (TALL_ROWS if size > len(ROWS) else ROWS)[:size]


class Speller:
    def __init__(self, book: Book, prints, given, sheet):
        """prints: {is it for a large drawing?: {number: how many rows}}. given: {op: {row: the symbols a problem may have there}}"""
        self.book, self.prints = book, prints
        self.corners = {tall: layout(sizes, *sheet) for tall, sizes in prints.items()}
        self.held = self.symbols(given)

    def square(self, tall, number, row, c):
        x, y = self.corners[tall][number]
        return named(x + LETTER - c, y + ("0" + TALL_ROWS).index(row))

    def place(self, page, box, row, c):
        """The name of a square of a page"""
        return self.square(page.tall, page.number(box), row, c)

    def numbers(self, op):
        return [TALL] if self.book.ops[op]["tall"] else list(dict.fromkeys(n for sizes in self.prints.values() for n in sizes if n != TALL))

    # ---- which symbols can stand in which row: only those are copied

    def symbols(self, given):
        held = defaultdict(set)
        for op, rows in given.items():
            for name, symbols in rows.items():
                held[op, self.book.ops[op]["rows"][name]] |= set(symbols)
        calls, results, self.blanks, self.stacks = [], [], set(), set()
        for f in self.book.families:
            for env in self.envs(f):
                for (row, _, _), s in f.writes:
                    held[f.op, row].add(env.get(s, s))
            if f.call:
                op, takes, gives = f.call
                info = self.book.ops[op]
                for name, (src, how, extra) in zip(info["args"], takes):
                    to = held[op, info["rows"][name]]
                    self.blanks |= {(info["rows"][name], h) for h in ("ABCDEFGHIJ" if src == "|" else DIGITS if re.fullmatch("[a-z]", how) else [how]) if src == "|" or h in BLANK}
                    self.stacks |= {info["rows"][name]} if src == "|" else set()
                    if src == "#":
                        to |= {e[x] if x in e else x for e in self.envs(f) for x in extra} | {"_"}
                    else:
                        to |= set(extra) | ({"_"} if how not in "=<" else set())
                        if src == "|":
                            to |= {"×", "_"}
                        else:
                            calls.append(((f.op, src), (op, info["rows"][name]), how))
                for g, r in zip(gives, "ab"):
                    if g:
                        results.append((r, (op, "a" if g[1][0] == "+" else r), (f.op, "0" if g[0] == "!" else g[0]), g[1]))
        while True:
            before = sum(map(len, held.values()))
            for *_, a, b, _ in calls + results:
                held[b] |= held[a]
            if sum(map(len, held.values())) == before:
                break
        self.downs, self.ups = defaultdict(set), defaultdict(set)
        for (op, src), (_, to), how in calls:
            for h in DIGITS if re.fullmatch("[a-z]", how) else [how]:
                self.downs[src, to, h, self.book.ops[op]["tall"]] |= held[op, src]
        for r, source, (home, row), how in results:
            hows = DIGITS if re.fullmatch("[a-z]", how) else SECOND.values() if how[0] == "+" else [how]
            for h in hows:
                self.ups[r, "!" if row == "0" else row, h, self.book.ops[home]["tall"]] |= held[source]
        return held

    def envs(self, family):
        names = list(family.of)
        for values in itertools.product(*(family.of[k] for k in names)):
            env = family.value(dict(zip(names, values)))
            if env is not None:
                yield env

    # ---- one rule each

    def spelled(self, family, env, number=None, at=None):
        """A rule of the program itself. at: the places of the column variables that this rule is only for"""
        r, sym = Rule(), lambda s: env.get(s, s)
        r.box("p", self.book.ops[family.op]["sign"], number)
        at = at or {}

        def square(where):
            row, columns, off = where
            return r.square("p", row, tuple(c for c in columns if c not in at), off + sum(at[c] for c in columns if c in at))
        for where, s in family.here:
            r.says(square(where), sym(s))
        r.body = [(square(where), sym(s)) for where, s in family.writes]
        if family.places and not at:
            r.place("p", family.places)
        if not family.call:
            return r
        op, takes, gives = family.call
        info = self.book.ops[op]
        env = {**env, **{v: str(c) for v, c in at.items()}}
        r.box("q")
        put = lambda row, k, s: r.body.append((r.fixed("q", row, k), s))
        put("0", FOR, number)
        put("0", OP, info["sign"])
        for g, a, b in zip(gives, (ROW1, ROW2), (HOW1, HOW2)):
            if g:
                how = SECOND[env[g[1][1:]]] if g[1][0] == "+" else env.get(g[1], g[1])
                put("0", a, g[0])
                put("0", b, how)
        for name, (src, how, extra) in zip(info["args"], takes):
            row = info["rows"][name]
            how = SECOND[env.get(how, how)] if src == "|" else env.get(how, how)
            put(row, FROM, src)
            put(row, HOW, how)
            for i, d in enumerate(reversed(extra)):
                put(row, i, env.get(d, d))
            if how == ">":
                put(row, TOP, "_")
        r.front("q", rows_of(info["size"])[-1])                        # the box has enough rows
        return r

    def down(self, number, src, to, how, s):
        """A symbol of a row goes to a row of another box that says that it comes from there"""
        r = Rule()
        r.box("p", number=number)
        r.says(r.fixed("q", "0", FOR), number)
        v, t = self.across(r, "p", src, "q", to, how)
        r.says(r.fixed("q", to, FROM), src)
        r.says(r.fixed("q", to, HOW), how)
        r.says(v, s)
        r.body = [(t, s)]
        return r

    def up(self, number, which, row, how, s):
        """A symbol of a result goes to the box that it is for. which: a for the first one that is asked for, b for the second"""
        r = Rule()
        r.box("p", number=number)
        r.says(r.fixed("q", "0", FOR), number)
        r.says(r.fixed("q", "0", ROW1 if which == "a" else ROW2), row)
        r.says(r.fixed("q", "0", HOW1 if which == "a" else HOW2), how)
        if row == "!":
            v, t = r.fixed("q", which, 0), r.fixed("p", "0", 2 - int(how))
        elif how in SECOND.values():
            v, t = r.fixed("q", "a", 1), r.fixed("p", row, "ABCDEFGHIJ".index(how))
        elif how in DIGITS:
            v, t = r.fixed("q", which, 0), r.fixed("p", row, int(how))
        else:
            v, t = self.across(r, "q", which, "p", row, {"L": "5"}.get(how, how))
        r.says(v, s)
        r.body = [(t, s)]
        return r

    def across(self, r, a, one, b, other, how):
        """A square v in row `one` of box a, and the one in row `other` of box b that it is copied to."""
        r.front(a, one), r.front(b, other)
        if how in DIGITS and b == "q":
            return r.fixed(a, one, int(how)), r.fixed(b, other, 0)
        v, h, i = r.some(a, one, "c"), r.some(a, "0", "c"), r.some(b, "0", "c")
        r.holds("even", h, i)
        shift = {"=": 0, "R": 0, ":": 0, "<": 1, "5": HALF, ">": -1, "L": -HALF}[how]
        t = r.some(b, other, "c", shift)
        if how in "R:":
            r.place(a, f"c < {HALF}" if how == "R" else "c < 2")
        return v, t

    def blank(self, to, how, c):
        """The places that nothing is copied to"""
        r = Rule()
        r.says(r.front("q", to), to)
        r.says(r.fixed("q", to, HOW), how)
        r.body = [(r.fixed("q", to, c), "_")]
        return r

    def stack(self, row, to, c, k, s):
        """A column of a drawing goes to a row, from the bottom"""
        r = Rule()
        r.box("p", number=TALL)
        r.says(r.fixed("q", "0", FOR), TALL)
        r.says(r.fixed("q", to, FROM), "|")
        r.says(r.fixed("q", to, HOW), "ABCDEFGHIJ"[k])
        r.says(r.fixed("p", row, k), s)
        r.body = [(r.fixed("q", to, c), s)]
        return r

    def places(self, family):
        """The column variables that a call names a place by, and so has one rule for each place"""
        if not family.call:
            return []
        _, takes, gives = family.call
        used = {how for _, how, _ in takes} | {g[1].lstrip("+") for g in gives if g}
        return [v for v in family.columns if v in used]

    def every(self):
        """All rules: (name, rule)"""
        for f in self.book.families:
            named = self.places(f)
            spots = [dict(zip(named, x)) for x in itertools.product(range(PLACES), repeat=len(named))]
            spots = [x for x in spots if all(0 <= o + x[c[0]] < PLACES for (_, c, o), _ in [*f.here, *f.writes] if len(c) == 1 and c[0] in x)
                     and (not x or not f.allowed or f.allowed(**x))]
            assert not named or named == f.columns, f.name
            for env in self.envs(f):
                for at in spots:
                    for number in self.numbers(f.op) if f.call else [None]:
                        yield f.name, self.spelled(f, env, number, at)
        for (src, to, how, tall), symbols in self.downs.items():
            for n in [TALL] if tall else self.numbers("add"):
                for s in symbols:
                    yield "copy down", self.down(n, src, to, how, s)
        for (which, row, how, tall), symbols in self.ups.items():
            for n in [TALL] if tall else self.numbers("add"):
                for s in symbols:
                    yield "copy up", self.up(n, which, row, how, s)
        for to, how in sorted(self.blanks):
            for c in range({**BLANK, **{h: 9 for h in "ABCDEFGHIJ"}}[how], PLACES):
                yield "copy blank", self.blank(to, how, c)
        for c in range(9):
            for k, s, to in itertools.product(range(PLACES), "×_", sorted(self.stacks)):
                yield "copy stack", self.stack(self.pile[c], to, c, k, s)

    @property
    def pile(self):
        rows = next(self.book.ops[f.op]["rows"] for f in self.book.families if f.call and any(src == "|" for src, *_ in f.call[1]))
        return [rows[f"H{j}"] for j in range(1, 10)]


# ---- the sheet -------------------------------------------------------------------------------------------------------------

def layout(sizes, width, height):
    """{number: the left upper corner}, in the order given, from the top of each strip down"""
    corners, x, y = {}, 0, 0
    for n, size in sizes.items():
        if y + size + 1 > height:
            x, y = x + WIDTH + GAP, 0
        assert x + WIDTH <= width, "the sheet is too small"
        corners[n] = x, y
        y += size + 1
    return corners


def named(x, y):
    return f"{x}.{y}"


def relations(used, width, height):
    """Each relation that is used, with the squares it is true of"""
    strips = range(0, width - WIDTH + 1, WIDTH + GAP)
    lines = [(x, y) for x in strips for y in range(height)]
    at = lambda line, c: (line[0] + LETTER - c, line[1])
    for name in sorted(used):
        kind, k = re.fullmatch(r"([a-z]+)(\d*)", name).groups()
        k = int(k) if k else None
        if kind == "at":
            out = [(at(n, LETTER), at(n, k)) for n in lines]
        elif kind == "row":
            out = [(at(n, LETTER), at(n, c)) for n in lines for c in range(PLACES)]
        elif kind == "under":
            out = [(at((x, y), LETTER), at((x, y + k), LETTER)) for x, y in lines if y + k < height]
        elif kind == "left":
            out = [(at((x, y), d + k), at((x, z), d)) for x, y in lines for z in range(max(0, y - 31), min(height, y + 32)) for d in range(PLACES - k)]
        elif kind in ("before", "upto"):
            out = [(at(n, c), at(n, d)) for n in lines for c in range(PLACES) for d in range(c + (kind == "upto"))]
        elif kind == "together":
            out = [(at(n, c + d), at(n, c), at(n, d)) for n in lines for c in range(PLACES) for d in range(PLACES - c)]
        elif kind == "even":
            out = [(at(n, c), at(m, c)) for n in lines for m in lines if m != n for c in range(PLACES)]
        yield name, out


def write_out(speller, width, height, rules=None):
    """The whole file, or one with only these rules"""
    rules = rules or list(dict.fromkeys(r.text() for _, r in speller.every()))
    used = set(re.findall(r"([a-z]+\d*)\(", "\n".join(rules)))
    lines = [f"sheet {width} {height}"]
    lines += [f"cell {named(x, y)} {x}.5,{y}.5 : {x},{y} {x + 1},{y} {x + 1},{y + 1} {x},{y + 1}" for y in range(height) for x in range(width)]
    for name, rows in relations(used, width, height):
        lines.append(f"relation {name} {len(rows[0])}")
        lines += [f"holds {name} " + " ".join(named(*c) for c in cells) for cells in rows]
    seen = {s for r in rules for s in re.findall(r" : (\S+?)(?=,\s| =>|$)", r)} | {s for symbols in speller.held.values() for s in symbols} | set("*0" + TALL_ROWS) | set(speller.numbers("add")) | {TALL}
    return "\n".join([*lines, "symbols " + " ".join(sorted(seen)), *("rule " + r for r in rules)]) + "\n"


# ---- having the interpreter make the moves -----------------------------------------------------------------------------------

def steps(speller, page: Page):
    """Each move of the page as a rule and the square of each of its variables"""
    for m in page.moves:
        at, number = {}, None
        if m.kind in ("rule", "call"):
            family, at, env = m.detail[:3]
            number = page.number(m.box) if m.kind == "call" else None
            rule = speller.spelled(family, env, number, {v: at[v] for v in speller.places(family)})
            boxes = {"p": m.box, "q": m.detail[3] if m.kind == "call" else None}
        else:
            (to, row, c), (src, line, d) = m.writes[0], m.reads[0]
            s = page.cells[to, row, c]
            if m.kind == "up":
                gives = page.home[src][1]
                which = next(i for i, g in enumerate(gives) if g and g[0] == ("!" if row == "0" else row)
                             and ("ABCDEFGHIJ"[c] == g[1] and line == "a" and d == 1 or g[1] not in "ABCDEFGHIJ" and line == "ab"[i]))
                rule, boxes = speller.up(page.number(to), "ab"[which], *gives[which], s), {"p": to, "q": src}
                at = {"c": d}
            elif m.kind == "down":
                rule, boxes, at = speller.down(page.number(src), line, row, page.cells[to, row, HOW], s), {"p": src, "q": to}, {"c": d}
            elif m.kind == "blank":
                rule, boxes = speller.blank(row, page.cells[to, row, HOW], c), {"q": to}
            else:
                rule, boxes = speller.stack(line, row, c, d, s), {"p": src, "q": to}
        theta = {}
        for v, (b, r, columns, off) in rule.seen.items():
            theta[v] = speller.place(page, boxes[b], r, sum(at[x] for x in columns) + off)
        yield m.name, rule, theta


def problem(speller, page):
    """The sheet as it is at the start: what is printed on it, and the problem"""
    sizes = speller.prints[page.tall]
    f = {speller.square(page.tall, n, r, LETTER): n if r == "0" else r for n, size in sizes.items() for r in "0" + rows_of(size)}
    return f | {speller.place(page, *at): s for at, s in page.given.items()}


def replay(speller, subject, page, rules):
    """Have the interpreter make each move. rules: {text: rule}, filled as they come up"""
    f = problem(speller, page)
    todo = []
    for name, rule, theta in steps(speller, page):
        text = rule.text()
        if text not in rules:
            rules[text] = subject.rule(text, name)
        todo.append((rules[text], theta))
    return subject.follow(f, todo)
