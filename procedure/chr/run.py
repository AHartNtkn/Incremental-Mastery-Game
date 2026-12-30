"""Run a CHR program: one rule at a time, on one new constraint (here: mark) or square at a time.

Every firing is recorded with the marks in its head and what it wrote, so that after the work is done it can be said which
rules finishing a mark took.
"""
from collections import defaultdict, deque

from .language import Place, Square, Var, names

EDGE = 12          # the board ends here: a blank beyond a blank is seen at once


class Board:
    """Compiles the rules into Python functions, one for each item of a cue that can come last."""

    LATE = False

    def __init__(self, prog):
        self.facts, self.rules = prog.facts, prog.rules
        self.ids = {}
        self.fixes, self.lookup = {}, {}
        self.on_mark, self.on_sign, self.any_sign = defaultdict(list), defaultdict(list), []
        for n, r in enumerate(self.rules):
            for j in range(len(r.body)):
                self.number("rule", n, j)
        for f, rows in self.facts.items():       # all numbers are given out in advance
            width = len(rows[0])
            for known in range(1, 1 << width):
                given = tuple(i for i in range(width) if known >> i & 1)
                if len(given) < width and self.settles(f, given):
                    self.number("fact", f, given)
        # Using a fact in a rule is another piece for each direction in which it is used.
        self.ways = {self.number("rule", n, j): {g: self.number("rule", n, j, g) for g in
                                                 {i[2] for i in list(self.ids) if i[:2] == ("fact", t.rel)}}
                     for n, r in enumerate(self.rules) for j, t in enumerate(r.body) if t.rel in self.facts}
        self.source = "\n".join(self._compile(n, k) for n, r in enumerate(self.rules)
                                for k, i in enumerate(r.head)
                                if i.rel not in ("=", "!=") or isinstance(i.args[0], Square) or self._is_square(r, i))
        env = {}
        exec(self.source, env)
        for n, r in enumerate(self.rules):
            for k, i in sorted(enumerate(r.head), key=lambda x: x[0] not in r.drop):      # what goes is tried first
                f = env.get(f"r{n}_{k}")
                if f and i.rel not in ("=", "!="):
                    self.on_mark[i.rel].append(f)
                elif f:                        # tried when a sign is written in a square, or on a line, of such a mark
                    line = isinstance(i.args[0], Square)
                    what = i.args[0].line if line else i.args[0]
                    sign = None if self.LATE or i.rel == "!=" or isinstance(i.args[1], Var) else i.args[1]
                    at = next(((h.rel, p, line) for h in r.head if h.rel not in ("=", "!=") for p, a in enumerate(h.args) if a == what), None)
                    (self.on_sign[at] if at else self.any_sign).append((len(env), f, sign))
                    env[len(env)] = f          # the order of the rules
        self.pieces = {n: p for p, n in self.ids.items()}

    def number(self, *rule):
        return self.ids.setdefault(rule, len(self.ids))

    def settles(self, f, given):
        """Do these entries of a fact always settle the others?"""
        if (f, given) not in self.fixes:
            seen = {}
            ok = True
            for row in self.facts[f]:
                ok &= seen.setdefault(tuple(row[i] for i in given), row) == row
            self.fixes[f, given] = ok
            self.lookup[f, given] = seen
        return self.fixes[f, given]

    @staticmethod
    def _is_square(rule, item):
        """`s = '<'` looks into a square; `i != 0` and `x != 3` compare what is already known."""
        v = item.args[0]
        places = {p.base for t in rule.head + rule.body for a in t.args for p in _places(a)}
        signs = {t.args[1] for t in rule.head if t.rel == "=" and isinstance(t.args[1], Var)}
        return isinstance(v, Var) and v not in places and v not in signs and not isinstance(item.args[1], Var)

    def _compile(self, n, first):
        r = self.rules[n]
        out, ind, have = [f"def r{n}_{first}(b, new, m0):"], 1, set()
        tests = [i for i in r.head if i.rel == "!=" and not isinstance(i.args[0], Square) and not self._is_square(r, i)]
        looks = [i for i in r.head if not any(i is t for t in tests)]

        def w(s):
            out.append("    " * ind + s)

        fail = "return"

        def value(t):
            if isinstance(t, Var):
                return "v_" + t.name.replace("~", "_").replace(".", "_")
            if isinstance(t, Place):
                return str(t.off) if t.base is None else f"({value(t.base)}{t.off:+d})"
            if isinstance(t, Square):
                return f"({value(t.line)}, {value(t.place)})"
            return repr(t)

        def off():
            """The way out where a test fails. A tracing board is told, once the marks are all there."""
            first_mark = joined_marks().get(id(r.head[0]))
            return f"b.off({n}, {first_mark}); {fail}" if self.LATE and first_mark and len(joined_marks()) == len(marks_in_head) else fail

        def joined_marks():
            return {id(i): "m0" if j == first else f"m{at[id(i)]}" for j, i in enumerate(r.head)
                    if i.rel not in ("=", "!=") and (j == first or id(i) in at)}

        marks_in_head = [i for i in r.head if i.rel not in ("=", "!=")]
        at = {}

        def bind(t, e):
            if all(v in have for v in names(t)):
                w(f"if {value(t)} != {e}: {off()}")
            elif isinstance(t, Var):
                w(f"{value(t)} = {e}")
                have.add(t)
            elif isinstance(t, Place):
                w(f"{value(t.base)} = {e} - ({t.off})")
                have.add(t.base)
            else:
                w(f"if type({e}) is not tuple: {fail}")
                bind(t.line, f"{e}[0]")
                bind(t.place, f"{e}[1]")

        def check():
            for t in list(tests):
                if all(v in have for v in names(t)):
                    w(f"if {value(t.args[0])} == {value(t.args[1])}: {off()}")
                    tests.remove(t)

        def sign(i, e):
            if i.rel == "!=":
                w(f"if {e} == {value(i.args[1])}: {off()}")
            else:
                bind(i.args[1], e)

        i, late = r.head[first], None
        if i.rel in ("=", "!="):
            w("c, x = new")
            if self.LATE and not isinstance(i.args[1], Var):
                late = lambda: sign(i, "x")
                bind(i.args[0], "c")
            else:
                sign(i, "x")
                bind(i.args[0], "c")
        else:
            w("a = new")
            for k, t in enumerate(i.args):
                bind(t, f"a[{k}]")
        check()
        looks = [t for t in looks if t is not i]
        while looks:
            k = len(looks)
            ready = [i for i in looks if i.rel in ("=", "!=") and all(v in have for v in names(i.args[0]))]
            if ready and not (self.LATE and any(i.rel not in ("=", "!=") for i in looks)):
                i = ready[0]
                w(f"g{k} = b.signs.get({value(i.args[0])})")
                w(f"if g{k} is None: {fail}")
                sign(i, f"g{k}")
            else:
                marks = [i for i in looks if i.rel not in ("=", "!=")]
                joined = [(i, p) for i in marks for p, t in enumerate(i.args) if names(t) and all(v in have for v in names(t))]
                if joined:
                    i, p = joined[0]
                    w(f"for a{k}, m{k} in b.index.get(({i.rel!r}, {p}, {value(i.args[p])}), ()):")
                elif marks:
                    i = marks[0]
                    w(f"for a{k}, m{k} in b.index.get({i.rel!r}, ()):")
                else:
                    i = next(i for i in looks if isinstance(i.args[0], Square) and i.args[0].line in have)
                    w(f"for x{k}, m{k} in tuple(b.lines.get({value(i.args[0].line)}, {{}}).items()):")
                ind += 1
                fail = "continue"
                if i.rel in ("=", "!="):
                    sign(i, f"m{k}")
                    bind(i.args[0].place, f"x{k}")
                else:
                    for q, t in enumerate(i.args):
                        bind(t, f"a{k}[{q}]")
                    at[id(i)] = k
                    same = [f"m{j}" for x, j in at.items() if j != k] + (["m0"] if r.head[first].rel not in ("=", "!=") else [])
                    w(f"if not b.alive[m{k}]{''.join(f' or m{k} == {x}' for x in same)}: {fail}")
            check()
            looks = [t for t in looks if t is not i]
        assert not tests, (n, tests)
        if late:
            i = r.head[first]
            late()
        order = joined_marks()
        marked = [order[id(i)] for i in r.head if id(i) in order]      # as the head is written, its first one first
        if marked:
            w(f"if not ({' and '.join(f'b.alive[{x}]' for x in marked)}): {fail}")
        for g in r.guard:
            out_ = f"b.off({n}, {marked[0]}); {fail}" if self.LATE else fail
            for side, t in enumerate(g.args):
                w(f"y{side} = b.known({value(t)})")
                w(f"if y{side} is None:")
                w(f"    b.wait[{value(t)}].append((r{n}_{first}, new, m0))")
                w(f"    {fail}")
            w(f"if not (y0 {'==' if g.rel == '=' else g.rel} y1): {out_}")
        w(f"m = ({''.join(x + ', ' for x in marked)})")
        seen = names(r.head)
        w(f"key = ({n}, m, {''.join(value(v) + ', ' for v in dict.fromkeys(seen))})")
        w(f"if key in b.fired: {fail}")
        w("b.fired.add(key)")
        for x in r.drop:
            w(f"b.drop({order[id(r.head[x])]})")
        fresh = [v for v in dict.fromkeys(names(r.body)) if v not in seen]
        if fresh:
            w("f = len(b.fired)")
        squares = _square_variables(r, fresh, self.facts)
        for k, v in enumerate(fresh):
            w(f"{value(v)} = " + (f"((f, {k}), 0)" if v in squares else f"(f, {k})"))
        for j, i in enumerate(r.body):
            piece = self.number("rule", n, j)
            if i.rel == "=":
                w(f"b.write({value(i.args[0])}, {value(i.args[1])}, m, {piece})")
            else:
                w(f"b.mark({i.rel!r}, ({''.join(value(t) + ', ' for t in i.args)}), m, {piece})")
        return "\n".join(out)

    # one piece of work -----------------------------------------------------

    def known(self, x):
        return self.signs.get(x) if type(x) is tuple else x

    def drop(self, m):
        self.alive[m] = False

    def mark(self, rel, args, parents, piece):
        """Write a mark. `parents` are the marks in the cue."""
        self.steps += 1
        m = len(self.marks)
        self.marks.append((rel, args))
        self.alive.append(True)
        self.queue.append((rel, args, m))
        self.links.append((parents, piece, m))
        self.wrote.append(None)

    def write(self, square, sign, parents, piece):
        self.steps += 1
        old = self.written.setdefault(square, sign)
        assert old == sign, f"{square} holds {old}, and now {sign}"
        self.links.append((parents, piece, None))
        self.wrote.append(square)
        if square not in self.seen:
            self.seen[square] = None
            self.queue.append((None, (square, sign), None))
            line, i = square
            if sign == "_" and i:
                step = 1 if i > 0 else -1
                for k in range(i + step, step * EDGE, step):
                    if (line, k) not in self.written:
                        self.written[line, k] = sign
                        self.seen[line, k] = None
                        self.queue.append((None, ((line, k), sign), None))

    def fill(self, rel, args, m):
        """Use a fact, if what is known settles the rest."""
        given, vals, unknown = [], [], []
        for i, a in enumerate(args):
            if type(a) is tuple:
                s = self.signs.get(a)
                if s is None:
                    unknown.append((i, a))
                    continue
                a = s
            given.append(i)
            vals.append(a)
        given = tuple(given)
        if not unknown or not given or not self.settles(rel, given):
            return
        if all(a in self.written for _, a in unknown):
            return
        row = self.lookup[rel, given].get(tuple(vals))
        assert row, (rel, args, vals)
        self.way[m] = given
        piece = self.number("fact", rel, given)
        for i, a in unknown:
            self.write(a, row[i], (m,), piece)

    def run(self, marks, signs, limit=2000000):
        """Start from what is on the board, and go on until no rule adds anything."""
        self.fired, self.alive, self.wait = set(), [], defaultdict(list)
        self.seen, self.queue = {}, deque()
        self.signs, self.lines, self.index, self.written = {}, {}, {}, {}
        self.has = {}                       # square or line -> which arguments of which marks it is
        self.watch, self.marks, self.links, self.way = defaultdict(list), [], [], {}
        self.steps, self.wrote = 0, []      # the square each link wrote, if it wrote one
        for square, sign in signs:
            self.write(square, sign, (), None)
        for rel, args in marks:
            self.mark(rel, args, (), None)
        self.links, self.wrote, self.steps = [], [], 0
        while self.queue:
            assert self.steps < limit
            rel, args, m = self.queue.popleft()
            if rel is None:
                square, sign = args
                self.signs[square] = self.lines.setdefault(square[0], {})[square[1]] = sign
                tries = list(self.any_sign)
                for what, line in ((square[0], True), (square, False)):
                    for rel, p in self.has.get(what, ()):
                        tries += self.on_sign.get((rel, p, line), ())
                for _, f, only in sorted(tries, key=lambda x: x[0]):
                    if only is None or only == sign:
                        f(self, args, m)
                for fact in self.watch.get(square, ()):
                    self.fill(*fact)
                for f, new, m0 in self.wait.pop(square, ()):
                    f(self, new, m0)
                continue
            if rel in self.facts:
                for a in args:
                    if type(a) is tuple:
                        self.watch[a].append((rel, args, m))
                self.fill(rel, args, m)
                continue
            self.index.setdefault(rel, []).append((args, m))
            for p, a in enumerate(args):
                self.index.setdefault((rel, p, a), []).append((args, m))
                self.has.setdefault(a, {})[rel, p] = None
            for f in self.on_mark.get(rel, ()):
                if not self.alive[m]:
                    break
                f(self, args, m)
        return self


def _places(t):
    return [t.place] if isinstance(t, Square) else [t] if isinstance(t, Place) else []


def _square_variables(rule, fresh, facts):
    """Free squares, as opposed to free lines."""
    lines = {i.line for t in rule.body for i in t.args if isinstance(i, Square)}
    out = {a for t in rule.body if t.rel in facts or t.rel == "=" for a in t.args if isinstance(a, Var)}
    out |= {a for t in rule.body for a in t.args if isinstance(a, Var) and a in rule_squares(rule)}
    return {v for v in fresh if v in out and v not in lines}


SQUARE_ARGS = defaultdict(set)      # relation -> positions that hold a square


def rule_squares(rule):
    return {a for t in rule.body for p, a in enumerate(t.args) if p in SQUARE_ARGS[t.rel]}


def find_square_args(prog):
    """Which arguments of a mark are squares? Those that are looked into, or used in a fact."""
    SQUARE_ARGS.clear()
    while True:
        before = sum(map(len, SQUARE_ARGS.values()))
        for r in prog.rules:
            sq = {a for t in r.head + r.body for p, a in enumerate(t.args)
                  if isinstance(a, Var) and (t.rel in prog.facts or p in SQUARE_ARGS[t.rel])}
            sq |= {t.args[0] for t in r.body if t.rel == "=" and isinstance(t.args[0], Var)}
            sq |= {t.args[0] for t in r.head if t.rel in ("=", "!=") and Board._is_square(r, t)}
            for t in r.head + r.body:
                if t.rel not in ("=", "!="):
                    SQUARE_ARGS[t.rel] |= {p for p, a in enumerate(t.args) if a in sq or isinstance(a, Square)}
        if sum(map(len, SQUARE_ARGS.values())) == before:
            return
