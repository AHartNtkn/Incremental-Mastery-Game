"""Sets of inputs, given as squares of which some can hold any of several signs (Free), and conditions on them.

A set is a decision diagram: a tree over the free squares that ends in True or False, in which equal parts are stored once. So
a set of billions of inputs takes little room when it is described digit by digit, and inputs can be drawn from it evenly.
"""
from dataclasses import dataclass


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
