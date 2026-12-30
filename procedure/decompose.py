"""Compile a subject's CHR program into its skill DAG and each skill's problems (P).

    python3 procedure/decompose.py content/<subject>/methods

The folder holds program.chr (the program, in the one dialect of procedure/chr/language.py), problems.py (queries with
known answers, the tasks' names and what to prune) and names.json (each skill's name). Writes content/<subject>/dag.json,
the skill graph the game reads, and problems.json beside the program.

0. cover    from the starts each task takes (problems.py), work out inputs that take every way through the program
1. run      answer every query with the program as written; a wrong answer stops the build
2. unfold   replace every mark that only names a group of steps by the steps (chr/share.py)
3. share    give a name again to steps that occur together, where that leaves less to learn (chr/share.py)
4. split    a piece is one rule, or one direction of one fact table
5. prune    drop what problems.py prunes with a reason, rules that write only constants or use only what is pruned, and
            queries that are nothing but one skill, which give that skill their name
6. order    A comes before B when everything that can need B can also need A
7. pose     a skill's problems are the marks whose whole work takes the skill and only skills before it
"""
import importlib.util
import json
import random
import sys
from collections import Counter, defaultdict
from itertools import chain
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from chr.cover import Tracing, filled, inputs, ways          # noqa: E402
from chr.language import Var, names, parse, put, show            # noqa: E402
from chr.run import Board, find_square_args          # noqa: E402
from chr.share import share, unfold                  # noqa: E402

POSED = 300           # inputs drawn at random for each task, as more tests and to have problems to choose from
SAMPLES = 40          # problems written out for each skill
ENOUGH = 20           # a skill is put late enough to have this many different problems, if the queries give them


def rule_ids(prog):
    """The id of each rule: its first mark's name, and which of that mark's rules it is. Rules for one mark that write
    the same are one piece with several cues."""
    many, out, same = Counter(), [], {}
    for r in prog.rules:
        rel, slot = r.head[0].rel, {}
        gone = [r.head[n] for n in r.drop]
        for v in names([r.head[0], *r.body, *gone]):
            slot.setdefault(v, Var(f"v{len(slot)}"))
        what = rel, repr([[put(i, slot) for i in part] for part in ([r.head[0]], r.body, gone)])
        if what not in same:
            many[rel] += 1
            same[what] = f"{rel}.{many[rel]}"
        out.append(same[what])
    return out


def fact_id(name, given):
    return f"{name}:{''.join('abcdefgh'[i] for i in given)}"


# doing the queries ----------------------------------------------------------------

def study(prog, queries):
    """Answer every query. Returns what every use of every piece took, and every mark as a problem:
    {what it took: {key: problem}}."""
    find_square_args(prog)
    b, ids = Board(prog), rule_ids(prog)
    pieces = {n: p for p, n in b.ids.items()}
    uses, marks, count = set(), defaultdict(dict), Counter()
    read = {i.rel for r in prog.rules for i in r.head} | set(prog.facts)
    for task, start, squares, check in queries:
        b.run(start, squares)
        wrong = check(b)
        assert wrong is None, f"wrong answer: {wrong}"
        count[task] += 1
        # each use of a rule: the marks in its cue, and what it wrote
        use, fills = defaultdict(lambda: (set(), set())), {}
        for (parents, n, child), square in zip(b.links, b.wrote):
            p = pieces[n]
            if p[0] == "fact":
                fills.setdefault(parents[0], (fact_id(p[1], p[2]), set()))[1].add(square)
            else:
                kids, wrote = use[parents, p[1]]
                kids.add(child) if child is not None else wrote.add(square)
        of = defaultdict(list)
        for (parents, n), (kids, wrote) in use.items():
            if parents:                        # the work is the first mark's; the others are what it is done with
                of[parents[0]].append((ids[n], kids, wrote))
        took, wrote, drags, made = ([()] * len(b.marks) for _ in range(4))
        for m in reversed(range(len(b.marks))):
            t, w, g, e = set(), set(), set(), set()
            if b.alive[m] and b.marks[m][0] not in read:
                e.add(m)
            if m in fills:
                t.add(fills[m][0])
                w |= fills[m][1]
                if any(b.signs[a] if type(a) is tuple else a for a in b.marks[m][1]):
                    g.add(m)
            elif of[m] and not b.signs:        # no squares: any step is work
                g.add(m)
            for n, kids, own in of[m]:
                t.add(n)
                w |= own
                for k in kids:
                    t |= took[k]
                    w |= wrote[k]
                    g |= drags[k]
                    e |= made[k]
            took[m], wrote[m], drags[m], made[m] = frozenset(t), w, g, e
        for m, (n, _) in fills.items():
            uses.add((n, frozenset([n])))
        for (parents, n), (kids, _) in use.items():
            uses.add((ids[n], frozenset([ids[n]]).union(*(took[k] for k in kids))))
        for m, (rel, args) in enumerate(b.marks):
            if took[m] and len(drags[m]):
                key, p = problem(b, rel, args, wrote[m], len(drags[m]), [x for x in start if x[0] != task],
                                 [b.marks[k] for k in sorted(made[m])])
                marks[took[m]].setdefault(key, p)
    return uses, marks, count


def problem(b, rel, args, wrote, drags, given, made):
    """The mark as a problem: what is on the board, and what the work writes there. `given` is what
    else the query gave, and `made` the constraints it leaves that no rule reads."""
    start, end, on, row = {}, {}, [], {}
    for a in args:
        if type(a) is int:
            on.append(a)
            continue
        cell = type(a) is tuple and type(a[1]) is int and (a in b.signs) and a not in b.lines
        line = a[0] if cell else a
        if line not in row:
            row[line] = f"row{len(row) + 1}"
            start[row[line]], end[row[line]] = {}, {}
        on.append([row[line], a[1]] if cell else row[line])
        for i in [a[1]] if cell else b.lines.get(line, ()):
            (end if (line, i) in wrote else start)[row[line]][i] = b.signs[line, i]
    keep = lambda d: {r: dict(sorted(v.items())) for r, v in d.items() if v}
    given = [[r, *(row.get(a, a) if type(a) is str else a for a in xs)] for r, xs in given]
    def value(a):
        if a in row:
            return row[a]
        if a in b.lines:
            return dict(sorted(b.lines[a].items()))
        return b.signs[a] if type(a) is tuple and a in b.signs else a
    p = dict(do=rel, on=on, given=given, start=keep(start), end=keep(end), made=[[r, *map(value, xs)] for r, xs in made],
             drags=drags)
    return json.dumps([rel, on, p["start"], [g for g in given if any(type(a) is str for a in g[1:])]]), p


# the order ------------------------------------------------------------------------

def order(uses, tasks):
    """skill -> the skills before it, and the pairs that need each other and have no order.

    A step that only some of B's callers bring in stays out of B's way. A query comes after everything it can need.
    Where two skills can each need the other, the one the other needs every time comes first."""
    can, always = defaultdict(set), {}
    for b, t in uses:
        can[b] |= t
        always[b] = always.get(b, t) & t
    needed = defaultdict(set)
    for c, t in can.items():
        for a in t:
            needed[a].add(c)
    before = {b: {a for a in can[b] if a != b and (b.split(".")[0] in tasks or needed[b] <= needed[a])} for b in can}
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


def near(up):
    """Leave out what follows from other arrows."""
    return {b: sorted(a for a in up[b] if not any(a in up[c] for c in up[b])) for b in up}


def playable(marks, first):
    """Every skill must have enough problems that take only it and what comes before it. Where the order alone doesn't
    give them, the least that is missing is put before it."""
    size, added = {t: len(ps) for t, ps in marks.items()}, []
    while True:
        up = close(first)
        for b in sorted(first, key=lambda b: (len(up[b]), b)):
            mine = [t for t in size if b in t]
            have = sum(size[t] for t in mine if t <= up[b] | {b})
            if have >= min(ENOUGH, sum(size[t] for t in mine)):
                continue
            more = [t - up[b] - {b} for t in mine]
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


def prune(uses, marks, known):
    uses = {(b, t - known) for b, t in uses if b not in known}
    out = defaultdict(dict)
    for t, ps in marks.items():
        if t - known:
            for k, p in ps.items():
                out[t - known].setdefault(k, p)
    return uses, out


# the inputs -----------------------------------------------------------------------

def queries(prog, domain):
    """The inputs that cover the program, as a function that lists them, and others drawn at random to pose problems from.

    domain.starts() yields (task, marks, squares, takes, check): the marks a query starts with, the squares it gives as
    (square, sign) or (square, Free(signs)), the conditions the inputs satisfy (chr/cover.py, inputs), and a function that
    returns None if a finished board holds the right answer. The check is called after starts() has moved on, so it can't
    read a variable of the loop that made it. No start may list an input that the program isn't meant to take.
    """
    if not hasattr(domain, "starts"):          # a subject that doesn't say yet which inputs its tasks take
        return domain.problems, []
    board, r, cover, more = Tracing(prog), random.Random(0), [], []
    starts = list(domain.starts())
    each = Counter(s[0] for s in starts)
    for task, marks, squares, takes, check in starts:
        d, all_ = inputs(squares, takes)
        assert all_ is not False, f"no input fits {task} {marks} {squares}"
        cover += [(task, marks, filled(squares, x), check) for x in ways(board, marks, squares, d, all_)]
        more += [(task, marks, filled(squares, x), check) for x in d.sample(all_, r, -(-POSED // each[task]))]
    return lambda: cover, more


# the whole ------------------------------------------------------------------------

def build(folder):
    spec = importlib.util.spec_from_file_location("problems", folder / "problems.py")
    domain = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(domain)
    source = parse((folder / "program.chr").read_text())
    assert set(source.asks) == set(domain.TASKS), "the queries and the tasks' names differ"
    find_square_args(source)
    cover, more = queries(source, domain)
    b, count = Board(source), Counter()
    for task, start, squares, check in chain(cover(), more):                 # as the author wrote it
        b.run(start, squares)
        wrong = check(b)
        assert wrong is None, f"wrong answer: {wrong}"
        count[task] += 1
    assert set(count) == set(domain.TASKS), f"no problems for {set(domain.TASKS) - set(count)}"
    prog = share(unfold(source))
    uses, marks, _ = study(prog, cover())                            # and again as decomposed
    if more:
        marks = study(prog, chain(cover(), more))[1]
    ids = rule_ids(prog)
    rule = {}
    for n, x in zip(ids, prog.rules):
        rule.setdefault(n, []).append(x)
    unused = set(ids) - {u for u, _ in uses}
    assert not unused, f"no input ever uses {unused}"
    of = lambda rel: {n for n in rule if n.split(".")[0] == rel}
    known = {u for u, _ in uses if u in domain.PRUNE or u.split(":")[0].split(".")[0] in domain.PRUNE}
    keep = getattr(domain, "KEEP", ())
    while True:
        done = {x for x in {n.split(".")[0] for n in rule} if of(x) <= known} | {"=", "entry"}
        done |= {f for f in prog.facts if {u for u, _ in uses if u.split(":")[0] == f} <= known}
        more = {n for n, rs in rule.items() if n not in known and n not in keep and all(i.rel in done for x in rs for i in x.body)}
        more = {n for n in more if n.split(".")[0] not in domain.TASKS or of(n.split(".")[0]) - known - more}   # a task stays
        if not more:
            break
        known |= more
    uses, marks = prune(uses, marks, known)
    # A query that is at most one step of real work, with one skill right before it, is that skill.
    idle = done - set(prog.facts) | {f for f in prog.facts if domain.PRUNE.get(f, "").startswith("handling")}
    also = defaultdict(list)
    while True:
        first, both = order(uses, domain.TASKS)
        prereqs = near(close(first))
        one = next((n for n in rule if n in prereqs and n not in keep and n.split(".")[0] in domain.TASKS
                    and len([i for i in rule[n][0].body if i.rel not in idle]) <= 1 and len(prereqs[n]) == 1), None)
        if one is None:
            break
        also[prereqs[one][0]] += [one.split(".")[0], *also.pop(one, [])]
        uses, marks = prune(uses, marks, {one})
    up, added = playable(marks, first)
    text = {n: show(rs[0]) if len(rs) == 1 else " or ".join(", ".join(map(show, x.head + x.guard)) for x in rs)
            + (" <=> " if rs[0].drop else " ==> ") + ", ".join(map(show, rs[0].body)) for n, rs in rule.items()}
    for u, _ in uses:
        if ":" in u:
            f, given = u.split(":")
            args = "abcdefgh"[:len(prog.facts[f][0])]
            text[u] = f"{f}({', '.join(args)}), to find {', '.join(x for x in args if x not in given)}"
    return dict(domain=domain, prog=prog, up=up, both=both, added=added, also=also, count=count, text=text,
                pruned=sorted(known), rules=len(source.rules), marks=marks)


def pose(W):
    """skill -> how many problems it has, and a spread of them from the lightest to the heaviest."""
    out = {}
    for b, before in W["up"].items():
        ps = {k: (len(t), p) for t, all_ in W["marks"].items() if b in t and t <= before | {b} for k, p in all_.items()}
        ps = [p for _, (_, p) in sorted(ps.items(), key=lambda x: (x[1][0], x[1][1]["drags"], x[0]))]
        at = range(len(ps)) if len(ps) <= SAMPLES else [round(k * (len(ps) - 1) / (SAMPLES - 1)) for k in range(SAMPLES)]
        out[b] = len(ps), [ps[k] for k in at]
    return out


def main(folder):
    folder = folder.resolve()
    W, names = build(folder), json.loads((folder / "names.json").read_text())
    up, prereqs, problems, level = W["up"], near(W["up"]), pose(W), {}
    for b in sorted(up, key=lambda b: len(up[b])):
        level[b] = 1 + max((level[a] for a in prereqs[b]), default=0)
    ordered = sorted(up, key=lambda b: (level[b], b))
    print(sum(W["count"].values()), "queries answered, all right;", W["rules"], "rules written,", len(W["prog"].rules), "after sharing")
    print(len(up), "skills,", sum(map(len, prereqs.values())), "arrows,", max(level.values()), "levels")
    print("fewest problems:", sorted((n, b) for b, (n, _) in problems.items())[:6])
    print("put first so there is enough to play:", W["added"])
    if set(names) != set(up):
        for b in ordered:
            print(f"{level[b]:3} {b:18} {problems[b][0]:6} {W['also'].get(b, '')} {W['text'][b]}  <- {', '.join(prereqs[b])}")
        sys.exit(f"names.json lacks {sorted(set(up) - set(names))} and names no skill with {sorted(set(names) - set(up))}")
    tasks = W["domain"].TASKS
    does = {b: [t for t in [b.split(".")[0], *W["also"].get(b, [])] if t in tasks] for b in up}
    nodes = [dict(id=b, title=names[b], newUnit=b, composite=bool(up[b]), prereqs=prereqs[b], components=sorted(up[b] | {b}),
                  rule=W["text"][b], level=level[b], tasks=[tasks[t] for t in dict.fromkeys(does[b])], problems=problems[b][0]) for b in ordered]
    dump = lambda path, x: path.write_text(json.dumps(x, indent=1, ensure_ascii=False) + "\n")
    dump(folder.parent / "dag.json", dict(schema="mastery-dag/4", subject=folder.parent.name, build="procedure/decompose.py",
                                          pruned={b: W["text"].get(b, b) for b in W["pruned"]}, nodes=nodes))
    dump(folder / "problems.json", {b: ps for b, (_, ps) in problems.items()})


if __name__ == "__main__":
    main(Path(sys.argv[1]))
