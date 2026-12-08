"""The skill graph from the stored worked solutions (P "The procedure", steps 3 and 4).

Shared by every subject; each subject's `dag` stage runs it from its procedure folder:
    python3 ../../../procedure/dag.py ../../<subject>
It calls guard.require_procedure_p first, then reads the skill side only:
  content/<subject>/procedure/bank/                 every collected problem's stored worked solutions, and the
                                                    problems written to pose one skill (written anchors)
  content/<subject>/procedure/domain/statements.json the collected problems (step 1), where the subject has it
  content/<subject>/procedure/split.json            the skills (construct.split: one per rule, choices included)
  content/<subject>/procedure/productions.py        the step library: the base and each rule's role
and writes content/<subject>/dag.json in schema mastery-dag/1.

Step 3: every step type a stored worked solution's lines give (construct.line_units), outside the base, is a
skill: a choice is named by what is decided and the option picked, a line that picks a rival result and uses it
is that one step, and finding the pieces a step uses (a where-to-apply) is a step of its own. A step type only one
collected problem uses and the subject leaves out as that problem's quirk (ONE_PROBLEM) is no skill, and its
lines count for nothing. Two rules are one skill only where split.json
merges them, which construct.split allows only with a certificate that no problem could need one without the
other. Every rule of every solution counts: a problem solved in several ways contributes every way, and no
skill is dropped because another solves the same problems (P "Which skills are included").

Step 4: A comes before B when every use of B in the solutions involves A. A use of B is a step applying B (or
making a choice of B) in a worked solution of a collected problem. What it involves is followed back through
the steps whose products it reads and the steps it waits on, as far as the givens, taking each such step's
skill and the choices recorded on it; a where-to-apply choice also involves the step it is made for. Problems written to pose
one skill are not collected problems and give no uses: they present a skill, and the graph is independent of
how a skill is presented. Edges are drawn only once every collected problem has a stored solution, cycles are
refused, and the published prerequisites are the transitive reduction.

A skill's written problem (its anchor) is searched for a route that passes without the skill, under what a
player holds when it is posed: the skill's ancestors (procedure/routes.py). The skill is certified only when
every such search finds none.

Every refusal is collected and reported together; nothing is written on a refusal.
"""
import graphlib, json, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import construct  # noqa: E402

SCHEMA = "mastery-dag/1"


class DagError(Exception):
    pass


def route_of(method):
    """[(sig, step type or None, kind, [sigs it reads or waits on])] in trace order, one row per step type a line
    gives (construct.line_units): its own step first, then its where-to-apply choices on the same inputs. A line
    that gives none (a base step) is one row with None."""
    out = []
    for s in method["steps"]:
        deps = list(dict.fromkeys(list(s.get("deps") or []) + list(s.get("after") or [])))
        units = s.get("units") or []
        own = [u for u in units if not u.startswith("aux:")]
        aux = [u for u in units if u.startswith("aux:")]
        out.append((s["sig"], own[0] if own else None, s.get("kind", "op"), deps))
        for j, u in enumerate(own[1:]):
            out.append((s["sig"] + f"#also{j}", u, s.get("kind", "op"), deps))
        for j, u in enumerate(aux):
            out.append((s["sig"] + (f"#aux{j}" if j else "#aux"), u, "aux", deps))
    return out


# ---------------------------------------------------------------- the stored worked solutions

def _canon(v):
    return json.dumps(v, separators=(",", ":"), ensure_ascii=False)


def method_of(problem, trace, P):
    """One stored trace as a route: each step's sig names its rule, its inputs (givens, or earlier steps'
    products by their sigs) and its result; deps are the steps whose products it reads, after the steps it
    waits on; its units are the step types it gives (construct.line_units). A supposition's argument is walked in
    its own scope, its arg:k and fig:name inputs carried in."""
    import hashlib
    out, count, nfig = [], {}, [0]

    def sig_for(rule, ins, result):
        b = f"{rule}({','.join(ins)})={result}"
        n = count.get(b, 0) + 1
        count[b] = n
        return f"{rule}|{hashlib.sha1(b.encode()).hexdigest()[:16]}" + (f"@{n}" if n > 1 else "")

    def walk(steps, scope, args, fig):
        sig_of = {}
        for st in steps:
            kind = st.get("kind", "op")
            ins, deps = [], []
            for ref in st.get("inputs") or []:
                base, _, comp = str(ref).partition("#")
                kref, _, name = base.partition(":")
                if kref == "given":
                    c = f"given:{name}"
                elif kref == "read":
                    c = f"given:{name.split(':', 1)[-1]}"
                elif kref == "step":
                    if name not in sig_of:
                        raise DagError([f"{problem['id']}: input {ref} is not an earlier step"])
                    c = f"product:{sig_of[name]}"
                elif kref == "arg" and scope and name.isdigit() and int(name) < len(args):
                    c = args[int(name)]
                elif kref == "fig" and fig is not None:
                    c = f"fig{fig}:{name}"
                elif kref == "place" and name.isdigit():
                    c = f"place:{name}"        # a column heading of a displayed layout (check.py)
                else:
                    raise DagError([f"{problem['id']}: input {ref} cannot be wired"])
                src = c[8:].split("#")[0] if c.startswith("product:") else (scope if c.startswith("fig") else None)
                if src is not None and src not in deps:
                    deps.append(src)
                ins.append(c if not comp else f"{c}#{comp}")
            after = []
            for ref in st.get("after") or []:
                a = sig_of.get(str(ref).replace("step:", ""))
                if a is None:
                    raise DagError([f"{problem['id']}: after {ref} is not an earlier step"])
                if a not in deps and a not in after:
                    after.append(a)
            if scope and not deps and scope not in after:
                after.append(scope)
            if kind == "suppose":
                sig = sig_for(st["rule"], ins, _canon(st.get("supposed")))
                out.append({"sig": sig, "rule": st["rule"], "kind": kind, "inputs": ins, "deps": deps, "after": after,
                            "units": [] if st["rule"] in P.BASE else ["suppose"]})
                nfig[0] += 1
                walk(st.get("expansion") or [], sig, [f"product:{sig}"] + ins, nfig[0])
            else:
                sig = sig_for(st["rule"], ins, _canon(st.get("result")))
                out.append({"sig": sig, "rule": st["rule"], "kind": kind, "inputs": ins, "deps": deps, "after": after,
                            "units": construct.line_units(st, P)})
            sig_of[st["id"]] = sig

    walk(trace["steps"], "", [], None)
    return {"method": trace.get("method"), "steps": out}


def traced_problems(trace_dir, P):
    """{problem id: {"family", "methods"}} for every problem in the bank: each collected problem's stored worked
    solutions, every one of its methods, and each written anchor's."""
    items = {}
    for f in sorted(pathlib.Path(trace_dir).glob("*.json")):
        q = json.loads(f.read_text())
        items[q["id"]] = {"family": q["family"], "methods": [method_of(q, t, P) for t in q["traces"]],
                          **({"anchor": q["written_anchor"]} if q.get("written_anchor") else {}),
                          **({"extends": True} if q.get("extends") else {})}
    return {"items": items}



# ---------------------------------------------------------------- step 4: uses and what each involves

def uses(items, aof, skip=frozenset()):
    """Every use of a skill in the stored worked solutions of the collected problems (written anchors left out),
    as (problem id, family, skill, the skills it involves, the skills of the steps it reads directly, kind). A
    base line, and a step type in `skip` (left out as one problem's quirk), is no use and involves nothing; the
    problem's other steps still count."""
    base = {None, *skip}
    out = []
    for i in sorted(items):
        it = items[i]
        if it.get("anchor"):
            continue
        for m in it.get("methods") or []:
            rt = route_of(m)
            deps_of, rule_of, units_at = {}, {}, {}
            for sig, r, kind, deps in rt:
                deps_of[sig], rule_of[sig] = deps, r
                if r not in base:
                    units_at.setdefault(sig.split("#")[0], set()).add(aof[r])
            cone = {}

            def back(sig):
                if sig not in cone:
                    cone[sig] = set()
                    acc = set()
                    for d in deps_of.get(sig, []):
                        acc |= units_at.get(d, set()) | back(d)
                    cone[sig] = acc
                return cone[sig]
            for sig, r, kind, deps in rt:
                if r in base:
                    continue
                own = sig.split("#")[0]
                acc = set(back(own))
                if kind == "aux" and rule_of.get(own) not in base:
                    acc.add(aof[rule_of[own]])          # a where-to-apply choice involves the step it is made for
                a = aof[r]
                acc.discard(a)
                read = set().union(*[units_at.get(d, set()) for d in deps]) - {a}
                out.append((i, it["family"], a, frozenset(acc), frozenset(read), kind))
    return out


# ---------------------------------------------------------------- the graph

def _sccs(pred):
    """Strongly connected components of {v: set of predecessors} (Tarjan, iterative)."""
    index, low, on, stack, out, n = {}, {}, set(), [], [], [0]
    for root in sorted(pred):
        if root in index:
            continue
        work = [(root, iter(sorted(pred[root])))]
        index[root] = low[root] = n[0]; n[0] += 1; stack.append(root); on.add(root)
        while work:
            v, it = work[-1]
            w = next(it, None)
            if w is None:
                work.pop()
                if work:
                    low[work[-1][0]] = min(low[work[-1][0]], low[v])
                if low[v] == index[v]:
                    comp = set()
                    while True:
                        x = stack.pop(); on.discard(x); comp.add(x)
                        if x == v:
                            break
                    out.append(comp)
            elif w not in index:
                index[w] = low[w] = n[0]; n[0] += 1; stack.append(w); on.add(w)
                work.append((w, iter(sorted(pred.get(w, ())))))
            elif w in on:
                low[v] = min(low[v], index[w])
    return out


def _where_title(v, names):
    """A where-step's title in words (note 151 §4). A choice a taught method's text makes (`aux:<method>:<inputs
    as written>`) is named by the method and, in names.json `methods`, the words for that choice, which the
    subject writes for every choice in its bag; a choice no method makes (`aux:<operation>`) by the operation
    (names.json `ops`, an operation called in whatever form the values give it, else the step's own name)."""
    rest = v.split(":", 1)[1]
    head, sep, said = rest.partition(":")
    methods = names.get("methods") or {}
    if sep and head in methods:
        phrase = (methods[head].get("choices") or {}).get(said)
        if phrase is None:
            raise DagError([f"names.json: methods.{head}.choices has no words for the choice {said!r} ({v})"])
        return f"{methods[head]['title']}: {phrase}"
    return f"{(names.get('ops') or {}).get(rest) or names.get('types', {}).get(rest, rest)}: what to use"



def _title(v, names):
    """A step type's name in words: its own, or for a choice its decision's name and the option picked."""
    types = names.get("types", {})
    if v in types or "=" not in v:
        return types.get(v)
    rule, _, option = v.partition("=")
    return f"{types[rule]}: {option}" if rule in types else None


def build(items_record, split_record, P, subject="?", names=None, separate=None, collected=None):
    """The DAG dict, or DagError listing every refusal.

    `collected` is the set of collected problems' ids (step 1); each must have a stored worked solution before any
    edge is drawn. None takes the bank's problems other than the written anchors as the collection.
    `separate` is the route search (procedure/routes.py): separate(jobs) -> {(skill, item): result}, each job
    (skill, its written problem, the skill's unit, the units a player holds when it is posed). Without it every
    skill is provisional. Its results are returned under "_routes"."""
    names = names or {}
    base = set(P.BASE)
    aof = construct.atom_of(split_record)
    atoms_steps = {a: blk["steps"] for a, blk in split_record["atoms"].items()}
    items = items_record["items"]
    errs = []
    gone = construct.left_out(P)
    for i, it in sorted(items.items()):
        for m in it.get("methods") or []:
            for _, r, _, _ in route_of(m):
                if r is not None and r not in gone and r not in aof:
                    errs.append(f"{i}: step type {r} is neither base nor a skill of the split (step 3)")
    solved = {i for i, it in items.items() if it.get("methods") and not it.get("anchor")}
    if collected is not None:
        missing = sorted(set(collected) - solved)
        if missing:
            errs.append(f"{len(missing)} of {len(set(collected))} collected problems have no stored worked solution; an "
                        f"edge is drawn only once every collected problem is solved, since an unsolved one could show a "
                        f"skill used without another (step 4)")
    if errs:
        raise DagError(errs)
    U = uses(items, aof, gone)
    pred = {}
    for _, _, a, inv, _, _ in U:
        pred[a] = pred[a] & inv if a in pred else set(inv)
    unused = sorted(set(aof.values()) - set(pred))
    if unused:
        # every skill the material teaches is used in some collected problem's solution (P "Which skills are
        # included"); a skill used nowhere has no uses to read its edges from
        raise DagError([f"skill {a} is used in no collected problem's worked solution; add a problem whose solution "
                        f"uses it (P \"Which skills are included\")" for a in unused])
    cycles = [sorted(c) for c in _sccs(pred) if len(c) > 1]
    if cycles:
        raise DagError([f"cycle among {c}: every use of each involves the next, which no finite solution can show; "
                        f"a solution's wiring is wrong" for c in cycles])
    topo = list(graphlib.TopologicalSorter({v: sorted(pred[v]) for v in sorted(pred)}).static_order())
    closure = {}
    for v in topo:
        c = set()
        for u in pred[v]:
            c |= {u} | closure[u]
        closure[v] = c
    reduced = {v: sorted(u for u in pred[v] if not any(u in closure[w] for w in pred[v] if w != u)) for v in topo}
    # a skill's written problems: the bank's anchors of its rule (or of the merged skill's rules)
    anchors = {}
    for i, it in sorted(items.items()):
        if it.get("anchor") in aof:
            anchors.setdefault(aof[it["anchor"]], []).append(i)
    jobs = [(v, i, v, sorted(closure[v])) for v in topo for i in anchors.get(v, [])]
    searched = separate(jobs) if separate is not None else {}
    out_nodes = []
    for v in topo:
        title = _title(v, names)
        if title is None and v.startswith("aux:"):
            title = _where_title(v, names)       # a where-step is named by the step it chooses the inputs of
        if title is None:
            title = next((names["families"][F]["title"] for F in [f"step:{v}"] if F in names.get("families", {})), v)
        seps = [searched.get((v, i), {}).get("status") for i in anchors.get(v, [])]
        node = {"id": v, "title": title[:1].upper() + title[1:], "newUnit": v, "composite": False,
                "prereqs": reduced[v], "components": [v], "defined_by": anchors.get(v, []),
                "status": "certified" if seps and all(x == "separated" for x in seps) else "provisional"}
        fams = sorted({items[i]["family"] for i in anchors.get(v, [])})
        if fams:
            node["families"] = fams
        out_nodes.append(node)
    n_problems = len({u[0] for u in U})
    notes = [f"{len(U)} uses of {len(topo)} skills in the worked solutions of {n_problems} collected problems; "
             f"{sum(len(pred[v]) for v in topo)} edges where every use of a skill involves another, "
             f"{sum(len(r) for r in reduced.values())} after transitive reduction (P steps 3-4)"]
    nowhere = [v for v in topo if not anchors.get(v)]
    if nowhere:
        notes.append(f"{len(nowhere)} skills have no written problem to pose them: {', '.join(nowhere)}")
    prov = sum(n["status"] == "provisional" for n in out_nodes)
    if prov:
        import collections
        why = collections.Counter(r.get("status") for r in searched.values())
        said = {"shortcut": "a route without the skill passes its written problem (fixed by choosing the problem)",
                "partial": "a route without the skill passes some of its written problem's instances",
                "stopped": "the search reached its limit before its closure was complete",
                "unsearched": "the search cannot judge every valid derivation of the problem (routes.json says why)"}
        notes.append(f"{prov} of {len(out_nodes)} skills are provisional, not certified (procedure/routes.py): "
                     + ("; ".join(f"{why[k]} written problems: {t}" for k, t in said.items() if why[k])
                        or "no route search was run"))
    unit_rows = {a: {"title": _title(a, names) or (_where_title(a, names) if a.startswith("aux:") else a),
                     "role": "where" if a.startswith("aux:") else P.PRODUCTIONS.get(atoms_steps[a][0].partition("=")[0], {}).get("role")}
                 for a in sorted(topo)}
    return {"schema": SCHEMA, "subject": subject,
            "build": "procedure/dag.py (P \"The procedure\", steps 3-4; routes: procedure/routes.py)",
            "_routes": searched,
            "base": sorted(P.BASE), "units": unit_rows, "nodes": out_nodes, "notes": notes}


def run(subject):
    subject = pathlib.Path(subject)
    from guard import require_procedure_p
    require_procedure_p(subject)
    name = subject.resolve().name
    proc = subject / "procedure"
    P = construct.signature(proc)
    rec = traced_problems(proc / "bank", P)
    names_path = subject / "names.json"            # player-facing titles, when the subject writes them
    names = json.loads(names_path.read_text()) if names_path.exists() else {}
    split = json.loads((proc / "split.json").read_text())
    # the collected problems (step 1): the domain's statements and the problems written to extend the bank
    statements = proc / "domain" / "statements.json"
    collected = None
    if statements.exists():
        collected = {x["id"] for x in json.loads(statements.read_text())} | \
            {i for i, it in rec["items"].items() if it.get("extends")}
    import routes
    dag = build(rec, split, P, name, names, separate=lambda jobs: routes.separate_all(proc, P, split, jobs),
                collected=collected)
    # the route search's findings stay on the skill side: a route is the written problem's own figure and values
    searched = dag.pop("_routes")
    (proc / "routes.json").write_text(json.dumps(
        {"about": "procedure/routes.py: for each skill's written problem, whether a route without the skill passes",
         "limit": routes.LIMIT,
         "problems": [dict(node=v, item=i, **r) for (v, i), r in sorted(searched.items())]},
        indent=1, ensure_ascii=False, default=str) + "\n")
    # dag.json is read by the problem side and the game (procedure/tasks.md §3): it names no sampled problem.
    # Which bank problems define each node is a skill-side record of its own.
    # The bag is complete only when every key the subject's domain screen bounds is a unit of the split or
    # shown absent (note 134 §3; the screen as the skill side may read it, procedure/tasks.md rows 1-2). The
    # keys still open are written here, so completeness never rests on a reader of the note.
    screen = proc / "domain" / "screen.json"
    if screen.exists():
        sc = json.loads(screen.read_text())
        units = set(json.loads((proc / "split.json").read_text())["atoms"])
        absent = {k for ks in (sc.get("absent") or {}).values() for k in ks}
        cases = getattr(P, "CASES", {})
        prods = P.PRODUCTIONS

        def known(k):
            """A sketch's production key: a unit, a base production, or a statement whose cases are units."""
            return k in units or prods.get(k, {}).get("base") or (k in cases and all(c in units for c in cases[k]))
        open_, unscreened = {}, 0
        for part in sc.get("parts") or []:
            # a part whose choice keys were never bounded (null, not empty) is unscreened, not clear (note 134 C9)
            if part.get("pick") is None or part.get("aux") is None:
                unscreened += 1
            for k in set(part.get("sketch") or []) - absent:
                if not known(k):
                    open_[k] = open_.get(k, 0) + 1
            for k in set(part.get("pick") or []) | set(part.get("aux") or []):
                if k not in units and k not in absent:
                    open_[k] = open_.get(k, 0) + 1
        dag["complete"] = not open_ and not unscreened
        dag["open_keys"] = {k: {"parts": n} for k, n in sorted(open_.items())}
        dag["unscreened_parts"] = unscreened
        if open_:
            dag.setdefault("notes", []).append(
                f"not complete: {len(open_)} keys the domain screen bounds are neither units nor shown absent "
                f"(open_keys, with the parts holding each; note 134 §3)")
        if unscreened:
            dag.setdefault("notes", []).append(
                f"not complete: {unscreened} of the screen's {len(sc.get('parts') or [])} parts have no bound on their "
                f"pick and where-to-apply keys (unscreened_parts; note 134 C9), so the bag is screened over the other "
                f"{len(sc.get('parts') or []) - unscreened} only")
        # the productions no item uses are not skills; they are reported, not dropped from the signature
        # (note 134 §3 step 5). That holds only for a production the sketches could name: one added to the
        # signature after the screen was written is unscreened, not unused (note 134 §3 step 0), and keeps the
        # bag incomplete. The screen records the productions it was written against ("signature").
        # Choices (plan, pick.not) are not production keys.
        used = {k for part in sc.get("parts") or [] for k in part.get("sketch") or []}
        seen = set(sc.get("signature") or [])
        idle = sorted(k for k, d in prods.items()
                      if d.get("role") != "choose" and not d.get("base") and k not in units
                      and k not in used and not any(k in cs and c in used for c, cs in cases.items()))
        unused = [k for k in idle if k in seen]
        newer = [k for k in idle if k not in seen]
        dag["unused_productions"] = unused
        dag["unscreened_productions"] = newer
        if newer:
            dag["complete"] = False
            dag.setdefault("notes", []).append(
                f"not complete: {len(newer)} productions are neither units nor named by any sketch, and the screen was "
                f"not written against them (unscreened_productions; screen.json \"signature\"; note 134 §3 step 0)")
        if unused:
            dag.setdefault("notes", []).append(
                f"{len(unused)} productions of the signature are applied by no trace and no sketch written against them, "
                f"so they are not skills (unused_productions; note 134 §3 step 5)")
    defined = {n["id"]: n.pop("defined_by") for n in dag["nodes"]}
    (proc / "defined_by.json").write_text(json.dumps(defined, indent=1, sort_keys=True) + "\n")
    out = subject / "dag.json"
    out.write_text(json.dumps(dag, indent=1) + "\n")
    return dag


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    try:
        d = run(sys.argv[1])
        print(f"dag: {len(d['nodes'])} skills, {sum(len(n['prereqs']) for n in d['nodes'])} covering edges")
    except DagError as e:
        errs = e.args[0]
        print(f"dag: refused, {len(errs)} findings:", file=sys.stderr)
        for x in errs:
            print("  -", x, file=sys.stderr)
        sys.exit(1)
