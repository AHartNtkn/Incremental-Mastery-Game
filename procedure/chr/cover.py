"""The inputs that cover a CHR program, calculated from the program.

A start gives some squares only a list of signs that may stand there (Free). An input is run, and every test that the rules
make on a sign splits the inputs that came this far into those that go on the same way and those that go another way. If
there are any of the second kind, one of them is run too. When nothing is left to split, every way through the program has
been taken, by exactly one input each, and what never happened on them can't happen.

A sign that depends on the input is a decision diagram: a tree over the free squares that ends in signs, in which equal
parts are stored once. So a set of billions of inputs takes little room when it is described digit by digit.
"""
import ast
from dataclasses import dataclass

from .run import EDGE, Board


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


class Sign:
    """A sign that depends on the input: what it is this time, and its diagram."""
    __slots__ = "now", "at", "board"

    def __init__(self, now, at, board):
        self.now, self.at, self.board = now, at, board

    def _test(self, name, how, other):
        now = how(self.now, plain(other))
        at = self.board.d.apply(name, how, (self.at, other.at if isinstance(other, Sign) else other))
        if Diagrams.inner(at):
            self.board.tests.append((at, now))
        return now

    def __eq__(self, other): return self._test("==", lambda a, b: a == b, other)
    def __ne__(self, other): return not self == other
    def __lt__(self, other): return self._test("<", lambda a, b: a < b, other)
    def __le__(self, other): return self._test("<=", lambda a, b: a <= b, other)
    def __gt__(self, other): return self._test(">", lambda a, b: a > b, other)
    def __ge__(self, other): return self._test(">=", lambda a, b: a >= b, other)
    def __hash__(self): return hash(self.now)
    def __repr__(self): return repr(self.now)


def plain(x):
    return x.now if isinstance(x, Sign) else x


class Tracing(Board):
    """A board that keeps the tests made on signs that depend on the input."""
    LATE = True               # a sign is looked at only for a rule whose marks are all there
    d, tests = None, ()

    def write(self, square, sign, parents, piece):
        self.steps += 1
        old = self.written.setdefault(square, sign)
        assert plain(old) == plain(sign), f"{square} holds {old}, and now {sign}"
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
            at = [v.at if isinstance(v, Sign) else v for v in vals]
            there = self.d.apply(("has", rel, given), lambda *k: k in rows, at)
            if there is not True:            # is there a fact for every input that comes this way?
                self.tests.append((there, now in rows))
        assert now in rows, (rel, args, vals)
        self.way[m] = given
        piece = self.number("fact", rel, given)
        for i, a in unknown:
            sign = rows[now][i]
            if any(isinstance(v, Sign) for v in vals):
                out = self.d.apply((rel, given, i), lambda *k: rows[k][i] if k in rows else None, at)
                sign = Sign(sign, out, self) if Diagrams.inner(out) else out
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


def ways(board, marks, squares, d, left, limit=100000):
    """One input for each way through the program from this start: {square: sign} for its free squares."""
    board.d = d
    todo, count = [(left, 0)] if left is not False else [], 0
    while todo:
        come, start = todo.pop()               # the inputs that go this way, and how many tests brought them here
        chosen = d.pick(come)
        count += 1
        assert count <= limit, f"more than {limit} ways"
        board.tests = []
        board.run(marks, [(s, Sign(chosen[s], d.square(s), board) if isinstance(x, Free) else x) for s, x in squares])
        for k in range(start, len(board.tests)):
            at, now = board.tests[k]
            same = d.both(come, at) if now else d.without(come, at)
            if same != come:
                todo.append((d.without(come, at) if now else d.both(come, at), k + 1))
                come = same
        yield chosen
