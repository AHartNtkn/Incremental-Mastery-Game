"""Which signs can stand in which squares, and so which rules can work on the marks that a rule writes.

Worked out from the rules and the starts alone, without running anything. Every argument of a mark gets what is known of it
at all the places the mark is written from: the signs a square can hold or the numbers a place can be (`signs`), and for a
line the signs at its first places (`at`). What is missing isn't known, and can be anything. A square is written only once,
so what a rule writes there also holds for the rule that made the mark it worked on (`out`).
"""
from dataclasses import dataclass, field

from .language import Place, Square, Var, names

NEAR = range(-3, 6)       # the places of a line that are followed
MANY = 14                 # a set with more numbers than this is given up, or counting up a line would go on for ever


@dataclass(frozen=True)
class Known:
    signs: object = None                             # frozenset, or None if it can be anything
    at: tuple = ()                                   # ((place, frozenset), ...)

    def either(self, other):
        signs = None if self.signs is None or other.signs is None else self.signs | other.signs
        if signs and len(signs) > MANY and any(type(s) is int and not 0 <= s <= 9 for s in signs):
            signs = None
        mine, theirs = _spread(dict(self.at)), _spread(dict(other.at))
        return Known(signs, tuple((k, mine[k] | theirs[k]) for k in NEAR if k in mine and k in theirs))


ANY = Known()
BLANK = frozenset("_")


def _spread(at):
    """A blank after the first square is followed by blanks only."""
    for k in range(2, NEAR.stop):
        if at.get(k - 1) == BLANK:
            at[k] = BLANK
    return at


@dataclass
class Env:
    """What is known inside one rule: of its variables, and of the squares of its lines."""
    signs: dict = field(default_factory=dict)        # variable -> frozenset
    at: dict = field(default_factory=dict)           # variable -> {place: frozenset}

    def places(self, t):
        if t.base is None:
            return frozenset([t.off])
        s = self.signs.get(t.base)
        return None if s is None or not all(type(x) is int for x in s) else frozenset(x + t.off for x in s)

    def get(self, t):
        """The signs a term can stand for, or None."""
        if isinstance(t, Var):
            return self.signs.get(t)
        if isinstance(t, Place):
            return self.places(t)
        if isinstance(t, Square):
            ks, at = self.places(t.place) if isinstance(t.place, Place) else None, _spread(self.at.get(t.line, {}))
            return frozenset().union(*(at[k] for k in ks)) if ks and all(k in at for k in ks) else None
        return frozenset([t])

    def meet(self, t, signs):
        """Now it is also known that t is one of these. False if it can't be."""
        old = self.get(t)
        new = frozenset(signs) if old is None else old & signs
        if isinstance(t, Var):
            self.signs[t] = new
        elif isinstance(t, Square) and isinstance(t.place, Place):
            ks = self.places(t.place)
            if ks and len(ks) == 1 and min(ks) in NEAR:
                self.at.setdefault(t.line, {})[min(ks)] = new
        return bool(new)

    def less(self, t, sign):
        old = self.get(t)
        return old is None or self.meet(t, old - {sign})

    def known(self, t):
        return Known(self.get(t), tuple(sorted(self.at[t].items())) if isinstance(t, Var) and t in self.at else ())


class Values:
    """`starts`: the marks and squares of each start, or None if they aren't known."""
    def __init__(self, prog, starts=None):
        self.prog, self.columns, self.out = prog, {}, {}
        self.by = {}
        for n, r in enumerate(prog.rules):
            self.by.setdefault(r.head[0].rel, []).append(n)
        for _ in range(4):                           # each round knows what the rules write, as far as the last one found out
            self.args = {}
            self.begin(starts)
            self.spread()
            self.out = {n: tuple(map(env.known, prog.rules[n].head[0].args)) for n in range(len(prog.rules)) if (env := self.end(n))}

    def begin(self, starts):
        prog = self.prog
        written = {i.rel for r in prog.rules for i in r.body}
        if starts is None:
            for r in prog.rules:
                for i in r.head:
                    if i.rel not in ("=", "!=") and (i.rel not in written or i.rel in prog.asks):
                        self.add(i.rel, [ANY] * len(i.args))
        for marks, squares in starts or ():
            at = {}
            for (line, k), sign in squares:
                at.setdefault(line, {})[k] = frozenset(getattr(sign, "signs", (sign,)))
            for rel, args in marks:
                self.add(rel, [Known(frozenset([a])) if type(a) is int else ANY if type(a) is tuple else
                               Known(None, tuple((k, s) for k, s in sorted(_spread(at.get(a, {})).items()) if k in NEAR)) for a in args])

    def spread(self):
        """From every mark to the marks that the rules for it write, until nothing new is learnt."""
        uses = {}                                    # a mark's name -> the rules that look for it
        for n, r in enumerate(self.prog.rules):
            for i in r.head:
                if i.rel not in ("=", "!="):
                    uses.setdefault(i.rel, []).append(n)
        todo = dict.fromkeys(n for rel in self.args for n in uses.get(rel, ()))
        while todo:
            n = next(iter(todo))
            del todo[n]
            r = self.prog.rules[n]
            env = self.enter(r, self.args[r.head[0].rel]) if r.head[0].rel in self.args else None
            for i, args in self.leave(r, env) if env else ():
                if self.add(i.rel, args):
                    todo.update(dict.fromkeys(uses.get(i.rel, ())))

    def end(self, n):
        """What is known once rule n has done its work, or None if it never fits."""
        r = self.prog.rules[n]
        env = self.enter(r, self.args[r.head[0].rel]) if r.head[0].rel in self.args else None
        if env:
            list(self.leave(r, env))
        return env

    def add(self, rel, args):
        old = self.args.get(rel)
        new = tuple(args) if old is None else tuple(a.either(b) for a, b in zip(old, args))
        self.args[rel] = new
        return new != old

    def enter(self, r, args):
        """What rule r knows when its cue fits a mark with these arguments, or None if it can't."""
        env = Env()
        for i in r.head:
            if i.rel in ("=", "!="):
                continue
            given = args if i is r.head[0] else self.args.get(i.rel)
            if given is None:
                return None
            for t, known in zip(i.args, given):
                if known.signs is not None and not env.meet(t, known.signs):
                    return None
                if isinstance(t, Var):
                    env.at.setdefault(t, {}).update(known.at)
        tests = [t for t in [*r.head, *r.guard] if t.rel in ("=", "!=")]
        for _ in range(2):                           # a place can become known by another test
            for t in tests:
                what, sign = t.args
                if isinstance(sign, (Var, Place, Square)):
                    if t.rel == "=" and isinstance(sign, Var) and env.get(what) is not None and not env.meet(sign, env.get(what)):
                        return None
                elif not (env.meet(what, frozenset([sign])) if t.rel == "=" else env.less(what, sign)):
                    return None
        return env

    def leave(self, r, env):
        """The marks that rule r writes, with what is known of their arguments."""
        new = lambda t: isinstance(t, (Var, Square)) and ((t.line if isinstance(t, Square) else t) not in head or env.get(t) is None)
        head = set(names(r.head))
        for i in r.body:
            if i.rel == "=" and not isinstance(i.args[1], (Var, Place, Square)):
                env.meet(i.args[0], frozenset([i.args[1]]))
        facts = [i for i in r.body if i.rel in self.prog.facts]
        for _ in range(3):
            for i in r.body:
                ends = [self.out[q] for q in self.by.get(i.rel, ()) if q in self.out
                        and self.enter(self.prog.rules[q], tuple(map(env.known, i.args)))]
                if ends:
                    for t, *known in zip(i.args, *ends):
                        whole = known[0]
                        for k in known[1:]:
                            whole = whole.either(k)
                        if whole.signs and isinstance(t, (Var, Square)):
                            env.meet(t, whole.signs)
                        if isinstance(t, Var):
                            for k, signs in whole.at:
                                env.meet(Square(t, Place(None, k)), signs)
            for i in facts:
                if any(map(new, i.args)):
                    for t, signs in zip(i.args, self.rows(i.rel, tuple(map(env.get, i.args)))):
                        if new(t) and signs:
                            env.meet(t, signs)
        for i in r.body:
            if i.rel not in ("=", "!=") and i.rel not in self.prog.facts:
                yield i, tuple(map(env.known, i.args))

    def rows(self, fact, known):
        """What each entry of a fact can be, if the entries are among these."""
        if (fact, known) not in self.columns:
            fit = [row for row in self.prog.facts[fact] if all(k is None or x in k for x, k in zip(row, known))]
            self.columns[fact, known] = [frozenset(c) for c in zip(*fit)] or [None] * len(known)
        return self.columns[fact, known]

    def next(self, n):
        """Each mark that rule n writes, with the numbers of the rules that can work on it. None if n never fits."""
        r = self.prog.rules[n]
        env = self.enter(r, self.args[r.head[0].rel]) if r.head[0].rel in self.args else None
        if env is None:
            return None
        return [(i.rel, []) for i in r.body if i.rel in self.prog.facts] + [
            (i.rel, [q for q in self.by.get(i.rel, ()) if self.enter(self.prog.rules[q], args)]) for i, args in self.leave(r, env)]
