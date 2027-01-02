"""Writes a subject's rules in the language of procedure/interpreter.py, and looks for ways to solve problems with them.

The interpreter reads only single rules. A subject's rules come in families that differ in their symbols, such as one rule for every
two digits, so they are written here once per family, and text() writes out every rule of every family. Nothing here decides what is
allowed: solve() only proposes moves, and replay() has the interpreter make each of them, rule by rule.

The sheet is covered with boxes, 13 squares wide and up to 9 high, in strips with a free column between them. The first row of a box holds, from the left: its
number, which is printed on the paper, the number of the box it works for, a sign for what it works out, and where its two results
go, each as a row of that other box and a sign for how. Below are up to eight rows. Each has its letter, which is printed, the row of the
other box that it is copied from, and a sign for how, and then ten squares. Results stand in rows f and g. A sheet for problems with a large drawing
begins with one box as high as four.

In a family, X.c is the square in row X, c places from the right, and X.c+1 the one to the left of it."""
import os
import re
from collections import defaultdict, deque
from contextlib import contextmanager

NUMBERS = [chr(n) for n in (*range(0x2460, 0x2474), *range(0x3251, 0x3260), *range(0x32B1, 0x32C0), *range(0x3400, 0x3440))]
TALL = "★"
PLACES = int(os.environ.get("PLACES", 10))       # how many squares a row has. More than 10 only to try larger numbers than the sheet has room for
TOP, HALF = PLACES - 1, PLACES // 2
ROWS = "abcdefgh"
TALL_ROWS = ROWS + "ijklmnopqrstuvwxyzABCDEF"
LETTER, FROM, HOW = PLACES + 2, PLACES + 1, PLACES                                            # the places in front of a row
LABEL, FOR, OP, ROW1, HOW1, ROW2, HOW2 = PLACES + 2, PLACES + 1, PLACES, 9, 8, 7, 6             # in the first row, which also has three squares to note a sign
FLAG = {"h0": 2, "h1": 1, "h2": 0}
SECOND = dict(zip("0123456789", "ABCDEFGHIJ"))   # how: the symbol before the last one goes to this place. For a drawing: this column of it
DIGITS = "0123456789"


class Family:
    """Rules of one form. `here` and `writes` are lists of ((row, column variables, offset), symbol), where the column is their sum, where a symbol is a
    constant or the name of a parameter in `of`, which says what each parameter runs through, or in `let`, which works it out."""
    def __init__(self, name, op, here, writes, of, let, when, places, call, fact):
        self.name, self.op, self.here, self.writes, self.of, self.let = name, op, here, writes, of, let
        self.when, self.places, self.call, self.fact = when, places, call, fact
        self.allowed = eval(f"lambda {', '.join(sorted({v for (_, c, _), _ in [*here, *writes] for v in c}))}: {places}") if places else None
        self.columns = sorted({v for (_, c, _), _ in [*here, *writes] for v in c})
        self.cache, self.part = {}, None

    def value(self, env):
        """The parameters that are worked out, or None if there is no rule for these"""
        key = tuple(env[k] for k in self.of)
        if key not in self.cache:
            n = {k: int(v) if v in DIGITS else v for k, v in env.items()}
            ok = all(env[k] in self.of[k] for k in self.of) and (self.when is None or self.when(**n))
            self.cache[key] = {**env, **{k: str(f(**n)) for k, f in self.let.items()}} if ok else None
        return self.cache[key]


class Book:
    """All families of a subject"""
    def __init__(self):
        self.ops, self.signs, self.families, self.index = {}, {}, [], defaultdict(list)
        self.ups, self.downs, self.names, self.within = set(), set(), {}, None

    @contextmanager
    def part(self, name, by, place=None):
        """Work that is done inside a box instead of in one of its own, and so counts as if it had one. by: the rule that starts it. place: the
        column variable that tells several of them apart"""
        before, self.within = self.within, (name, by, place)
        yield
        self.within = before

    def op(self, name, sign, args, work="", out="", tall=False):
        """What a box can work out. The arguments stand in rows a, b and so on, and the results in a and b."""
        assert sign not in self.signs and len(sign) == 1, sign
        self.signs[sign] = name
        letters, rows = iter(TALL_ROWS if tall else ROWS), {}
        outs = out.split()
        rows |= dict(zip(outs, "ab")) if not tall else {}
        free = [x for x in letters if x not in rows.values()]
        rows |= dict(zip(args.split() + work.split(), free))
        if tall:
            rows |= dict(zip(outs, free[len(rows):]))
        assert len(rows) == len(args.split() + work.split() + outs), name
        self.ops[name] = dict(sign=sign, rows=rows, size=len(rows), args=args.split(), out=outs, tall=tall)
        self.now = name

    def cell(self, text):
        row, _, column = text.partition(".")
        if row in FLAG:
            return "0", (), FLAG[row]
        parts = re.findall(r"[a-z]|[+-]?\d+", column.replace("top", str(TOP)))
        return self.ops[self.now]["rows"][row], tuple(x for x in parts if x.isalpha()), sum(int(x) for x in parts if not x.isalpha())

    def terms(self, text, known):
        out = []
        for t in text.split():
            place, _, s = t.partition(":")
            out.append((self.cell(place), s if s in known else s.strip("'")))
        return out

    def rule(self, name, text, when=None, places=None, fact="", **names):
        """text: conditions => what is written. A name that is a string is a parameter and what it runs through, and a function works one out."""
        of, let = {k: v for k, v in names.items() if not callable(v)}, {k: v for k, v in names.items() if callable(v)}
        here, writes = text.split("=>")
        self.add(Family(name, self.now, self.terms(here, names), self.terms(writes, names), of, let, when, places, None, fact))

    def call(self, name, text, op, args, results="-", when=None, places=None, fact="", **names):
        """text => take a free box to work out op. args, for each of its rows, where it comes from:
              X=  the same row; X<0 one place to the left, with 0 behind; X> one place to the right; X:2 the last two places;
              X:L, X:R the left or the right half; X.k only the symbol k places from the right; H|k column k of a drawing; '90 these digits
        results: X=, X<, X:L, X:R as above, X.k for the last symbol, X+k for the one before it, h0 to note a sign, - for nowhere"""
        of, let = {k: v for k, v in names.items() if not callable(v)}, {k: v for k, v in names.items() if callable(v)}
        here, _, writes = text.partition("=>")
        rows, takes, gives = self.ops[self.now]["rows"], [], []
        for a in args.split():
            if a[0] == "'":
                takes.append(("#", ",;"[len(a) - 2], a[1:]))
                continue
            x, how = re.fullmatch(r"(\w+)(.+)", a).groups() if not re.search(r"[.|]", a) else re.fullmatch(r"(\w+)([.|].)", a).groups()
            if how[0] == "|":
                takes.append(("|", how[1], ""))
            else:
                takes.append((rows[x], {"<0": "<", ":2": ":", ":L": "L", ":R": "R"}.get(how, how.lstrip(".")), "0" if how == "<0" else ""))
        for r in results.split():
            x, how = re.fullmatch(r"(\w*)(.*)", r).groups()
            gives.append(None if r == "-" else ("!", x[1]) if x in FLAG else (rows[x], SECOND.get(how[1:], how) if how[0] == "+" else how.lstrip(".:")))
        self.add(Family(name, self.now, self.terms(here, names), self.terms(writes, names), of, let, when, places, (op, takes, gives), fact))

    def add(self, family):
        for (_, c, _), _ in family.writes:
            assert set(c) <= {v for (_, vs, _), _ in family.here for v in vs}, family.name
        for (_, s) in family.here:
            assert s in family.of or len(s) == 1, (family.name, s)
        self.families.append(family)
        family.part = self.within
        if not family.here:
            self.index[family.op, "0"].append((family, None))
        for i, ((row, _, _), _) in enumerate(family.here):
            self.index[family.op, row].append((family, i))
        if family.name not in self.names:
            self.names[family.name] = family.op


# ---- solving ---------------------------------------------------------------------------------------------------------------

def down(how, c):
    """The place that a symbol from place c is copied to, or None"""
    if how == "=":
        return c
    if how == "<":
        return c + 1 if c < TOP else None
    if how == ">":
        return c - 1 if c else None
    if how == ":":
        return c if c < 2 else None
    if how == "L":
        return c - HALF if c >= HALF else None
    if how == "R":
        return c if c < HALF else None
    return 0 if how in DIGITS and c == int(how) else None


def up(how, c):
    """The place that a result's symbol from place c goes to, or None"""
    if how in "=<":
        return down(how, c)
    if how == "L":
        return c + HALF if c < HALF else None
    if how == "R":
        return c if c < HALF else None
    if how in DIGITS:
        return int(how) if c == 0 else None
    return "ABCDEFGHIJ".index(how) if c == 1 else None


BLANK = {",": 1, ";": 2, ":": 2, "L": HALF, "R": HALF, **{d: 1 for d in DIGITS}}   # from this place on, nothing is copied


class Move:
    __slots__ = "name", "box", "kind", "writes", "reads", "detail"

    def __init__(self, name, box, kind, writes, reads, detail):
        self.name, self.box, self.kind, self.writes, self.reads, self.detail = name, box, kind, writes, reads, detail


class Page:
    """A page that fills up. Box 0 is the one that the problem stands in: the smallest one with enough rows. boxes: how many rows each has, as they are
    printed on the sheet."""
    def __init__(self, book, op, rows, flags=None, boxes=(8,) * 70, rng=None):
        self.book, self.cells, self.op, self.by, self.moves, self.rng = book, {}, {}, {}, [], rng
        size = book.ops[op]["size"]
        self.first = 0 if book.ops[op]["tall"] else min((b for b, n in enumerate(boxes) if n >= size), key=lambda b: boxes[b])
        boxes = [boxes[self.first if b == 0 else 0 if b == self.first else b] for b in range(len(boxes))]
        self.tasks, self.slots, self.children, self.args, self.boxes = [], set(), defaultdict(list), {}, boxes
        self.queue, self.home, self.free = deque(), {}, list(range(1, len(boxes)))
        self.given = {(0, "0", OP): book.ops[op]["sign"], (0, "0", FOR): "*"}
        for name, text in rows.items():
            row = book.ops[op]["rows"][name]
            self.given |= {(0, row, c): s for c, s in (text if isinstance(text, dict) else dict(enumerate(reversed(text.rjust(PLACES, "_"))))).items()}
        self.op[0] = op
        self.put(None, self.given)

    def put(self, move, writes):
        new = [k for k in writes if k not in self.cells]
        for k in writes:
            if self.cells.get(k, writes[k]) != writes[k]:
                return False
        if not new:
            return False
        if move:
            self.moves.append(move)
        for k in new:
            self.cells[k] = writes[k]
            self.by[k] = len(self.moves) - 1 if move else None
        self.queue.extend(new)
        return True

    def look(self, key):
        """What can be done now that this square is filled: [(family, box, env)], and copies"""
        box, row, c = key
        op, s = self.op[box], self.cells[key]
        for family, i in self.book.index.get((op, row), ()):
            (_, vs, off), _ = family.here[i] if i is not None else ((0, (), OP), 0)
            ways = [{}]
            for v in vs[:-1]:
                ways = [{**w, v: k} for w in ways for k in range(PLACES)]
            if vs:
                ways = [{**w, vs[-1]: c - off - sum(w.values())} for w in ways]
                ways = [w for w in ways if 0 <= w[vs[-1]] < PLACES]
            elif off != c:
                continue
            for v in family.columns:
                if v not in vs:
                    ways = [{**w, v: k} for w in ways for k in range(PLACES)]
            for at in ways:
                if family.allowed and not family.allowed(**at):
                    continue
                env, reads = {}, []
                for (r, v, o), sym in family.here:
                    k = box, r, sum(at[x] for x in v) + o
                    have = self.cells.get(k)
                    if have is None or (env.setdefault(sym, have) != have if sym in family.of else have != sym):
                        break
                    reads.append(k)
                else:
                    env = family.value(env)
                    if env is not None:
                        yield family, at, env, reads
        for i, give in enumerate(self.home[box][1]) if row in "ab" and box and op and c < PLACES else ():
            if give and row == ("a" if give[1] in "ABCDEFGHIJ" else "ab"[i]):
                to = (self.home[box][0], "0", 2 - int(give[1])) if give[0] == "!" and c == 0 else None
                if give[0] != "!" and up(give[1], c) is not None:
                    to = self.home[box][0], give[0], up(give[1], c)
                if to:
                    yield "up", to, s, [key]
        for child, src, r, how in self.children[box]:
            if src == row and c < PLACES and down(how, c) is not None:
                yield "down", (child, r, down(how, c)), s, [key]
            if src == "|" and "ABCDEFGHIJ".index(how) == c and row in self.stack:
                yield "stack", (child, r, self.stack.index(row)), s, [key]

    def act(self, found, box):
        family, at, env, reads = found
        if family in ("up", "down", "stack"):
            self.put(Move("copy " + family, box, family, [at], reads, None), {at: env})
            return
        sym = lambda s: env.get(s, s)
        own = {(box, r, sum(at[x] for x in v) + o): sym(s) for (r, v, o), s in family.writes}
        if any(not 0 <= k[2] < PLACES and k[1] != "0" for k in own):
            return
        if not family.call:
            self.put(Move(family.name, box, "rule", list(own), reads, (family, at, env)), own)
            return
        self.tasks.append((family, at, env, reads, own, box))

    def claim(self, task):
        family, at, env, reads, own, box = task
        env = {**env, **{v: str(c) for v, c in at.items()}}
        op, takes, gives = family.call
        gives = [g and (g[0], str(env.get(g[1], g[1]))) for g in gives]
        gives = [g and (g[0], SECOND[env[g[1][1:]]] if g[1][0] == "+" else g[1]) for g in gives]
        slot = box, family.name, tuple(gives) if any(gives) else tuple(sorted(at.items()))
        if slot in self.slots or any(self.cells.get(k, s) != s for k, s in own.items()):
            return False
        fits = [b for b in self.free if self.boxes[b] >= self.book.ops[op]["size"]]
        if not fits:
            raise MemoryError("no free box")
        small = min(self.boxes[b] for b in fits)
        fits = [b for b in fits if self.boxes[b] == small]
        q = fits[0] if self.rng is None else self.rng.choice(fits)
        self.free.remove(q)
        writes, sign = dict(own), self.book.ops[op]["sign"]
        writes |= {(q, "0", FOR): self.number(box), (q, "0", OP): sign}
        for g, r, h in zip(gives, (ROW1, ROW2), (HOW1, HOW2)):
            if g:
                writes |= {(q, "0", r): g[0], (q, "0", h): g[1]}
        rows = self.book.ops[op]["rows"]
        kids = []
        for name, (src, how, extra) in zip(self.book.ops[op]["args"], takes, strict=True):
            r, how = rows[name], env.get(how, how)
            how = SECOND[how] if src == "|" else how
            writes |= {(q, r, FROM): src, (q, r, HOW): how}
            if src == "#":
                extra = "".join(env.get(x, x) for x in extra)
                writes |= {(q, r, i): d for i, d in enumerate(reversed(extra))}
            elif extra:
                writes[q, r, 0] = extra
            if how == ">":
                writes[q, r, TOP] = "_"
            kids.append((q, src, r, how))
        self.slots.add(slot)
        self.op[q], self.home[q] = op, (box, gives + [None] * (2 - len(gives)))
        move = Move(family.name, box, "call", list(writes), reads, (family, at, env, q))
        assert self.put(move, writes)
        me = len(self.moves) - 1
        for q, src, r, how in kids:
            self.children[box].append((q, src, r, how))
            if how in BLANK:
                for c in range(BLANK[how], PLACES):
                    self.put(Move("copy blank", q, "blank", [(q, r, c)], [(q, r, HOW)], None), {(q, r, c): "_"})
            for c in range(PLACES):
                if src in ("#", "|"):
                    if src == "|":
                        k = box, self.stack[c] if c < len(self.stack) else "", "ABCDEFGHIJ".index(how)
                        if k in self.cells:
                            self.put(Move("copy stack", box, "stack", [(q, r, c)], [k, (q, r, FROM)], None), {(q, r, c): self.cells[k]})
                elif (box, src, c) in self.cells and down(how, c) is not None:
                    to = q, r, down(how, c)
                    self.put(Move("copy down", box, "down", [to], [(box, src, c), (q, r, FROM)], None), {to: self.cells[box, src, c]})
        return True

    @property
    def stack(self):
        rows = self.book.ops[self.op[0]]["rows"]
        return [rows[f"H{j}"] for j in range(1, 10)] if "H1" in rows else []

    def number(self, box):
        if self.tall:
            return NUMBERS[box - 1] if box else TALL
        return NUMBERS[self.first if box == 0 else 0 if box == self.first else box]

    @property
    def tall(self):
        return self.book.ops[self.op[0]]["tall"]

    def run(self, done):
        """Make moves until done(cells) gives an answer: everything that only fills squares first, and then the work that was asked for
        last. With rng, in any order, until no move is left."""
        pending = []
        while True:
            while self.queue:
                key = self.queue.popleft()
                found = [(f, key[0]) for f in self.look(key)]
                if self.rng is None:
                    for f, box in found:
                        self.act(f, box)
                else:
                    pending += found
            if self.rng is not None and pending and (not self.tasks or self.rng.random() < .8):
                k = self.rng.randrange(len(pending))
                pending[k], pending[-1] = pending[-1], pending[k]
                self.act(*pending.pop())
                continue
            if self.rng is None and (a := done(self.cells)) is not None:
                return a
            if self.tasks:
                if self.rng is None:
                    k = max(range(len(self.tasks)), key=lambda i: (self.tasks[i][5], -self.book.families.index(self.tasks[i][0])))
                else:
                    k = self.rng.randrange(len(self.tasks))
                self.claim(self.tasks.pop(k))
                continue
            if not pending and not self.queue:
                return done(self.cells)
