"""Write the worked solution of every collected Book I problem (procedure P step 2).

    python3 content/euclid-book1/procedure/tools/build.py [qid ...]

Reads domain/collect/solve_these.json only (each collected problem's blind id, what it gives and what it asks;
never the sources, procedure/tasks.md job 2). Each problem's solution is written in solutions/<qid>.py, run in
the namespace of tools/solve.py (the step builder and its helpers) with the lemmas of tools/lemmas/. A solution
file defines

    KIND = "<what the problem asks for>"   # solve_these.json's asks_kind: relation, construction, locus, ...
    def solve():
        g = {...}                           # the figure: given points, given lines, given facts, and "goal"
        ...
        return g, [(method, trace), ...]    # one trace per method a careful teacher would show

`g["goal"]` is what the problem asks for, as facts in the step library's terms (productions.py); every goal
fact must be concluded by a step of each trace, and a proof's last step concludes its last goal fact, so a
solution that only states its answer is refused. Every step is checked as it is written (tools/trace.py): its
rule is applied to its inputs and what it states is true in the figure. A step that cites a proposition has
the proposition's proof beneath it (tools/props.py), and one that uses a lemma has the lemma's solution beneath
it (Trace.use).

Writes one bank problem per solved collected problem (bank/<qid>.json) and families.json: one family per form,
the problem's givens and goal with its points lettered canonically, so that problems which differ only in
their lettering and their figure are one form (P "Find skills by solving problems"). A collected problem with
no solution is listed and left out of the bank, so the dag stage refuses until every one is solved.
"""
import collections
import itertools
import json
import os
import pathlib
import re
import sys
import traceback

HERE = pathlib.Path(__file__).resolve().parent
PROC = HERE.parent
SOLUTIONS = PROC / "solutions"
LEMMAS = HERE / "lemmas"
sys.path.insert(0, str(HERE))
import solve  # noqa: E402
from trace import P  # noqa: E402

KINDS = {"relation", "construction", "locus", "value", "position", "count"}


def collected():
    return {x["id"]: x for x in json.loads((PROC / "domain" / "collect" / "solve_these.json").read_text())}


def namespace():
    ns = dict(vars(solve))
    for f in sorted(LEMMAS.glob("*.py")):
        exec(compile(f.read_text(), str(f), "exec"), ns)
    return ns


# ---------------------------------------------------------------- canonical lettering

TERM = re.compile(r"^([sSatqnrcu]):(.+)$")


def _term(kind, s, mp):
    L = [mp.get(c, c) for c in s]
    if kind in ("s", "S", "t"):
        return f"{kind}:" + "".join(sorted(L))
    if kind == "a":
        return P.ang(L[0], L[1], L[2])
    if kind == "q":
        return P.quad(*L)
    if kind == "n":
        return P.gnomon(*L)
    if kind == "r":
        return P.rect(*L)
    return f"{kind}:" + "".join(L)


def relabel(v, mp):
    """A statement with its points renamed by mp, each term written again by its own rule."""
    if isinstance(v, str):
        m = TERM.match(v)
        if m:
            return _term(m.group(1), m.group(2), mp)
        if v and all(c in mp for c in v):
            return "".join(mp[c] for c in v)
        return v
    if isinstance(v, dict):
        out = {k: relabel(x, mp) for k, x in v.items()}
        if isinstance(out.get("seg"), str):
            out["seg"] = "".join(sorted(out["seg"]))
        return out
    if isinstance(v, list):
        out = [relabel(x, mp) for x in v]
        if out and out[0] == "=" and len(out) == 3:
            return P.eq(out[1], out[2])
        if out and out[0] == ">" and len(out) == 3:
            return P.gt(out[1], out[2])
        if out and out[0] == "line" and len(out) == 2 and isinstance(out[1], str):
            return ["line", min(out[1], out[1][::-1])]
        if out and out[0] == "par" and len(out) == 3:
            return ["par", *sorted("".join(sorted(x)) for x in out[1:])]
        return out
    return v


def statement(g):
    """What a problem gives and asks, place-free: its given points, the straight lines and circles it gives,
    the facts it states (by kind), and the goal. Coordinates never enter."""
    pts = sorted(k for k, v in g.items() if P.is_point(v))
    objs, facts = [], []
    for k, v in g.items():
        if k == "goal" or P.is_point(v):
            continue
        if isinstance(v, dict) and any(x in v for x in ("seg", "ray", "circle")):
            objs.append({x: v[x] for x in ("seg", "ray", "circle") if x in v})
        elif P.facts_of(v):
            facts += P.facts_of(v)
        else:
            objs.append(v)
    goal = g.get("goal")
    goal = P.facts_of(goal) if goal is not None else []
    return pts, objs, facts, goal


def _write(path, text):
    """Write a file whole: builds run side by side, and one must never read another's half-written file."""
    tmp = path.with_name(f".{path.name}.{os.getpid()}")
    tmp.write_text(text)
    os.replace(tmp, path)


def canonical(kind, g):
    """The form of a problem: its statement under the lettering that writes it least, so two problems that
    differ only in their letters get one form. Letters are tried in the classes their uses tell apart."""
    pts, objs, facts, goal = statement(g)
    # the points a statement names: its given points and every letter of its terms and point names; a fact's
    # kind (the first word of a fact), a term's kind ("S" of "S:AB") and "R" (the right angle) are no points
    named = set(pts)

    def walk(v, first=False):
        if isinstance(v, str):
            if first:
                return
            m = TERM.match(v)
            named.update(c for c in (m.group(2) if m else v) if c != "R")
        elif isinstance(v, dict):
            for x in v.values():
                walk(x)
        elif isinstance(v, list):
            for k, x in enumerate(v):
                walk(x, first=(k == 0 and isinstance(x, str) and x.islower() and len(x) > 1 or x in ("=", ">")))
    walk([objs, facts, goal])
    letters = sorted(named)

    def text(mp):
        return json.dumps([kind, sorted(json.dumps(relabel(o, mp), sort_keys=True) for o in objs),
                           sorted(json.dumps(relabel(f, mp)) for f in facts),
                           [relabel(f, mp) for f in goal], len(pts)], sort_keys=True)
    # a letter's uses: how often it is in each kind of term, in the facts and in the goal
    def sig(c):
        cnt = collections.Counter()
        for where, xs in (("o", objs), ("f", facts), ("g", goal)):
            for s in re.findall(r'"([^"]*)"', json.dumps(xs)):
                m = TERM.match(s)
                body, k = (m.group(2), m.group(1)) if m else (s, "x")
                if c in body:
                    cnt[where + k] += 1
        return tuple(sorted(cnt.items()))
    classes = collections.defaultdict(list)
    for c in letters:
        classes[sig(c)].append(c)
    order = sorted(classes)
    names_ = [chr(ord("A") + i) if i < 17 else chr(ord("A") + i + 1) for i in range(len(letters))]   # no R
    names_ = [n if n != "R" else "Z" for n in names_]
    groups = [classes[k] for k in order]
    total = 1
    for gp in groups:
        for i in range(2, len(gp) + 1):
            total *= i
    best = None
    perms = itertools.product(*[itertools.permutations(gp) for gp in groups]) if total <= 40320 else \
        [tuple(tuple(gp) for gp in groups)]
    for choice in perms:
        seq = [c for gp in choice for c in gp]
        mp = dict(zip(seq, names_))
        s = text(mp)
        if best is None or s < best[0]:
            best = (s, mp)
    return best


# ---------------------------------------------------------------- one problem

def concluded(steps):
    """Every fact a step of the trace concludes, at any depth."""
    out = []
    for s in steps:
        out += [json.dumps(f) for f in P.facts_of(s.get("result"))]
        if P.is_point(s.get("result")):
            out.append(json.dumps(["point", s["result"]["pt"]]))
        out += concluded(s.get("expansion") or []) if s.get("kind") != "suppose" else []
    return out


def check_solution(q, kind, g, traces):
    errs = []
    if kind != q["asks_kind"]:
        errs.append(f"KIND {kind!r} is not the problem's asks_kind {q['asks_kind']!r}")
    if not traces:
        errs.append("no trace")
    if g.get("goal") is None or not P.facts_of(g["goal"]):
        errs.append("no goal: g['goal'] states what the problem asks for")
    for m, t in traces:
        goal = _goal(g, t)
        have = set(concluded(t.steps))
        miss = [f for f in goal if json.dumps(f) not in have]
        if miss:
            errs.append(f"{m}: the goal {miss} is concluded by no step")
        # a proof ends where it concludes what was asked: its last step, or the last proposition or lemma it
        # uses as a whole, concludes the last goal fact
        last = t.steps[-1] if t.steps else None
        tail = [last] if last and not last.get("in") else \
            [s for s in t.steps if last and s.get("in") and s["in"][0] == last["in"][0]]
        if kind == "relation" and goal and json.dumps(goal[-1]) not in concluded(tail):
            errs.append(f"{m}: the last step does not conclude the goal {goal[-1]}")
    return errs


def _goal(g, t):
    """What a trace must conclude: the problem's goal, or, where the problem states several hypotheses (a
    converse, alternatives, cases it asks to classify), the goal of the one this trace is given (`t.goal`)."""
    goal = getattr(t, "goal", None)
    return P.facts_of(goal if goal is not None else g.get("goal")) if (goal is not None or g.get("goal")) else []


def _own_givens(g, t):
    """A trace's givens where they are not the problem's first hypotheses, else None."""
    mine = {k: v for k, v in t.givens.items() if k != "goal"}
    first = {k: v for k, v in g.items() if k != "goal"}
    return None if json.dumps(mine, sort_keys=True) == json.dumps(first, sort_keys=True) else mine


def write(qid, q, ns):
    path = SOLUTIONS / f"{qid}.py"
    loc = dict(ns)
    exec(compile(path.read_text(), str(path), "exec"), loc)
    kind = loc.get("KIND")
    g, traces = loc["solve"]()
    errs = check_solution(q, kind, g, traces)
    if errs:
        raise ValueError("; ".join(errs))
    for m, t in traces:
        # a proof beneath a citation is checked where it is written (tools/props.py); here the solution's own
        # steps: a straight line it produces and never uses beyond its end
        own = {s["id"] for s in t.steps if not s.get("in")}
        dead = [d for d in t.dead_produces() if d in own]
        if dead:
            raise ValueError(f"{m}: steps {dead} produce a line no later step uses beyond its end")
    form_text, mp = canonical(kind, g)
    givens = {k: v for k, v in g.items() if k != "goal"}
    bank = {"id": qid, "family": None, "givens": givens, "goal": P.facts_of(g["goal"]),
            "traces": [{"method": m, "steps": t.steps, "calls": t.calls, "taken": []} |
                       ({"givens": _own_givens(g, t), "goal": _goal(g, t)} if _own_givens(g, t) is not None else {})
                       for m, t in traces]}
    return form_text, mp, bank


def main(ids=None):
    qs = collected()
    ns = namespace()
    SOLUTIONS.mkdir(exist_ok=True)
    have = sorted(p.stem for p in SOLUTIONS.glob("q*.py"))
    stray = [i for i in have if i not in qs]
    if stray:
        raise SystemExit(f"solutions for no collected problem: {stray}")
    todo = [i for i in have if not ids or i in ids]
    out = PROC / "bank"
    out.mkdir(exist_ok=True)
    fam_path = PROC / "families.json"
    failed = {}
    for qid in todo:
        try:
            form_text, mp, bank = write(qid, qs[qid], ns)
        except Exception as e:  # a solution that fails its checks is reported, never stored
            failed[qid] = f"{type(e).__name__}: {e}"
            if "-v" in sys.argv:
                traceback.print_exc()
            continue
        form = json.loads(form_text)
        fid = "f" + __import__("hashlib").sha256(form_text.encode()).hexdigest()[:10]
        bank["form"] = {"id": fid, "checker": form[0], "givens": [f"pt{i}" for i in range(form[4])],
                        "hyp": {"objects": [json.loads(x) for x in form[1]], "facts": [json.loads(x) for x in form[2]]},
                        "notation": None, "goal": form[3]}
        bank["family"] = fid
        bank["lettering"] = mp
        _write(out / f"{qid}.json", json.dumps(bank, ensure_ascii=False) + "\n")
    if not ids:
        # the bank holds exactly the solved collected problems
        keep = {f"{i}.json" for i in todo if i not in failed}
        for p in out.glob("*.json"):
            if p.name not in keep:
                p.unlink()
    # one family per form among the solved problems, read back from the bank so a partial build keeps the rest
    fams = {}
    for p in out.glob("*.json"):
        f = json.loads(p.read_text()).get("form")
        if f:
            fams[f["id"]] = f
    _write(fam_path, json.dumps(sorted(fams.values(), key=lambda f: f["id"]), indent=1, ensure_ascii=False) + "\n")
    solved = len(todo) - len(failed)
    print(f"build: {solved} solved, {len(failed)} refused, {len(qs) - len(have)} of {len(qs)} collected problems have no solution yet")
    for qid, e in sorted(failed.items()):
        print(f"  refused {qid}: {e[:300]}")
    return failed


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    sys.exit(1 if main(args or None) else 0)
