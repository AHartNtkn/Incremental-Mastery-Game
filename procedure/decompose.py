"""Break a subject's methods into skills, order them, and make each skill's problems.

    python3 procedure/decompose.py content/<subject>/methods

The folder holds the domain (board.py: what the screen can hold, the moves, what can be seen, problems with their
right answers), the methods (methods.txt: for every task, rules that say what to do at each cue) and the names
(names.json). Nothing here knows the subject. Writes content/<subject>/dag.json, the skill graph the game reads, and
problems.json beside the methods.

1. run      do every problem by the methods; a cue no rule or two rules answer, or a wrong result, stops the build
2. unfold   put the steps of every mark that only names a group of steps in its place
3. share    give a name again to steps that occur together, where that leaves less to learn
4. order    A comes before B when everything that can need B can also need A
5. pose     find each skill's problems: work that takes the skill and nothing the player has not learned yet

A skill is one rule (what to do at one cue) or one move. Three kinds of node are pruned: moves the domain calls base
or handling, rules that do nothing but handling (such as laying the card that says what is already seen), and tasks
that are nothing but a skill under another name, which give that skill their name. The author can prune more, with a
reason, in methods.txt.
"""
import importlib.util
import itertools
import json
import re
import sys
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path

sys.setrecursionlimit(20000)
SAMPLES = 40          # problems written out for each skill
ENOUGH = 20           # a skill is put late enough to have this many different problems, if the methods give them


# reading the methods ----------------------------------------------------------

@dataclass(frozen=True)
class Col:
    """A column: base + off, or a fixed one when base is None."""
    base: object
    off: int

    def __str__(self):
        return str(self.off) if self.base is None else self.base + (f"{self.off:+d}" if self.off else "")


@dataclass(frozen=True)
class Sign:
    text: str

    def __str__(self):
        return repr(self.text)


def term(t):
    """A row is a str; a column a Col; a card a Sign."""
    t = t.strip()
    if t[0] == "'":
        return Sign(t[1:-1])
    if re.fullmatch(r"-?\d+", t):
        return Col(None, int(t))
    if m := re.fullmatch(r"([a-z]\w*)([+-]\d+)?", t):
        return Col(m[1], int(m[2] or 0))
    assert re.fullmatch(r"[A-Z]\w*", t), f"not a row or a column: {t}"
    return t


@dataclass(frozen=True)
class Step:
    name: str
    args: tuple

    def __str__(self):
        return f"{self.name}({', '.join(map(str, self.args))})"


@dataclass(frozen=True)
class Seen:
    """What the left side of a look is about, how it compares, and with what."""
    what: str
    row: str
    col: object
    op: str
    right: object         # Col for a number or a column, Sign, or another (row, col)

    def __str__(self):
        cell = lambda r, c: f"{r}[{c}]"
        lhs = {"cell": f"{self.row}[{self.col}]", "left": f"{self.row}[>{self.col}]", "right": f"{self.row}[<{self.col}]",
               "row": self.row, "col": str(self.col)}[self.what]
        return f"{lhs} {self.op} {cell(*self.right) if isinstance(self.right, tuple) else self.right}"


@dataclass
class Rule:
    head: Step
    cue: tuple            # any of these, each a tuple of looks that must all hold
    body: list
    id: str = ""

    def __str__(self):
        when = " or ".join(" and ".join(map(str, c)) for c in self.cue)
        return f"{self.head}{' when ' + when if when else ''}: {', '.join(map(str, self.body))}"


STEP = re.compile(r"(\w+)\(([^)]*)\)")


def steps(text):
    out = [Step(m[1], tuple(term(a) for a in m[2].split(","))) for m in STEP.finditer(text)]
    assert not STEP.sub("", text).strip(" ,\n"), f"not steps: {text}"
    return out


def seen(text):
    m = re.fullmatch(r"\s*(\w+)(?:\[([<>]?)([^\]]+)\])?\s*(!=|=|<|>)\s*(.+?)\s*", text)
    assert m, f"not a look: {text}"
    if r := re.fullmatch(r"(\w+)\[([^\]]+)\]", m[5]):
        right = (r[1], term(r[2]))
    else:
        right = term(m[5])
    if m[3]:
        return Seen({"": "cell", ">": "left", "<": "right"}[m[2]], m[1], term(m[3]), m[4], right)
    return Seen("col", "", term(m[1]), m[4], right) if m[1][0].islower() else Seen(
        "cell" if isinstance(right, Sign) else "row", m[1], Col(None, 0) if isinstance(right, Sign) else None, m[4], right)


def parse(text):
    rules, tasks, cut = [], {}, {}
    text = re.sub(r"(?m)^#.*$", "", text)
    def prune_(m):
        cut[m[1]] = m[2]
        return ""
    text = re.sub(r'(?m)^prune (\S+)\s+"([^"]*)"$', prune_, text)
    def task(m):
        tasks[m[1]] = m[2]
        return ""
    text = re.sub(r'(?m)^task (\w+)\([^)]*\)\s+"([^"]*)"$', task, text)
    for part in re.split(r"\.\s*(?:\n|$)", text):
        if not part.strip():
            continue
        head, body = part.split(":", 1)
        head, _, cue = head.partition(" when ")
        rules.append(Rule(steps(head)[0], tuple(tuple(seen(x) for x in c.split(" and ")) for c in cue.split(" or ")) if cue else (),
                          steps(body)))
    return rules, tasks, cut


# doing the work -----------------------------------------------------------------

@dataclass
class Done:
    """One use of a rule: what it was used on, and every skill the work it set off took."""
    skill: str
    head: Step
    before: dict
    after: dict
    took: set = field(default_factory=set)
    drags: int = 0

    @property
    def key(self):
        return self.head.name, tuple(a if isinstance(a, int) else self.before[a] for a in self.head.args)


class Worker:
    def __init__(self, domain, rules):
        self.d, self.by = domain, defaultdict(list)
        for r in rules:
            self.by[r.head.name].append(r)
        self.free = itertools.count()

    def sees(self, b, s, env):
        val = lambda t: (t.off + (env[t.base] if t.base else 0)) if isinstance(t, Col) else t.text if isinstance(t, Sign) \
            else b.look("cell", env[t[0]], val(t[1]))
        left = val(s.col) if s.what == "col" else b.look(s.what, env[s.row], *([val(s.col)] if s.col else []))
        right = val(s.right)
        return {"=": left == right, "!=": left != right, "<": left < right if s.op == "<" else 0,
                ">": left > right if s.op == ">" else 0}[s.op]

    def do(self, b, name, args, log):
        """Do one step, a move or a mark. Returns the skills it took and the number of drags."""
        rows = [a for a in args if isinstance(a, str) and a in b.rows]
        if name in self.d.MOVES:
            before = {a: b.picture(a) for a in rows}
            self.d.MOVES[name][1](b, *args)
            if not self.d.MOVES[name][2]:
                rows = [a for a in args if isinstance(a, str)]
                log.append(Done(name, Step(name, tuple(args)), {a: before.get(a, ()) for a in rows},
                                {a: b.picture(a) for a in rows}, {name}, 1))
            return {name}, 1
        fit = []
        for r in self.by[name]:
            env = {}
            for p, a in zip(r.head.args, args, strict=True):
                env[p.base if isinstance(p, Col) else p] = a
            if not r.cue or any(all(self.sees(b, s, env) for s in c) for c in r.cue):
                fit.append((r, env))
        assert len(fit) == 1, f"{len(fit)} rules answer {name}{args} on {[(a, b.picture(a)) for a in args if isinstance(a, str)]}"
        r, env = fit[0]
        rows = [a for a in args if isinstance(a, str)]
        use = Done(r.id, Step(name, tuple(args)), {a: b.picture(a) for a in rows}, {})
        use.took = {r.id} if r.body else set()
        for s in r.body:
            for a in s.args:
                if isinstance(a, str) and a not in env:
                    env[a] = f"free{next(self.free)}"
            t, n = self.do(b, s.name, [env[a] if isinstance(a, str) else a.text if isinstance(a, Sign)
                                       else a.off + (env[a.base] if a.base else 0) for a in s.args], log)
            use.took |= t
            use.drags += n
        use.after = {a: b.picture(a) for a in rows}
        if r.body:
            log.append(use)
        return use.took, use.drags


def study(domain, rules):
    """Do every problem the domain gives, check its result, and return every use of every rule."""
    w, log, count = Worker(domain, rules), [], defaultdict(int)
    for task, given, want, shelf in domain.problems():
        b, args = domain.Board(), []
        for k, g in enumerate(given):
            if isinstance(g, tuple):
                args.append(g[1])
                continue
            args.append(f"given{k}")
            b.rows[args[-1]] = domain.put(g) if g is not None else {}
        w.do(b, task, args, log)
        for k, v in domain.expected(task, given, want).items():
            assert domain.read(b, args[k]) == v, f"{task}{given}: {domain.read(b, args[k])} instead of {v}"
        assert b.shelf == shelf, (task, given, b.shelf)
        count[task] += 1
    return log, count


# 2. unfold ------------------------------------------------------------------------

def put(t, s):
    if isinstance(t, Col):
        if t.base not in s:
            return t
        c = s[t.base]
        return Col(c.base, c.off + t.off)
    return s.get(t, t) if isinstance(t, str) else t


def unfold(rules, tasks):
    """Take away every mark that has one rule and no cue: it only names its steps."""
    count = itertools.count()
    while True:
        by = defaultdict(list)
        for r in rules:
            by[r.head.name].append(r)
        used = {s.name for r in rules for s in r.body}
        name = min((n for n, rs in by.items() if n in used and len(rs) == 1 and not rs[0].cue
                    and all(s.name != n for s in rs[0].body)), default=None)
        if name is None:
            return rules
        h = by[name][0]
        for r in rules:
            body = []
            for s in r.body:
                if s.name != name:
                    body.append(s)
                    continue
                n = next(count)
                env = {a: f"{a}{n}_" for q in h.body for a in q.args if isinstance(a, str)}
                env.update({p.base if isinstance(p, Col) else p: a for p, a in zip(h.head.args, s.args)})
                body += [Step(q.name, tuple(put(a, env) for a in q.args)) for q in h.body]
            r.body = body
        if name not in tasks:
            rules = [r for r in rules if r is not h]


# 3. share -------------------------------------------------------------------------

def pattern(run):
    """The steps with numbered places instead of names, and what stands in each place. Columns count from the
    lowest one used, so the same work looks the same in every column."""
    low = {}
    for s in run:
        for a in s.args:
            if isinstance(a, Col):
                low[a.base] = min(low.get(a.base, a.off), a.off)
    slot, out = {}, []
    for s in run:
        args = []
        for a in s.args:
            if isinstance(a, Col):
                k = slot.setdefault(("col", a.base), (f"c{len(slot)}", Col(a.base, low[a.base])))
                args.append(Col(k[0], a.off - low[a.base]))
            elif isinstance(a, Sign):
                args.append(a)
            else:
                args.append(slot.setdefault(a, (f"R{len(slot)}", a))[0])
        out.append(Step(s.name, tuple(args)))
    return tuple(out), dict(slot.values())


def share(rules, tasks):
    """Again and again, name the run of steps whose naming saves most. n steps in k places are n*k steps to learn
    without a name, and n + k with one."""
    rules, made = list(rules), 0
    while True:
        places = defaultdict(list)
        for r in rules:
            for i in range(len(r.body)):
                for j in range(i + 2, len(r.body) + 1):
                    p = pattern(r.body[i:j])[0]
                    if not any(q is r and i < e for q, _, e in places[p]):
                        places[p].append((r, i, j))
        saves = lambda p: len(p) * len(places[p]) - len(p) - len(places[p])
        best = max(places, key=lambda p: (saves(p), len(p), str(p)), default=None)
        if best is None or saves(best) <= 0:
            return rules
        # What the rest of a rule never mentions stays inside the group.
        shown = set()
        for r, i, j in places[best]:
            rest = {a for s in [r.head, *r.body[:i], *r.body[j:]] for a in s.args if isinstance(a, str)}
            shown |= {k for k, a in pattern(r.body[i:j])[1].items() if isinstance(a, Col) or a in rest}
        slots = [k for k in pattern(places[best][0][0].body[places[best][0][1]:places[best][0][2]])[1] if k in shown]
        # A task that is nothing but these steps gives them its name.
        name = next((r.head.name for r, i, j in places[best] if r.head.name in tasks and not r.cue and j - i == len(r.body)
                     and [pattern(r.body)[1][k] for k in slots] == list(r.head.args)), None)
        if name is None:
            made += 1
            name = f"group{made}"
            rules.append(Rule(Step(name, tuple(Col(k, 0) if k[0] == "c" else k for k in slots)), (), list(best)))
        for r, i, j in sorted(places[best], key=lambda p: -p[1]):
            if r.head.name != name:
                s = pattern(r.body[i:j])[1]
                r.body[i:j] = [Step(name, tuple(s[k] for k in slots))]


# 4. order -------------------------------------------------------------------------

def order(log, tasks):
    """skill -> the skills before it.

    A comes before B when everything that can need B can also need A, so a step that only some of B's callers
    bring in stays out of B's way. A task comes after everything its own problems can need. Where two skills can
    each need the other, the one the other needs every time comes first."""
    can, always = defaultdict(set), {}
    for u in log:
        can[u.skill] |= u.took
        always[u.skill] = always.get(u.skill, u.took) & u.took
    needed = defaultdict(set)
    for c, t in can.items():
        for a in t:
            needed[a].add(c)
    before = {}
    for b in can:
        whole = b.split(".")[0] in tasks
        before[b] = {a for a in can[b] if a != b and (whole or needed[b] <= needed[a])}
    first = {b: {a for a in before[b] if b not in before[a] or (a in always[b] and b not in always[a])} for b in can}
    both = {tuple(sorted((a, b))) for b in can for a in before[b] if b in before[a] and a not in first[b] and b not in first[a]}
    return first, both


def close(first):
    done = {}
    def up(b, path=()):
        assert b not in path, f"a circle: {path}"
        if b not in done:
            done[b] = set(first[b]).union(*(up(a, (*path, b)) for a in first[b]))
        return done[b]
    for b in first:
        up(b)
    return done


def playable(log, first):
    """Every skill must have enough problems that take only it and what comes before it. Where the order alone doesn't
    give them, the least that is missing is put before it."""
    uses, added = defaultdict(lambda: defaultdict(set)), []
    for u in log:
        uses[u.skill][frozenset(u.took)].add(u.key)
    while True:
        up = close(first)
        for b in sorted(uses, key=lambda b: (len(up[b]), b)):
            have = set().union(*(k for t, k in uses[b].items() if t <= up[b] | {b}))
            if len(have) >= min(ENOUGH, len(set().union(*uses[b].values()))):
                continue
            more = [t - up[b] - {b} for t in uses[b]]
            more = [t for t in more if t and all(b not in up[a] for a in t)]
            if not more:
                assert have, f"{b} has no problem that can come before what needs it"
                continue
            least = min(more, key=lambda t: (len(t.union(*(up[a] for a in t))), sorted(t)))
            first[b] |= least
            added.append((b, sorted(least)))
            break
        else:
            return up, added


# 5. pose --------------------------------------------------------------------------

def pose(log, up):
    """skill -> its problems: the widest work that takes the skill and nothing not yet learned, hardest last."""
    kind = {b: up[b] | {b} for b in up}
    found = {b: {} for b in up}
    for u in log:
        for b in u.took:
            if u.took <= kind[b]:
                found[b].setdefault(u.key, u)
    out = {}
    for b, us in found.items():
        us = sorted(us.values(), key=lambda u: (len(u.took), u.drags, str(u.before)))
        at = range(len(us)) if len(us) <= SAMPLES else [round(k * (len(us) - 1) / (SAMPLES - 1)) for k in range(SAMPLES)]
        names = lambda u: {a: f"row{k + 1}" for k, a in enumerate(x for x in u.head.args if isinstance(x, str))}
        out[b] = len(us), [dict(do=u.head.name, on=[names(u).get(a, a) for a in u.head.args],
                                start={n: dict(u.before[a]) for a, n in names(u).items()},
                                end={n: dict(u.after[a]) for a, n in names(u).items()},
                                drags=u.drags, takes=sorted(u.took)) for u in (us[k] for k in at)]
    return out


# the whole ------------------------------------------------------------------------

def number(rules):
    seen_ = defaultdict(int)
    many = defaultdict(int)
    for r in rules:
        many[r.head.name] += bool(r.body)
    for r in rules:
        if r.body:
            seen_[r.head.name] += 1
            r.id = r.head.name + "." + str(seen_[r.head.name])


def build(folder):
    spec = importlib.util.spec_from_file_location("domain", folder / "board.py")
    domain = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(domain)
    rules, tasks, cut = parse((folder / "methods.txt").read_text())
    heads = {r.head.name for r in rules}
    for r in rules:
        for s in r.body:
            assert s.name in heads or s.name in domain.MOVES, f"nothing says how to {s.name}"
    known = {m for m, (_, _, why) in domain.MOVES.items() if why}

    number(rules)
    _, count = study(domain, rules)                       # as the author wrote them
    assert set(count) == set(tasks), f"no problems for {set(tasks) - set(count)}"
    written = len(rules)
    rules = share(unfold(rules, tasks), tasks)
    number(rules)
    log, _ = study(domain, rules)                         # and again as decomposed
    unused = {r.id for r in rules if r.body} - {u.skill for u in log}
    assert not unused, f"no problem uses {unused}"
    plain = {r.id for r in rules if r.body and r.head.name not in tasks and {s.name for s in r.body} <= known}
    assert set(cut) <= {r.id for r in rules}, f"nothing to prune is called {set(cut)}"
    first, both, also = prune(log, tasks, rules, known | plain | set(cut))
    up, added = playable(log, first)
    return dict(domain=domain, rules=rules, tasks=tasks, pruned=sorted(plain | set(cut)), log=log, up=up, both=both, added=added,
                also=also, count=count, written=written, problems=pose(log, up))


def prune(log, tasks, rules, known):
    """Order what is left when the known things are gone, and give every task that is a single step, with a single skill
    right before it, to that skill. Returns the order, the pairs without one, and skill -> the tasks it does."""
    also = defaultdict(list)
    def drop(gone):
        for u in log:
            u.took -= gone
        log[:] = [u for u in log if u.skill not in gone]
    drop(known)
    while True:
        first, both = order(log, tasks)
        prereqs = near(close(first))
        one = next((r for r in rules if r.id in prereqs and r.head.name in tasks and not r.cue and len(r.body) == 1
                    and len(prereqs[r.id]) == 1), None)
        if one is None:
            return first, both, also
        also[prereqs[one.id][0]].append(one.head.name)
        drop({one.id})


def near(up):
    return {b: sorted(a for a in up[b] if not any(a in up[c] for c in up[b])) for b in up}


def main(folder):
    folder = folder.resolve()
    W = build(folder)
    rule = {r.id: str(r) for r in W["rules"]} | {m: v[0] for m, v in W["domain"].MOVES.items()}
    names = json.loads((folder / "names.json").read_text())
    up, prereqs = W["up"], near(W["up"])
    assert set(names) == set(up), f"names.json lacks {set(up) - set(names)} and names no skill with {set(names) - set(up)}"
    level = {}
    for b in sorted(up, key=lambda b: len(up[b])):
        level[b] = 1 + max((level[a] for a in prereqs[b]), default=0)
    does = defaultdict(list)
    for b in up:
        if b.split(".")[0] in W["tasks"]:
            does[b].append(b.split(".")[0])
    for b, ts in W["also"].items():
        does[b] += ts
    nodes = [dict(id=b, title=names[b], newUnit=b, composite=bool(up[b]), prereqs=prereqs[b],
                  components=sorted(up[b] | {b}), rule=rule[b], level=level[b],
                  tasks=[W["tasks"][t] for t in does[b]], problems=W["problems"][b][0])
             for b in sorted(up, key=lambda b: (level[b], b))]
    dump = lambda path, x: path.write_text(json.dumps(x, indent=1, ensure_ascii=False) + "\n")
    dump(folder.parent / "dag.json", dict(schema="mastery-dag/4", subject=folder.parent.name, build="procedure/decompose.py",
                                          pruned={b: rule[b] for b in W["pruned"]}, nodes=nodes))
    dump(folder / "problems.json", {b: ps for b, (_, ps) in W["problems"].items()})
    print(sum(W["count"].values()), "problems done, all right;", W["written"], "rules written,", len(W["rules"]), "after sharing")
    print(len(up), "skills,", sum(map(len, prereqs.values())), "arrows,", max(level.values()), "levels")
    print("fewest problems:", sorted((n, b) for b, (n, _) in W["problems"].items())[:5])
    print("put first so there is enough to play:", W["added"])


if __name__ == "__main__":
    main(Path(sys.argv[1]))
