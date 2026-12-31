"""Compile a subject's CHR program into its skill DAG (P). The problems a player gets are made separately, not from here.

    python3 procedure/decompose.py content/<subject>/methods

The folder holds program.chr (the program, in the one dialect of procedure/chr/language.py), problems.py (queries with
known answers, the tasks' names and what to prune) and names.json (each skill's name). Writes content/<subject>/dag.json,
the skill graph.

1. run      answer queries with the program as written and as decomposed; a wrong answer stops the build. Some are drawn at
            random. The others are worked out from the program (chr/cover.py): for every way that one piece could use
            another, an input that shows it, or that there is none
2. unfold   replace every mark that only names a group of steps by the steps (chr/share.py)
3. share    give a name again to steps that occur together, where that leaves less to learn (chr/share.py)
4. split    a piece is one rule, or one direction of one fact table. The facts are cards, not skills
5. prune    drop what problems.py prunes with a reason, rules that write only constants or use only what is pruned, and
            queries that are nothing but one skill, which give that skill their name
6. order    A comes before B when everything that can need B can also need A
"""
import ast
import importlib.util
import itertools
import json
import multiprocessing
import os
import random
import re
import sys
from collections import Counter, defaultdict
from dataclasses import replace
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parent))
from chr.cover import Tracing, Uses, filled, inputs, ways          # noqa: E402
from chr.language import Var, names, parse, put, show            # noqa: E402
from chr.run import Board, find_square_args          # noqa: E402
from chr.share import share, unfold                  # noqa: E402

CHECKED = 300         # inputs drawn at random for each task: they show most uses at once, and test the answers
LIMIT = 60            # ways tried from one start before its other inputs are all tried one by one, if there are
SMALL = 10000         # no more than this many. If there are, it goes on to ten times LIMIT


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

def study(b, ids, queries, worked={}):
    """Answer every query. Returns what every use of every piece took. `worked`: (a fact's id, what it was given) -> the
    pieces that working it out takes, which are written with ~ in front."""
    pieces = b.pieces
    uses = set()
    for task, start, squares, check in queries:
        b.run(start, squares)
        wrong = check(b)
        assert wrong is None, f"wrong answer: {wrong}"
        # each use of a rule, and the marks it wrote; each mark that a fact filled in
        use, fills = defaultdict(set), {}
        for parents, n, child in b.links:
            p = pieces[n]
            if p[0] == "fact":
                f, m = fact_id(p[1], p[2]), parents[0]
                fills[m] = {f} | worked.get((f, tuple(b.known(b.marks[m][1][i]) for i in p[2])), frozenset())
            elif child is not None:
                use[parents, p[1]].add(child)
            else:
                use[parents, p[1]]
        of = defaultdict(list)
        for (parents, n), kids in use.items():
            if parents:                        # the work is the first mark's; the others are what it is done with
                of[parents[0]].append((ids[n], kids))
        took = [frozenset()] * len(b.marks)
        for m in reversed(range(len(b.marks))):
            took[m] = frozenset(fills.get(m, ())).union(*({n}.union(*(took[k] for k in kids)) for n, kids in of[m]))
        uses |= {(n, frozenset([n])) for t in fills.values() for n in t if n[0] != "~"}
        uses |= {(ids[n], frozenset([ids[n]]).union(*(took[k] for k in kids))) for (_, n), kids in use.items()}
    return uses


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


def prune(uses, known):
    return {(b, t - known) for b, t in uses if b not in known}


# the inputs -----------------------------------------------------------------------

def queries(k):
    """Part k of the queries that are drawn at random.

    domain.starts() yields (task, marks, squares, takes, check): the marks a query starts with, the squares it gives as
    (square, sign) or (square, Free(signs)), the conditions the inputs satisfy (chr/cover.py, inputs), and a function that
    returns None if a finished board holds the right answer. The check is called after starts() has moved on, so it can't
    read a variable of the loop that made it. No start may list an input that the program isn't meant to take.
    """
    starts = SHARED.starts
    each = Counter(s[0] for s in starts)
    task, marks, squares, takes, check = starts[k]
    d, all_ = inputs(squares, takes)
    assert all_ is not False, f"no input fits {task} {marks} {squares}"
    for x in d.sample(all_, random.Random(k), -(-CHECKED // each[task])):
        yield task, marks, filled(squares, x), check


def answer(q, uses, count, as_written=True):
    """Answer a query with the program as the author wrote it, and as decomposed."""
    task, start, squares, check = q
    if as_written:
        wrong = check(SHARED.board.run(start, squares))
        assert wrong is None, f"wrong answer: {wrong}"
    count[task] += 1
    new = study(SHARED.pieces, SHARED.ids, [q], SHARED.worked)
    uses |= new
    return new


def draw(part):
    count, uses = Counter(), set()
    for q in queries(part):
        answer(q, uses, count)
    return count, uses, set(), []


def search(part):
    """The inputs of one start that show uses nobody has seen yet, or that none does."""
    task, marks, squares, takes, check = SHARED.starts[part]
    count, uses = Counter(), set()
    left = SHARED.left                        # this process's own copy, which keeps what earlier parts showed
    d, all_ = inputs(squares, takes)
    for x in ways(SHARED.tracing, marks, squares, d, all_, left, LIMIT, SMALL):
        left.saw(shown(answer((task, marks, filled(squares, x), check), uses, count)))
    rest, left.rest = left.rest, []
    return count, uses, left.undecided, [(part, could, xs[k:k + 100]) for could, xs in rest for k in range(0, len(xs), 100)]


def each(job):
    """Inputs tried one by one, as long as there is something they could show that nobody has seen."""
    part, could, xs = job
    task, marks, squares, takes, check = SHARED.starts[part]
    count, uses, left = Counter(), set(), SHARED.left
    for x in xs:
        if could & (left.open | left.free):
            left.saw(shown(answer((task, marks, filled(squares, x), check), uses, count, as_written=False)))
    return count, uses, set(), []


def answer_all(source, prog, domain):
    """Returns how many queries of each task were answered, the uses they showed, and the uses that are still undecided.
    The parts are independent of each other, so each core takes the next one that is left."""
    global SHARED
    cores = os.cpu_count()
    starts = list(domain.starts())
    SHARED = SimpleNamespace(domain=domain, starts=starts, ids=rule_ids(prog), parts=len(starts))
    find_square_args(source)
    SHARED.board = Board(source)
    find_square_args(prog)
    SHARED.pieces, SHARED.tracing, SHARED.left = Board(prog), Tracing(prog), Uses(prog, SHARED.ids, [(s[1], s[2]) for s in starts])
    SHARED.worked = work_out(SHARED.pieces, SHARED.ids, prog, getattr(domain, "WORKED", {}))
    count, uses, undecided, rest = Counter(), set(), set(), []
    for job in draw, search, each:
        with multiprocessing.get_context("fork").Pool(cores) as pool:     # fork: the checks can't be sent
            for c, u, x, more in pool.imap_unordered(job, rest if job is each else range(SHARED.parts), 1):
                count += c
                uses |= u
                undecided |= x
                rest += more
        SHARED.left.saw(shown(uses))
    return count, uses, undecided & (SHARED.left.open | SHARED.left.free)


def work_out(b, ids, prog, worked):
    """What working out each fact takes, for study: the task that does it, on each of its facts. `worked`: fact id -> task."""
    out, todo = {}, dict(worked)
    below = {f: {task} for f, task in worked.items()}
    for f, seen in below.items():
        while more := {i.rel for r in prog.rules if r.head[0].rel in seen for i in r.body} - seen:
            seen |= more
    while todo:
        # a fact whose work looks up another comes after it
        f = next((f for f in todo if not any(g != f and g.split(":")[0] in below[f] for g in todo)), None)
        assert f, f"these facts are worked out from each other: {sorted(todo)}"
        task, (name, by) = todo.pop(f), f.split(":")
        squares = [(("fact", k), 0) for k in range(len(prog.facts[name][0]))]
        for given in {tuple(row["abcdefgh".index(x)] for x in by) for row in prog.facts[name]}:
            uses = study(b, ids, [(None, [(task, tuple(squares))], list(zip(squares, given)), lambda b: None)], out)
            out[f, given] = frozenset("~" + a.lstrip("~") for _, t in uses for a in t if a not in worked)
    return out


def shown(uses):
    """The uses as the rules alone allow them."""
    return {(b, frozenset(a for a in t if a[0] != "~")) for b, t in uses}


# the names of shared steps --------------------------------------------------------

def keep_names(prog, before):
    """Give each group of shared steps the name that the same group has in the DAG built before this one, so that a change
    elsewhere in the program doesn't rename skills that stayed as they were. `before`: the rules' text in that DAG. Two
    groups are the same if they do the same steps, however their variables are called."""
    def shape(g, groups):
        return tuple(sorted(repr(shape(x, groups)) if x in groups else x for x in groups[g]))
    is_group = re.compile(r"group\d+$").match
    new = {r.head[0].rel: [f"= {i.args[1]!r}" if i.rel == "=" else i.rel for i in r.body] for r in prog.rules if is_group(r.head[0].rel)}
    old = {}
    for text in before:
        m = re.match(r"(group\d+)\(.*? <=> (.*)$", text)
        if m:
            old[m[1]] = [f"= {ast.literal_eval(x[1])!r}" if x[1] else x[2] for x in re.finditer(r"(?:\] = |\b\w+(?:~\d+)? = )('[^']*'|-?\d+)|(\w+)\(", m[2])]
    by = defaultdict(lambda: ([], []))
    for k, groups in enumerate((old, new)):
        for g in groups:
            by[shape(g, groups)][k].append(g)
    name = {b[0]: a[0] for a, b in by.values() if len(a) == len(b) == 1}
    fresh = itertools.count(max((int(g[5:]) for g in (*old, *new)), default=-1) + 1)
    for g in new:
        if g not in name:
            name[g] = g if g not in old and g not in name.values() else f"group{next(fresh)}"
    def put_name(i):
        return replace(i, rel=name.get(i.rel, i.rel))
    return replace(prog, rules=[replace(r, head=[*map(put_name, r.head)], body=[*map(put_name, r.body)]) for r in prog.rules])


# the whole ------------------------------------------------------------------------

def build(folder):
    spec = importlib.util.spec_from_file_location("problems", folder / "problems.py")
    domain = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(domain)
    source = parse((folder / "program.chr").read_text())
    assert set(source.asks) == set(domain.TASKS), "the queries and the tasks' names differ"
    prog, last = share(unfold(source)), folder.parent / "dag.json"
    if last.exists():
        was = json.loads(last.read_text())
        prog = keep_names(prog, [*was["pruned"].values(), *(n["rule"] for n in was["nodes"])])
    count, uses, undecided = answer_all(source, prog, domain)
    assert set(count) == set(domain.TASKS), f"no problems for {set(domain.TASKS) - set(count)}"
    ids = rule_ids(prog)
    rule = {}
    for n, x in zip(ids, prog.rules):
        rule.setdefault(n, []).append(x)
    unused = set(ids) - {u for u, _ in uses}
    assert not unused, f"no input ever uses {unused}"
    of = lambda rel: {n for n in rule if n.split(".")[0] == rel}
    known = {u for u, _ in uses if u in domain.PRUNE or u.split(":")[0].split(".")[0] in domain.PRUNE}
    keep = getattr(domain, "KEEP", ())
    # A fact that the program can also work out stands for the skills that do it, and is none itself.
    worked = {f: set() for f in getattr(domain, "WORKED", {})}
    for (f, _), t in SHARED.worked.items():
        worked[f] |= {a[1:] for a in t}
    # Whatever looks such a fact up needs the whole of working them out. Within that work, each use needs what that one fact takes.
    inner = set().union(*worked.values())
    uses = {(b, frozenset(a.lstrip("~") for a in t).union(*(worked[f] for f in worked if f in t and b not in inner)) - set(worked))
            for b, t in uses if b not in worked}
    looked = {u.split(":")[0] for u in worked}
    while True:
        done = {x for x in {n.split(".")[0] for n in rule} if of(x) <= known} | {"=", "entry"}
        done |= {f for f in prog.facts if {u for u, _ in uses if u.split(":")[0] == f} <= known} - looked
        more = {n for n, rs in rule.items() if n not in known and n not in keep and all(i.rel in done for x in rs for i in x.body)}
        more = {n for n in more if n.split(".")[0] not in domain.TASKS or of(n.split(".")[0]) - known - more}   # a task stays
        if not more:
            break
        known |= more
    uses = prune(uses, known)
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
        uses = prune(uses, {one})
    for b, later in getattr(domain, "LATER", {}).items():             # a skill that would have too few problems waits
        first[b] |= set(later)
    up = close(first)
    # A fact is a card and no skill. It belongs with the skills that work it out, or else with the first ones that use it.
    prereqs, cards = near(up), []
    for u in sorted({f for f in up if ":" in f} | {f for f in worked if f in getattr(domain, "CARDS", {})}):
        f, given = u.split(":")
        given = ["abcdefgh".index(x) for x in given]
        does = worked.get(u, set()) & set(up)
        home = {b for b in does if not any(b in up[c] for c in does)} or {b for b in up if u in prereqs[b]}
        wanted = getattr(domain, "CARDS", {}).get(u, lambda *row: True)
        for row in dict.fromkeys(map(tuple, prog.facts[f])):
            if wanted(*row):
                cards.append(dict(id=f"{f}:{','.join(str(row[i]) for i in given)}", fact=f, given=[row[i] for i in given],
                                  answer=[x for i, x in enumerate(row) if i not in given], skills=sorted(home), worked=bool(does)))
    up = {b: {a for a in t if ":" not in a} for b, t in up.items() if ":" not in b}
    text = {n: show(rs[0]) if len(rs) == 1 else " or ".join(", ".join(map(show, x.head + x.guard)) for x in rs)
            + (" <=> " if rs[0].drop else " ==> ") + ", ".join(map(show, rs[0].body)) for n, rs in rule.items()}
    for u, _ in uses:
        if ":" in u:
            f, given = u.split(":")
            args = "abcdefgh"[:len(prog.facts[f][0])]
            text[u] = f"{f}({', '.join(args)}), to find {', '.join(x for x in args if x not in given)}"
    return dict(cards=cards, domain=domain, prog=prog, up=up, both=both, also=also, count=count, text=text, undecided=undecided,
                pruned=sorted(known), rules=len(source.rules))


def main(folder):
    folder = folder.resolve()
    W, names = build(folder), json.loads((folder / "names.json").read_text())
    up, prereqs, level = W["up"], near(W["up"]), {}
    for b in sorted(up, key=lambda b: len(up[b])):
        level[b] = 1 + max((level[a] for a in prereqs[b]), default=0)
    ordered = sorted(up, key=lambda b: (level[b], b))
    print(sum(W["count"].values()), "queries answered, all right;", W["rules"], "rules written,", len(W["prog"].rules), "after sharing")
    print(len(up), "skills,", sum(map(len, prereqs.values())), "arrows,", max(level.values()), "levels")
    if W["undecided"]:
        print("no input shows these uses, and the search stopped before it could rule them out:",
              ", ".join(sorted(f"{b} using {a}" for b, a in W["undecided"])))
    if set(names) != set(up):
        for b in ordered:
            print(f"{level[b]:3} {b:18} {W['also'].get(b, '')} {W['text'][b]}  <- {', '.join(prereqs[b])}")
        sys.exit(f"names.json lacks {sorted(set(up) - set(names))} and names no skill with {sorted(set(names) - set(up))}")
    tasks = W["domain"].TASKS
    does = {b: [t for t in [b.split(".")[0], *W["also"].get(b, [])] if t in tasks] for b in up}
    nodes = [dict(id=b, title=names[b], newUnit=b, composite=bool(up[b]), prereqs=prereqs[b], components=sorted(up[b] | {b}),
                  rule=W["text"][b], level=level[b], tasks=[tasks[t] for t in dict.fromkeys(does[b])]) for b in ordered]
    dump = lambda path, x: path.write_text(json.dumps(x, indent=1, ensure_ascii=False) + "\n")
    cards = [dict(c, skills=[b for b in ordered if b in c["skills"]]) for c in W["cards"]]
    dump(folder.parent / "dag.json", dict(schema="mastery-dag/4", subject=folder.parent.name, build="procedure/decompose.py",
                                          pruned={b: W["text"].get(b, b) for b in W["pruned"]}, nodes=nodes, cards=cards))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
