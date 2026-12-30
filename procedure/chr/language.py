"""CHR, as every subject is written in it (grown from the project lead's Mastery-DAG-Theory, side/decompose).

    push(X, Y), heap(X, a), heap(Y, b) <=> pour(a, b, c), heap(X, 0), heap(Y, c).      simplification: the head goes
    on(P, C), on(P, D) ==> C != D | meet(P, C, D).                                       propagation: the head stays
    equal(A, B) \\ equal(A, B) <=> true.                                                 simpagation: what is before \\ stays

A head is one or more constraints, a guard stands before |, and a body is constraints. The store is a multiset. Rules are
tried in the order they are written, and a propagation rule fires once on the same constraints. The work of a rule belongs
to the first constraint of its head: the rule says what to do about that one, and the others are what it is done with.

Built in:
    X[i], i+1                squares and places, for a program whose store is laid out in lines
    X[i+1] != 0, s = '<'     in a head: what a square holds. In a body, = fills it. A square is filled once
    x < y, <=, >, >=, =, !=  in a guard, on what is known; a rule waits for what isn't
    facts sum(w, x, u) for w in 0..10, x in 0..9 where u = w + x
        a table known by heart: in a body, it fills whichever squares follow from the others
    ask add(X, Y -> Z)       a query: X and Y are given, Z is wanted. ask p(X) wants nothing filled in

A name that occurs only in the body is new each time the rule fires.
"""
import itertools
import re
from dataclasses import dataclass, field


@dataclass(frozen=True)
class Var:
    name: str


@dataclass(frozen=True)
class Place:              # base + off; base is None for a fixed place
    base: object
    off: int


@dataclass(frozen=True)
class Square:
    line: object
    place: object         # Place


@dataclass(frozen=True)
class Item:
    """rel(args), or for rel "=" / "!=": a square or variable and what it holds."""
    rel: str
    args: tuple


@dataclass
class Rule:
    head: list
    body: list
    drop: tuple = ()      # the constraints of the head that go when the rule fires
    guard: list = field(default_factory=list)


@dataclass
class Program:
    facts: dict = field(default_factory=dict)     # name -> rows
    rules: list = field(default_factory=list)
    asks: dict = field(default_factory=dict)      # name -> number of given arguments


COMPARE = {"=", "!=", "<", "<=", ">", ">="}
TOKEN = re.compile(r"\s*(==>|<=>|!=|->|<=|>=|[<>|\\]|'[^']*'|[A-Za-z_]\w*|-?\d+|[()\[\],.=+-])")


def tokens(text):
    out, i = [], 0
    text = text.rstrip()
    while i < len(text):
        m = TOKEN.match(text, i)
        assert m, text[i:i + 40]
        t = m[1]
        # In i-1 the sign is an operator
        if re.fullmatch(r"-\d+", t) and out and re.fullmatch(r"[A-Za-z_]\w*", out[-1]):
            out += ["-", t[1:]]
        else:
            out.append(t)
        i = m.end()
    return out


class Reader:
    def __init__(self, text):
        self.t, self.i = tokens(text), 0

    def peek(self):
        return self.t[self.i] if self.i < len(self.t) else None

    def take(self, want=None):
        t = self.peek()
        assert want is None or t == want, (want, self.t[max(0, self.i - 10):self.i + 5])
        self.i += 1
        return t

    def term(self):
        t = self.take()
        if t[0] == "'":
            return t[1:-1]
        if re.fullmatch(r"-?\d+", t):
            return int(t)
        v = Var(t)
        if self.peek() == "[":
            self.take()
            p = self.term()
            self.take("]")
            return Square(v, p if isinstance(p, Place) else Place(None, p) if isinstance(p, int) else Place(p, 0))
        if self.peek() in ("+", "-"):
            sign = 1 if self.take() == "+" else -1
            return Place(v, sign * int(self.take()))
        return v

    def item(self):
        if self.t[self.i + 1] == "(":
            name, args = self.take(), []
            self.take("(")
            while self.peek() != ")":
                args.append(self.term())
                if self.peek() == ",":
                    self.take()
            self.take(")")
            return Item(name, tuple(args))
        left, op = self.term(), self.take()
        assert op in COMPARE, op
        return Item(op, (left, self.term()))

    def items(self):
        if self.peek() == "true":
            self.take()
            return []
        out = [self.item()]
        while self.peek() == ",":
            self.take()
            out.append(self.item())
        return out

    def rule(self):
        head, drop = self.items(), None
        if self.peek() == "\\":
            self.take()
            drop = self.items()
        arrow = self.take()
        assert arrow in ("==>", "<=>") and (drop is None or arrow == "<=>"), self.t[max(0, self.i - 10):self.i]
        body, guard = self.items(), []
        if self.peek() == "|":
            self.take()
            body, guard = self.items(), body
        self.take(".")
        keep = head if arrow == "==>" or drop is not None else []
        head = head + (drop or [])
        assert all(g.rel in COMPARE for g in guard), "a guard only compares"
        assert all(i.rel in ("=", "!=") or i.rel not in COMPARE for i in head), "compare in the guard"
        return Rule(head, body, tuple(n for n, i in enumerate(head) if n >= len(keep) and i.rel not in ("=", "!=")), guard)


def parse(text):
    prog, rest = Program(), []
    for line in re.sub(r"(?m)^#.*$|\s#.*$", "", text).splitlines():
        if line.startswith("facts "):
            m = re.fullmatch(r"facts (\w+)\(([^)]*)\) for (.*?)(?: where (.*))?", line.strip())
            loops = re.sub(r"(\d+)\.\.(\d+)", lambda r: f"range({r[1]}, {int(r[2]) + 1})", m[3])
            gens = " ".join(f"for {g}" for g in re.split(r",\s*(?=\w+ in )", loops))
            for w in (m[4] or "").split("; "):
                if w:
                    bound, value = w.split(" = ", 1)
                    gens += f" for {bound} in [{value}]"
            rows = eval(f"[({m[2]},) {gens}]")
            prog.facts[m[1]] = sorted(set(rows), key=repr)
        elif line.startswith("ask "):
            m = re.fullmatch(r"ask (\w+)\((.*?)(?: -> .*)?\)", line.strip())
            prog.asks[m[1]] = m[2].count(",") + 1
        else:
            rest.append(line)
    r = Reader("\n".join(rest))
    while r.peek():
        prog.rules.append(r.rule())
    size = {}
    for x in prog.rules:
        for i in x.head + x.body:
            if i.rel not in COMPARE:
                assert size.setdefault(i.rel, len(i.args)) == len(i.args), i
        assert set(names(x.guard)) <= set(names(x.head)), f"the guard needs what the head doesn't give: {show(x)}"
        assert x.head[0].rel not in COMPARE, f"a head starts with a constraint: {show(x)}"
    return prog


# Terms ----------------------------------------------------------------------

def names(t):
    """The variables in a term, an item or a list of them, in order."""
    if isinstance(t, Var):
        return [t]
    if isinstance(t, Place):
        return names(t.base) if t.base is not None else []
    if isinstance(t, Square):
        return names(t.line) + names(t.place)
    if isinstance(t, Item):
        return names(t.args)
    if isinstance(t, (list, tuple)):
        return list(itertools.chain.from_iterable(map(names, t)))
    return []


def put(t, s):
    """Replace variables in a term or an item."""
    if isinstance(t, Var):
        return s.get(t, t)
    if isinstance(t, Place):
        if t.base is None:
            return t
        b = s.get(t.base, t.base)
        if isinstance(b, Place):
            return Place(b.base, b.off + t.off) if b.base is not None else b.off + t.off
        return b + t.off if isinstance(b, int) else Place(b, t.off)
    if isinstance(t, Square):
        p = put(t.place, s)
        return Square(put(t.line, s), Place(None, p) if isinstance(p, int) else p)
    if isinstance(t, Item):
        return Item(t.rel, tuple(put(a, s) for a in t.args))
    return t


def show_head(r):
    """A rule up to its body."""
    kept = [show(i) for n, i in enumerate(r.head) if n not in r.drop]
    gone = [show(i) for n, i in enumerate(r.head) if n in r.drop]
    marks = any(i.rel not in COMPARE for n, i in enumerate(r.head) if n not in r.drop)
    head = ", ".join(kept) + " \\ " + ", ".join(gone) if gone and marks else ", ".join(gone + kept)
    return head + (" <=> " if gone else " ==> ") + (", ".join(map(show, r.guard)) + " | " if r.guard else "")


def show(t):
    if isinstance(t, Var):
        return t.name
    if isinstance(t, Place):
        return str(t.off) if t.base is None else t.base.name + (f"{t.off:+d}" if t.off else "")
    if isinstance(t, Square):
        return f"{show(t.line)}[{show(t.place)}]"
    if isinstance(t, Item):
        if t.rel in COMPARE:
            return f"{show(t.args[0])} {t.rel} {show(t.args[1])}"
        return f"{t.rel}({', '.join(map(show, t.args))})"
    if isinstance(t, Rule):
        return show_head(t) + ", ".join(map(show, t.body)) if t.body else show_head(t) + "true"
    return repr(t)
