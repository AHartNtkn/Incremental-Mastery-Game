"""The inputs that cover a CHR program, calculated from the program.

A start gives some squares only a list of signs that may stand there (Free). An input is run, and every test that the rules
make on a sign splits the inputs that came this far into those that go on the same way and those that go another way. If
there are any of the second kind, one of them is run too. When nothing is left to split, every way through the program has
been taken, by exactly one input each, and what never happened on them can't happen.

A loop has far too many ways for that. So the search is after one thing only: which pieces of the program can use which
(Uses). The rules give every use there could be. Inputs that split off are only followed while the work that is still to be
done for them could show a use that no input has shown yet. When none is left to follow, every use has been shown or can't
happen. One thing isn't covered: a fact used in a direction it was never seen used in.

A sign that depends on the input is a decision diagram: a tree over the free squares that ends in signs, in which equal
parts are stored once. So a set of billions of inputs takes little room when it is described digit by digit.
"""
from dataclasses import dataclass

from .language import Var, names, put
from .run import EDGE, Board
from .values import Values


@dataclass(frozen=True)
class Free:
    signs: tuple


class Diagrams:
    """A node is ("node", number); anything else is an end. Squares are asked in one fixed order."""
    def __init__(self, squares):
        # Squares in the same place of different lines are asked together, which keeps sums small.
        self.order = sorted(squares, key=lambda s: (s[1], str(s[0])))
        self.signs = [squares[s].signs for s in self.order]
        self.nodes, self.known, self.memo, self.ends_of = [], {}, {}, {}

    def node(self, level, below):
        if all(type(x) is type(below[0]) and x == below[0] for x in below):
            return below[0]
        key = level, tuple((type(x), x) for x in below)
        if key not in self.known:
            self.known[key] = ("node", len(self.nodes))
            self.nodes.append((level, below))
        return self.known[key]

    @staticmethod
    def inner(x):
        return type(x) is tuple and len(x) == 2 and x[0] == "node"

    def square(self, s):
        k = self.order.index(s)
        return self.node(k, self.signs[k])

    def apply(self, name, f, args):
        """f of the ends, wherever they stand. `name` says which f it is, so that nothing is worked out twice."""
        memo, nodes, inner = self.memo.setdefault(name, {}), self.nodes, self.inner

        def go(args):
            if args in memo:
                return memo[args]
            levels = [nodes[x[1]][0] for x in args if inner(x)]
            if not levels:
                out = f(*args)
            else:
                top = min(levels)
                out = self.node(top, tuple(
                    go(tuple(nodes[x[1]][1][k] if inner(x) and nodes[x[1]][0] == top else x for x in args))
                    for k in range(len(self.signs[top]))))
            memo[args] = out
            return out
        return go(tuple(args))

    def both(self, a, b):
        if a is False or b is False:
            return False
        if a is True or b is True:
            return b if a is True else a
        return self.apply("and", lambda x, y: x and y, (a, b))

    def without(self, a, b):
        return self.apply("without", lambda x, y: x and not y, (a, b))

    def pick(self, a):
        """One input of a set."""
        out = {s: signs[0] for s, signs in zip(self.order, self.signs)}
        while self.inner(a):
            level, below = self.nodes[a[1]]
            k = next(k for k, x in enumerate(below) if x is not False)
            out[self.order[level]], a = self.signs[level][k], below[k]
        return out

    def value(self, weights, base=0):
        """The number that some squares show, as a diagram. Only for small numbers: it ends in every value there is."""
        out = base
        for s, w in weights.items():
            out = self.apply(("+", w), lambda total, x, w=w: total + w * x, (out, self.square(s)))
        return out

    def count(self, a):
        """How many inputs a set has, counted from each node down."""
        memo = {}

        def go(a, level):
            if a is False:
                return 0
            at = self.nodes[a[1]][0] if self.inner(a) else len(self.signs)
            skipped = 1
            for signs in self.signs[level:at]:
                skipped *= len(signs)
            if at == len(self.signs):
                return skipped
            if a not in memo:
                memo[a] = [go(x, at + 1) for x in self.nodes[a[1]][1]]
            return skipped * sum(memo[a])
        return go(a, 0), memo

    def sample(self, a, r, many):
        """Up to `many` different inputs of a set, each as likely as any other."""
        total, below = self.count(a)
        out = {}
        for _ in range(3 * many if total > many else 50 * total):
            if len(out) >= min(many, total):
                break
            got, at = {s: r.choice(signs) for s, signs in zip(self.order, self.signs)}, a
            while self.inner(at):
                level, under = self.nodes[at[1]]
                k = r.choices(range(len(under)), below[at])[0]
                got[self.order[level]], at = self.signs[level][k], under[k]
            out.setdefault(tuple(got.items()), got)
        return list(out.values())

    def each(self, a):
        """Every input of a set."""
        todo = [(a, 0, {})]
        while todo:
            a, level, got = todo.pop()
            if a is False:
                continue
            if level == len(self.signs):
                yield got
                continue
            mine = self.inner(a) and self.nodes[a[1]][0] == level
            todo += [(self.nodes[a[1]][1][k] if mine else a, level + 1, {**got, self.order[level]: sign})
                     for k, sign in enumerate(self.signs[level])]

    def linear(self, weights, base, how):
        """The inputs on which base + the weighted digits compares with 0. `weights`: {square: weight}."""
        spans = [[weights.get(s, 0) * x for x in signs] if s in weights else [0] for s, signs in zip(self.order, self.signs)]
        low, high = [0], [0]
        for span in reversed(spans):
            low.append(low[-1] + min(span))
            high.append(high[-1] + max(span))
        low.reverse()
        high.reverse()
        test = {"<": lambda a, b: b < 0, "<=": lambda a, b: b <= 0, ">": lambda a, b: a > 0, ">=": lambda a, b: a >= 0,
                "==": lambda a, b: a == b == 0, "!=": lambda a, b: a > 0 or b < 0}
        back = {"<": ">=", "<=": ">", ">": "<=", ">=": "<", "==": "!=", "!=": "=="}
        memo = {}

        def go(level, total):
            a, b = total + low[level], total + high[level]
            if test[how](a, b):
                return True
            if test[back[how]](a, b):
                return False
            if (level, total) not in memo:
                below = tuple(go(level + 1, total + x) for x in spans[level])
                memo[level, total] = below[0] if len(below) == 1 else self.node(level, below)
            return memo[level, total]
        return go(0, base)


class Later:
    """A diagram that is worked out when it is first asked for: `f` of the diagrams or signs in `args`."""
    __slots__ = "d", "name", "f", "args", "done"

    def __init__(self, d, name, f, args):
        self.d, self.name, self.f, self.args, self.done = d, name, f, args, None

    def get(self):
        todo = [self]
        while todo:
            x = todo[-1]
            wait = [a for a in x.args if isinstance(a, Later) and a.done is None]
            if x.done is None and not wait:
                x.done = [x.d.apply(x.name, x.f, [a.done[0] if isinstance(a, Later) else a for a in x.args])]
            if x.done is None:
                todo += wait
            else:
                todo.pop()
        return self.done[0]


class Sign:
    """A sign that depends on the input: what it is this time, and its diagram, or the Later that gives it."""
    __slots__ = "now", "at", "board"

    def __init__(self, now, at, board):
        self.now, self.at, self.board = now, at, board

    def _test(self, name, how, other):
        now = how(self.now, plain(other))
        self.board.tests.append((Later(self.board.d, name, how, (self.at, at(other))), now))
        return now

    def __eq__(self, other): return self._test("==", lambda a, b: a == b, other)
    def __ne__(self, other): return not self == other
    def __lt__(self, other): return self._test("<", lambda a, b: a < b, other)
    def __le__(self, other): return self._test("<=", lambda a, b: a <= b, other)
    def __gt__(self, other): return self._test(">", lambda a, b: a > b, other)
    def __ge__(self, other): return self._test(">=", lambda a, b: a >= b, other)
    def __hash__(self): return hash(self.now)
    def __repr__(self): return repr(self.now)


def at(x):
    return x.at if isinstance(x, Sign) else x


def plain(x):
    return x.now if isinstance(x, Sign) else x


class Tracing(Board):
    """A board that keeps the tests made on signs that depend on the input."""
    LATE = True               # a sign is looked at only for a rule whose marks are all there
    d, tests = None, ()

    def run(self, marks, signs, limit=2000000):
        # How many tests came before each mark, before each firing, and before each time a rule was ruled out for a mark.
        self.born, self.when, self.out = [], [], {}
        super().run(marks, signs, limit)
        del self.when[:len(self.when) - len(self.links)]         # those of the start
        return self

    def off(self, n, m):
        self.out.setdefault((n, m), len(self.tests))

    def mark(self, rel, args, parents, piece):
        self.born.append(len(self.tests))
        self.when.append(len(self.tests))
        super().mark(rel, args, parents, piece)

    def write(self, square, sign, parents, piece):
        self.steps += 1
        old = self.written.setdefault(square, sign)
        assert plain(old) == plain(sign), f"{square} holds {old}, and now {sign}"
        if isinstance(old, Sign) or isinstance(sign, Sign):
            # Do all inputs that come this way agree?
            self.tests.append((Later(self.d, "==", lambda a, b: a == b, (at(old), at(sign))), True))
        self.when.append(len(self.tests))
        self.links.append((parents, piece, None))
        self.wrote.append(square)
        if square in self.seen:
            return
        self.seen[square] = None
        self.queue.append((None, (square, sign), None))
        line, i = square
        if i and sign == "_":
            step = 1 if i > 0 else -1
            for k in range(i + step, step * EDGE, step):
                if (line, k) not in self.written:
                    self.written[line, k] = "_"
                    self.seen[line, k] = None
                    self.queue.append((None, ((line, k), "_"), None))

    def fill(self, rel, args, m):
        given, vals, unknown = [], [], []
        for i, a in enumerate(args):
            if type(a) is tuple:
                if a not in self.signs:
                    unknown.append((i, a))
                    continue
                a = self.signs[a]
            given.append(i)
            vals.append(a)
        given = tuple(given)
        if not unknown or not given or not self.settles(rel, given) or all(a in self.written for _, a in unknown):
            return
        rows, now = self.lookup[rel, given], tuple(map(plain, vals))
        if any(isinstance(v, Sign) for v in vals):
            # Is there a fact for every input that comes this way?
            self.tests.append((Later(self.d, ("has", rel, given), lambda *k: k in rows, tuple(map(at, vals))), now in rows))
        assert now in rows, (rel, args, vals)
        self.way[m] = given
        piece = self.number("fact", rel, given)
        for i, a in unknown:
            sign = rows[now][i]
            if any(isinstance(v, Sign) for v in vals):
                sign = Sign(sign, Later(self.d, (rel, given, i), lambda *k, i=i: rows[k][i] if k in rows else None,
                                        tuple(map(at, vals))), self)
            self.write(a, sign, (m,), piece)


def inputs(squares, takes=()):
    """The Diagrams of a start, and the set of its inputs on which all of `takes` hold. Each is a function from the Diagrams
    to a diagram, or (weights, base, how): base + the weighted digits compares so with 0."""
    d = Diagrams({s: x for s, x in squares if isinstance(x, Free)})
    out = True
    for t in takes:
        out = d.both(out, t(d) if callable(t) else d.linear(*t))
    return d, out


def filled(squares, chosen):
    return [(s, chosen[s] if isinstance(x, Free) else x) for s, x in squares]


class Uses:
    """The uses of one piece by another that the rules allow, and which of them no input has shown yet.

    A piece is the id of a rule, or "F:" and the name of a fact table. `open` holds (b, a): b may use a, which no input has
    shown. `free` holds (b, a): every use of b so far used a, and it matters whether one can do without."""
    def __init__(self, prog, ids, starts=None):
        """`starts`: the marks and squares that the inputs start with, if they are known."""
        self.prog, self.ids = prog, ids
        values = Values(prog, starts)
        self.fit = {n: fit for n in range(len(prog.rules)) if (fit := values.next(n)) is not None}
        self.by, self.next = {}, {}
        for n, r in enumerate(prog.rules):
            self.by.setdefault(r.head[0].rel, []).append(n)
        for n, marks in self.fit.items():
            self.next.setdefault(ids[n], set()).update(*(["F:" + rel] if rel in prog.facts else [ids[q] for q in fit] for rel, fit in marks))
        self.reach = {}
        for b in self.next:
            seen, todo = {b}, [b]
            while todo:
                for x in self.next.get(todo.pop(), ()):
                    if x not in seen:
                        seen.add(x)
                        todo.append(x)
            self.reach[b] = frozenset(seen)
        self.open = {(b, a) for b, r in self.reach.items() for a in r}
        # Whether b always uses a only counts for the order if a can use b as well.
        always = self._always()
        self.free = {(b, a) for b, r in self.reach.items() for a in r if a != b and b in self.reach.get(a, ()) and a not in always[b]}
        self.memo, self.undecided, self.rest = {}, set(), []
        written = {i.rel for r in prog.rules for i in r.body}
        self.one = []                          # is all of a rule's cue settled by its first mark?
        for r in prog.rules:
            marks = [i for i in r.head if i.rel not in ("=", "!=")]
            have = set(names(marks))
            signs = {v for i in r.head if i.rel == "=" for v in names(i.args[1])}
            self.one.append(all(i.rel not in written for i in marks[1:])
                            and all(set(names(i.args[0])) <= have | signs for i in r.head if i.rel in ("=", "!=")))

    def _always(self):
        """b -> pieces that every use of b takes: at least one of the rules for a mark does its work, if their cues leave no
        case out and the squares they ask about get written. If one never is, the answer is missing, which is an error."""
        def complete(cases):
            """Does one of these lists of (what, "=" or "!=", sign) always hold?"""
            if any(not c for c in cases):
                return True
            if not cases:
                return False
            what = cases[0][0][0]
            for sign in {s for c in cases for w, _, s in c if w == what} | {None}:
                if not complete([[t for t in c if t[0] != what] for c in cases
                                 if all((s == sign) == (how == "=") for w, how, s in c if w == what)]):
                    return False
            return True

        def cases(ns):
            out = []
            for n in ns:
                r = self.prog.rules[n]
                args = r.head[0].args
                if len(set(args)) < len(args) or not all(isinstance(a, Var) for a in args):
                    continue
                tests, slot = [], {a: k for k, a in enumerate(args)}
                for h in r.head[1:] + r.guard:
                    if h.rel not in ("=", "!=") or isinstance(h.args[1], Var) and h.rel == "!=":
                        break
                    if not isinstance(h.args[1], Var):
                        tests.append((repr(put(h.args[0], slot)), h.rel, h.args[1]))
                else:
                    out.append(tests)
            return out

        every = frozenset(self.fit)
        always = dict.fromkeys(every, every)
        marks = {n: [fit for _, fit in self.fit[n] if fit and complete(cases(fit))] for n in every}
        while True:
            new = {n: frozenset([n]).union(*(frozenset.intersection(*(always[q] for q in fit)) for fit in marks[n])) for n in every}
            if new == always:
                break
            always = new
        out = {}
        for n in every:                        # several rules can be one piece
            t = {self.ids[q] for q in always[n]}
            out[self.ids[n]] = out.get(self.ids[n], t) & t
        return out

    def saw(self, uses):
        """`uses`: (b, what one use of b took), with b itself."""
        before = len(self.open) + len(self.free)
        for b, t in uses:
            t = {"F:" + a.split(":")[0] if ":" in a else a for a in t}
            assert t <= self.reach.get(b, frozenset(["F:" + b.split(":")[0]])), f"{b} used {t}, which its rules don't allow"
            self.open -= {(b, a) for a in t}
            self.free -= {x for x in self.free if x[0] == b and x[1] not in t}
        if len(self.open) + len(self.free) < before:
            self.memo = {}

    def new(self, above, piece):
        """What work that starts with this piece, under the pieces `above`, could show for the first time."""
        below = self.reach.get(piece, (piece,))
        yield from ((b, a) for b, a in self.open if a in below and (b in above or b in below and a in self.reach[b]))
        yield from ((b, a) for b, a in self.free if b in above or b in below)

    def wanted(self, above, piece):
        if (above, piece) not in self.memo:
            self.memo[above, piece] = any(True for _ in self.new(above, piece))
        return self.memo[above, piece]

    def last(self, board):
        """For each test of a run, the work that was still to be done when it was made and could show something new."""
        tests, marks = len(board.tests), board.marks
        above, done = [frozenset()] * len(marks), {}
        for (parents, piece, child), when in zip(board.links, board.when):
            kind = board.pieces[piece]
            if kind[0] == "fact":
                done["F", parents[0]] = when
                continue
            done.setdefault((kind[1], parents[0]) if parents else None, when)
            if child is not None and parents:
                above[child] = above[parents[0]] | {self.ids[kind[1]]}
        spans = {}                             # (above, piece) -> while which tests such work was still to be done
        for m, (rel, _) in enumerate(marks):
            for n in ("F",) if rel in self.prog.facts else self.by.get(rel, ()):
                start, end = board.born[m], tests
                if n == "F":
                    end = done.get(("F", m), tests)
                elif self.one[n]:
                    end = min(done.get((n, m), tests), board.out.get((n, m), tests))
                if start < end:
                    spans.setdefault((above[m], "F:" + rel if n == "F" else self.ids[n]), []).append((start, end))
        out = [[] for _ in range(tests)]
        for key, ranges in spans.items():
            if self.wanted(*key):
                for k in {k for a, b in ranges for k in range(a, b)}:
                    out[k].append(key)
        return out


def ways(board, marks, squares, d, left, uses=None, limit=100000, small=0):
    """One input for each way through the program from this start: {square: sign} for its free squares. With `uses`, ways
    that can't show anything new are left out; the caller tells `uses` what each input showed before asking for the next.

    After `limit` ways, sets of inputs that are left go to uses.rest, as (what they could show, the inputs), to be tried one
    by one: the smallest ones, up to `small` inputs in all. With the others the search goes on to ten times as many ways, and
    then what could still be shown stays undecided."""
    board.d = d
    todo, count = [(left, 0, None)] if left is not False else [], 0
    while todo:
        come, start, work = todo.pop()         # the inputs that go this way, and how many tests brought them here
        if work and not any(uses.wanted(*w) for w in work):
            continue                           # shown by another way in the meantime
        chosen = d.pick(come)
        count += 1
        if count > limit and (count - limit) % 20 == 1:
            could = lambda work: uses.open | uses.free if work is None else {pair for w in work for pair in uses.new(*w)}
            assert uses, f"more than {limit} ways"
            left = []                          # the smallest sets are listed, as far as `small` goes
            for c, at, w in sorted([(come, start, work), *todo], key=lambda x: d.count(x[0])[0]):
                size = d.count(c)[0]
                if size <= small:
                    small -= size
                    uses.rest.append((could(w), list(d.each(c))))
                else:
                    left.append((c, at, w))
            todo = left[::-1]
            if not todo:
                return
            if count > 10 * limit:
                uses.undecided = uses.undecided.union(*(could(work) for _, _, work in left))
                return
            come, start, work = todo.pop()
            chosen = d.pick(come)
        board.tests = []
        board.run(marks, [(s, Sign(chosen[s], d.square(s), board) if isinstance(x, Free) else x) for s, x in squares])
        yield chosen
        works = uses.last(board) if uses else [None] * len(board.tests)
        end = max((k + 1 for k in range(len(works)) if works[k] != []), default=0)
        for k in range(start, end):
            at, now = board.tests[k][0].get(), board.tests[k][1]
            same = d.both(come, at) if now else d.without(come, at)
            if same != come:
                if works[k] != []:
                    todo.append((d.without(come, at) if now else d.both(come, at), k + 1, works[k]))
                come = same
