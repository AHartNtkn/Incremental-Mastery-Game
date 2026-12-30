"""Unfolding and sharing on CHR programs (from the project lead's Mastery-DAG-Theory, side/decompose).

1. unfold   erase the names that the author gave to groups of steps
2. share    give a name again to whatever is repeated, so that it is learned once
"""
import hashlib
import itertools
from collections import Counter, defaultdict

from .language import Item, Place, Program, Rule, Square, Var, names, put


def once(prog):
    """Drop repeated steps from a body, except constraints whose number matters: those that some rule uses up, and those
    that lead to one."""
    counted = {r.head[n].rel for r in prog.rules for n in r.drop}
    while True:
        more = {i.rel for r in prog.rules for i in r.head if any(j.rel in counted for j in r.body)} - counted - {"=", "!="}
        if not more:
            break
        counted |= more

    def clean(body, contents={}):
        def matters(i):
            return i.rel in counted or any(map(matters, contents.get(i.rel, ())))
        return [i for n, i in enumerate(body) if matters(i) or i not in body[:n]]
    return clean


# 1. unfold ------------------------------------------------------------------

def helpers(prog):
    """Marks that do nothing but stand for a group of steps."""
    heads = Counter(i.rel for r in prog.rules for i in r.head if i.rel not in ("=", "!="))
    out = {}
    for r in prog.rules:
        h = r.head[0]
        if len(r.head) == 1 and not r.guard and heads[h.rel] == 1 and all(isinstance(a, Var) for a in h.args) \
                and len(set(h.args)) == len(h.args) and all(i.rel != h.rel for i in r.body):
            out[h.rel] = r
    return out


def unfold(prog):
    rules = [Rule(list(r.head), list(r.body), r.drop, r.guard) for r in prog.rules]
    prog = Program(prog.facts, rules, prog.asks)
    count, clean = itertools.count(), once(prog)
    while True:
        used = {i.rel for r in rules for i in r.body}
        h = helpers(prog)
        name = min((n for n in h if n in used), default=None)
        if name is None:
            return prog
        head, steps = h[name].head[0], list(h[name].body)
        for r in rules:
            body = []
            for i in r.body:
                if i.rel != name:
                    body.append(i)
                    continue
                n = next(count)
                s = {v: Var(f"{v.name}~{n}") for v in names(steps)}
                s.update(zip(head.args, i.args))
                body += [put(x, s) for x in steps]
            r.body = clean(body)
        if name not in prog.asks:
            rules.remove(h[name])


# 2. share -------------------------------------------------------------------

def argument_sorts(prog):
    """(mark, position) -> 'place', 'square' or 'line'."""
    sort = {}
    while True:
        before = len(sort)
        for r in prog.rules:
            all_items = r.head + r.body
            here = {}
            for i in all_items:
                for p, a in enumerate(i.args):
                    if isinstance(a, Square):
                        here[a.line] = "line"
                        if a.place.base is not None:
                            here[a.place.base] = "place"
                        sort[i.rel, p] = "square"
                    elif isinstance(a, Place):
                        here[a.base] = "place"
                        sort[i.rel, p] = "place"
                    elif isinstance(a, int) and i.rel not in prog.facts and i.rel not in ("=", "!="):
                        sort[i.rel, p] = "place"
                    elif isinstance(a, Var) and i.rel in prog.facts:
                        here[a] = "square"
            for i in all_items:
                if i.rel in ("=", "!=") or i.rel in prog.facts:
                    continue
                for p, a in enumerate(i.args):
                    if isinstance(a, Var):
                        if a in here:
                            sort[i.rel, p] = here[a]
                        elif (i.rel, p) in sort:
                            here[a] = sort[i.rel, p]
        if len(sort) == before:
            return sort


def as_place(t):
    if isinstance(t, int):
        return None, t
    return (t.base, t.off) if isinstance(t, Place) else (t, 0)


def pattern(items, facts, sort):
    """The items with numbered slots instead of names, and what stands in each slot.
    Places are counted from the lowest one, so that a step looks the same anywhere."""
    low = {}

    def places(t, rel, p):
        if isinstance(t, Square):
            return [as_place(t.place)] if rel in facts or rel == "=" else []
        return [as_place(t)] if sort.get((rel, p)) == "place" and rel not in facts and rel != "=" else []

    for i in items:
        for p, a in enumerate(i.args):
            for b, o in places(a, i.rel, p):
                low[b] = min(low.get(b, o), o)
    slots = {}

    def slot(key, term):
        return Var(str(slots.setdefault(key, (len(slots), term))[0]))

    def place(t, bare):
        b, o = as_place(t)
        m = low[b]
        v = slot(("place", b), m if b is None else Place(b, m) if m else b)
        return v if bare and o == m else Place(v, o - m)

    out = []
    for i in items:
        args = []
        for p, a in enumerate(i.args):
            if places(a, i.rel, p):
                args.append(Square(slot(a.line, a.line), place(a.place, False)) if isinstance(a, Square) else place(a, True))
            elif isinstance(a, (Var, Square)):
                args.append(slot(a, a))
            else:
                args.append(a)
        out.append(Item(i.rel, tuple(args)))
    return tuple(out), tuple(t for _, t in sorted(slots.values(), key=lambda x: x[0]))


def settled(rule):
    """The steps in an order that depends only on how they are connected, not on how
    the author happened to list or name them."""
    def code(x):
        return hashlib.md5(repr(x).encode()).hexdigest()

    def look(i, colour):
        s = {v: Var(colour[v]) for v in names(i)}
        return repr(put(i, s))

    colour = {v: "new" for v in names(rule.body)}
    colour.update({v: f"head{n}" for n, v in enumerate(dict.fromkeys(names(rule.head)))})
    for _ in range(len(rule.body) + 1):
        near = defaultdict(list)
        for i in rule.body:
            seen = look(i, colour)
            for p, v in enumerate(names(i)):
                near[v].append((p, seen))
        colour = {v: code((c, sorted(near[v]))) for v, c in colour.items()}
    return sorted(rule.body, key=lambda i: look(i, colour))


def share(prog):
    """Join the two steps that occur together most often, again and again. Then drop
    every group that isn't worth its name: naming it must leave less to learn."""
    facts, sort = prog.facts, argument_sorts(prog)
    written = [Rule(list(r.head), settled(r), r.drop, r.guard) for r in prog.rules]
    # Rules for one mark that say the same with another cue are one thing to learn, so they count once.
    same = {}
    for r in written:
        same.setdefault((r.head[0], tuple(r.body), tuple(r.head[n] for n in r.drop)), r)
    first = [same[r.head[0], tuple(r.body), tuple(r.head[n] for n in r.drop)] for r in written]
    rules = list(same.values())
    contents, clean = {}, once(prog)

    def pairs(body):
        links = defaultdict(set)
        for n, i in enumerate(body):
            for v in names(i):
                links[v].add(n)
        near = {(a, b) for ns in links.values() for a, b in itertools.combinations(sorted(ns), 2)}
        for a, b in sorted(near):
            yield min((pattern([x, y], facts, sort) for x, y in ((body[a], body[b]), (body[b], body[a]))),
                      key=lambda k: repr(k[0])), a, b

    cache = {}

    def cached(body):
        key = tuple(body)
        if key not in cache:
            cache[key] = list(pairs(body))
        return cache[key]

    while True:
        count = Counter()
        for r in rules:
            taken = defaultdict(set)
            for (key, _), a, b in cached(r.body):
                if not taken[key] & {a, b}:
                    taken[key] |= {a, b}
                    count[key] += 1
        best = min(count, key=lambda k: (-count[k], repr(k)), default=None)
        if best is None or count[best] < 2:
            break
        name = f"group{len(contents)}"
        contents[name] = list(best)
        for k, t in _slot_sorts(best, facts, sort).items():
            sort[name, k] = t
        for r in rules:
            while True:
                hit = next((h for h in cached(r.body) if h[0][0] == best), None)
                if not hit:
                    break
                (_, terms), a, b = hit
                r.body = [i for n, i in enumerate(r.body) if n not in (a, b)] + [Item(name, terms)]

    def expand(body, name):
        out = []
        for i in body:
            if i.rel == name:
                s = {Var(str(k)): t for k, t in enumerate(i.args)}
                out += [put(x, s) for x in contents[name]]
            else:
                out.append(i)
        return clean(out, contents)

    while True:
        # A question that has come down to a single group gives it its name.
        own = {}
        for r in rules:
            h = r.head[0]
            if h.rel in prog.asks and len(r.head) == 1 and not r.guard and len(r.body) == 1 and r.body[0].rel in contents \
                    and all(isinstance(a, Var) for a in h.args):
                own.setdefault(r.body[0].rel, r)
        uses = Counter(i.rel for b in [r.body for r in rules] + list(contents.values()) for i in b)
        drop = [n for n in contents if (uses[n] < 2 if n in own else (uses[n] - 1) * len(contents[n]) <= uses[n])]
        if not drop:
            break
        n = min(drop, key=lambda n: (uses[n], int(n[5:])))
        for r in rules:
            r.body = expand(r.body, n)
        for m in contents:
            contents[m] = expand(contents[m], n)
        del contents[n]

    # Each group becomes a rule that mentions only what matters outside of it.
    todo = [(r, set(names(r.head + r.guard))) for r in rules]
    for n in sorted(contents, key=lambda n: -int(n[5:])):
        places = [(r, i, shown) for r, shown in todo for i in r.body if i.rel == n]
        keep, fixed = [], {}
        for k in range(len(places[0][1].args)):
            terms = [i.args[k] for _, i, _ in places]
            if all(isinstance(t, int) and t == terms[0] for t in terms):
                fixed[Var(str(k))] = terms[0]
            elif any(not isinstance(t, Var) or t in shown or any(t in names(j) for j in r.body if j is not i) \
                    or t in names(i.args[:k] + i.args[k + 1:])
                     for t, (r, i, shown) in zip(terms, places)):
                keep.append(k)
        head, name = [Var(str(k)) for k in keep], n
        owner = own.get(n)
        if owner:
            order = [Var(str(owner.body[0].args.index(a))) for a in owner.head[0].args if a in owner.body[0].args]
            if set(order) == set(head) and len(order) == len(owner.head[0].args):
                head, name = order, owner.head[0].rel
        for r, i, _ in places:
            if name != n and r is owner:
                continue
            r.body[r.body.index(i)] = Item(name, tuple(i.args[int(v.name)] for v in head))
        body = [put(i, fixed) for i in contents[n]]
        if name != n:
            s = dict(zip(head, owner.head[0].args))
            s.update({v: Var(f"{v.name}~") for v in names(body) if v not in s})
            owner.body = [put(i, s) for i in body]
        else:
            rule = Rule([Item(n, tuple(head))], body, (0,))       # only a name, so it goes when it is spelled out
            rules.append(rule)
            todo.append((rule, set(head)))
    for r in rules:                       # readable names
        s = {v: Var("v" + v.name.replace("~", "_")) for v in names(r.head + r.body) if v.name[0].isdigit()}
        r.head, r.body = [put(i, s) for i in r.head], [put(i, s) for i in r.body]
    for r, one in zip(written, first):
        r.body = list(one.body)
    return Program(prog.facts, written + rules[len(same):], prog.asks)


def _slot_sorts(items, facts, sort):
    out = {}
    for i in items:
        for p, a in enumerate(i.args):
            if isinstance(a, Square):
                out[int(a.line.name)] = "line"
                out[int(a.place.base.name)] = "place"
            elif isinstance(a, Place):
                out[int(a.base.name)] = "place"
            elif isinstance(a, Var):
                t = "square" if i.rel in facts or i.rel == "=" else sort.get((i.rel, p), "line")
                out.setdefault(int(a.name), t)
    return out
