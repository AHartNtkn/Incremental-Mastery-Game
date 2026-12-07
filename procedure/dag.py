"""The skill DAG by containment in execution (note 15 §§7.13-7.15; note 35; note 67 §3).

Shared by every subject; each subject's `dag` stage runs it from its
procedure folder:
    python3 ../../../procedure/dag.py ../../<subject>
It calls guard.require_procedure_p first (C11), then builds from the skills side only (P §7.3 steps 3-4; P "The graph"):
  content/<subject>/procedure/bank/          the traced sampled problems and anchors
  content/<subject>/procedure/split.json     the units (construct.split)
  content/<subject>/procedure/productions.py the step library: the base (construct.base_of) and roles
  content/<subject>/procedure/productions.py SAME_TASK, declared registry equivalences (note 35 L1)
and writes content/<subject>/dag.json in schema mastery-dag/1. Nothing from the game side (items,
templates, gate reports, durations) is read; node minutes are the game side's.

The construction, by note 67's clauses:
  C1 an item's admitted routes are its compiled methods, as step sets with wiring;
  C2 one class per family; its gate is its least feasible realization; a class that adds no unit over the
     nodes it calls is a problem of D, not a node (note 147: a combination is a skill only when it needs
     something new, the project lead 12-07 00:18);
  C3 a single-step gate per atom: realized when a family's gate does exactly that step on every
     route (base steps aside), else generated and provisional;
  C4 a route calls node u when the route of one of u's problems (its gate's or any other of its families'),
     base steps removed, embeds in it;
  C5 u -> v iff u is called on every route of some gate item of v (only then: a step on some routes is
     not an edge), except a gate's own prerequisites beyond its skill's (its problem's `beyond`: the skills a
     choice's posed slice holds that some other use of the choice does not), which are posed, not edges;
     and, for a step node with uses in the solutions, u -> v iff u's unit is involved in every use of v in the
     worked solutions of the problems that cover the subject (the units, choices included, of the steps whose
     products it reads, followed back to the givens, and of the decisions it follows; for a choice, also the
     step it is made on), never in the problem written to pose v (note 156 §5) (P, locked: the graph is
     independent of how any skill is presented; §7.9 item 1, §7.13 item 4); cycles are refused; the
     published prereqs are the transitive reduction;
  C6 components: the union over gate items of the units on every route;
  C7 at most one new unit on the witness route (a reproduction: C3-C4 make it hold);
  C8 every gate item has a route doable with the predecessors' units plus the new one;
  C9 provisional marks; C13 one method per problem: a skill is one way of doing something, and the bag
     keeps the methods that let every sampled problem be solved with the fewest units (choose_methods; note 144);
  (C12, which refused a publish that dropped ids a saved town used, is withdrawn: CLAUDE.md rule 15
     erases towns on such a change; decision 2026-12-01 "Process has to earn its place").
Every refusal is collected and reported together; nothing is written on a refusal.
"""
import graphlib, json, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import construct  # noqa: E402

SCHEMA = "mastery-dag/1"


class DagError(Exception):
    pass


# ---------------------------------------------------------------- C1, C4: routes and embedding

def _one_member(steps):
    """A grouped item (the compiler's `together`: n problems of one family side by side, so a guess passes
    G14 with probability at most 0.05) suffixes each member's givens ~1..~n. Containment is a fact about one
    problem, so its route is the first member's: the steps that read only its givens and its own products,
    with the suffix taken off."""
    if not any("~" in i for st in steps for i in st.get("inputs") or []):
        return steps
    kept, out = set(), []
    for st in steps:
        ins = st.get("inputs") or []
        givens_ok = all(i.split("#")[0].endswith("~1") for i in ins if i.startswith("given:"))
        deps_ok = all(d in kept for d in list(st.get("deps") or []) + list(st.get("after") or []))
        if givens_ok and deps_ok:
            kept.add(st["sig"])
            out.append(st)
    fix = lambda x: re.sub(r"~1(?=[#,)\]\s]|$)", "", x)
    return [dict(st, sig=fix(st["sig"]), inputs=[fix(i) for i in st.get("inputs") or []],
                 deps=[fix(d) for d in st.get("deps") or []], after=[fix(d) for d in st.get("after") or []]) for st in out]


def route_of(method):
    """[(sig, rule, kind, [input carriers], [dep sigs])] in trace order, for one problem (_one_member)."""
    out = []
    for s in _one_member(method["steps"]):
        deps = list(dict.fromkeys(list(s.get("deps") or []) + list(s.get("after") or [])))
        out.append((s["sig"], s["rule"], s.get("kind", "op"), list(s.get("inputs") or []), deps))
        # a step picked among rival results is also its pick's step type (note 54 C2; construct.step_types), on
        # the same inputs: the choice is a unit of its own, the inference its predecessor (P §7.15 item 13)
        for j, pk in enumerate(s.get("pick") or []):
            out.append((s["sig"] + f"#pick{j}", pk, "pick", list(s.get("inputs") or []), deps))
        # where to apply a step is its own step type on the same inputs (note 147 §4; note 151 §4)
        for j, ax in enumerate(s.get("aux") or []):
            out.append((s["sig"] + (f"#aux{j}" if j else "#aux"), ax, "aux", list(s.get("inputs") or []), deps))
    return out


def strip_base(route, base):
    """A provider's route with its base steps removed; their products become givens (C4)."""
    gone = {sig for sig, rule, *_ in route if rule in base}
    out = []
    for sig, rule, kind, ins, deps in route:
        if rule in base:
            continue
        ins = ["given:" + i.split(":", 1)[1] if i.split("#")[0].startswith("product:") and i.split("#")[0][8:] in gone else i
               for i in ins]
        out.append((sig, rule, kind, ins, [d for d in deps if d not in gone]))
    return out


def _src(carrier):
    c = carrier.split("#")[0]
    return c[8:] if c.startswith("product:") else None


def embeds(small, big):
    """True when `small` maps injectively into `big` keeping rule, kind, arity, every product wire and
    every dependency, and binding each of small's givens to one carrier of `big` across all its uses
    (binding identity, §7.18 rule 3; note 35 L1 "wiring"; note 67 C4)."""
    if not small:
        return False
    # a step's pick or where-step rides on the step itself (route_of writes it as a row on the same inputs):
    # matched with the step, a step of small that carries one maps only to a step of big that carries the same,
    # which also keeps the search from trying each such row apart
    def fold(route):
        extra = {}
        for sig, rule, kind, *_ in route:
            if kind in ("aux", "pick"):
                extra.setdefault(sig.rsplit("#", 1)[0], set()).add(rule)
        return [r for r in route if r[2] not in ("aux", "pick")], extra
    small, s_extra = fold(small)
    big, b_extra = fold(big)
    # a choice whose step has no row of its own (a base gesture's where-step, or a generated gate of a pick
    # or where-step alone) is matched by big making that choice somewhere: dropped with its step, it would
    # let a where-step's route embed in the route of the step it is made for
    have = {r[0] for r in small}
    orphan = {r for sig, rs in s_extra.items() if sig not in have for r in rs}
    if orphan and not all(any(r in e for e in b_extra.values()) for r in orphan):
        return False
    if not small and orphan:
        return True
    if not small or len(small) > len(big):
        return False
    cand = []
    for sig, rule, kind, ins, deps in small:
        need = s_extra.get(sig, set())
        c = [j for j, b in enumerate(big) if b[1] == rule and b[2] == kind and len(b[3]) == len(ins)
             and need <= b_extra.get(b[0], set())]
        if not c:
            return False
        cand.append(c)
    order = sorted(range(len(small)), key=lambda i: len(cand[i]))
    pos = {s[0]: i for i, s in enumerate(small)}
    bsig = [b[0] for b in big]
    img, used, bind = {}, set(), {}

    def consistent(i, j):
        """None if step i cannot go to big step j; else the given bindings it adds."""
        sig, rule, kind, ins, deps = small[i]
        b = big[j]
        new = {}
        for k, c in enumerate(ins):
            s = _src(c)
            if s is not None and s in pos:
                if pos[s] in img and _src(b[3][k]) != bsig[img[pos[s]]]:
                    return None
            elif s is None:
                got = bind.get(c, new.get(c))
                if got is not None and got != b[3][k]:
                    return None
                new[c] = b[3][k]
        for d in deps:
            if d in pos and pos[d] in img and bsig[img[pos[d]]] not in b[4]:
                return None
        # steps already placed that consume this one
        for i2, j2 in img.items():
            s2 = small[i2]
            for k, c in enumerate(s2[3]):
                if _src(c) == sig and _src(big[j2][3][k]) != b[0]:
                    return None
            if sig in s2[4] and b[0] not in big[j2][4]:
                return None
        return new

    def go(n):
        if n == len(order):
            return True
        i = order[n]
        for j in cand[i]:
            if j in used:
                continue
            new = consistent(i, j)
            if new is None:
                continue
            added = {k: v for k, v in new.items() if k not in bind}
            img[i] = j
            used.add(j)
            bind.update(added)
            if go(n + 1):
                return True
            del img[i]
            used.discard(j)
            for k in added:
                del bind[k]
        return False

    return go(0)


# ---------------------------------------------------------------- routes from the skills side (P §7.3)

def _canon(v):
    return json.dumps(v, separators=(",", ":"), ensure_ascii=False)


def method_of(problem, trace):
    """One stored trace as a route: each step's sig names its rule, its inputs (givens, or earlier steps'
    products by their sigs) and its result; deps are the steps whose products it reads, after the steps it
    waits on. A supposition's argument is walked in its own scope, its arg:k and fig:name inputs carried in."""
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
                out.append({"sig": sig, "rule": st["rule"], "kind": kind, "inputs": ins, "deps": deps, "after": after})
                nfig[0] += 1
                walk(st.get("expansion") or [], sig, [f"product:{sig}"] + ins, nfig[0])
            else:
                sig = sig_for(st["rule"], ins, _canon(st.get("result")))
                row = {"sig": sig, "rule": st["rule"], "kind": kind, "inputs": ins, "deps": deps, "after": after}
                if st.get("pick"):
                    row["pick"] = construct.pick_keys(st)
                if construct.aux_keys(st):      # an empty field is aux:<rule>
                    row["aux"] = construct.aux_keys(st)
                out.append(row)
            sig_of[st["id"]] = sig

    walk(trace["steps"], "", [], None)
    return {"method": trace.get("method"), "steps": out}


def traced_problems(trace_dir):
    """{problem id: {"family", "methods"}} for every traced sampled problem and anchor: the routes this
    builder reads. The routes the step library admits beyond them are searched by procedure/routes.py
    (`build`'s `separate`; note 158)."""
    items = {}
    for f in sorted(pathlib.Path(trace_dir).glob("*.json")):
        q = json.loads(f.read_text())
        items[q["id"]] = {"family": q["family"], "methods": [method_of(q, t) for t in q["traces"]],
                          **({"anchor": q["written_anchor"]} if q.get("written_anchor") else {}),
                          **({"extends": True} if q.get("extends") else {}),
                          **({"beyond": q["beyond"]} if q.get("beyond") else {})}
    return {"items": items}


# ---------------------------------------------------------------- the construction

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


def _size_key(iid, it):
    ms = it["methods"]
    return (max(len(m["steps"]) for m in ms), sum(len(m["steps"]) for m in ms),
            json.dumps(sorted(s["sig"] for m in ms for s in m["steps"])), iid)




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


def choose_methods(items, aof, base):
    """One method per problem (P "how skills are found"; note 144). A skill is one way of doing something:
    where a problem has several methods, each is a different skill, and a method is in the bag only when some
    problem needs it. Where several methods each solve a problem, only one of them is needed: the bag takes
    the set of units that lets every sampled problem be solved by one of its methods with the fewest units,
    then the fewest steps over the bank (every unit is a lesson and its reviews for life; a longer method costs
    only its execution). Each problem then keeps its shortest method within that set, and a single-step anchor
    (family `step:<rule>`) is kept only for a unit in it. Returns (items, units kept, units dropped). Sets that tie
    on both counts are equal by every measure the objective has: the first by name is taken and the tie is
    recorded in `choose_methods.ties` (note 144 §2)."""
    # a method's units are its step types (construct.step_types: a pick or a where-step is one of its own)
    units = lambda m: frozenset(aof[t] for s in m["steps"] for t in [s["rule"], *(s.get("pick") or []), *(s.get("aux") or [])]
                                if t and t not in base)
    dom = {i: it for i, it in items.items() if it.get("methods") and not it["family"].startswith("step:")}
    U = {i: [(units(m), len(m["steps"])) for m in it["methods"]] for i, it in dom.items()}
    forced = set().union(*[frozenset.intersection(*[u for u, _ in rs]) for rs in U.values()]) if U else set()
    every = set().union(*[u for rs in U.values() for u, _ in rs]) if U else set()
    # every least unit set: each is the union of one method per problem, so a search that takes, problem by
    # problem, a method whose units are not yet all held (none, where one already is) reaches every least set:
    # following a least set S*, every set it holds lies within S* and covers what it has passed, so it ends at S*
    groups = sorted({frozenset(u for u, _ in rs) for rs in U.values() if not any(u <= forced for u, _ in rs)},
                    key=lambda g: (len(g), sorted(map(sorted, g))))
    least, found = [None], set()

    def search(k, S):
        if least[0] is not None and len(S) > least[0]:
            return
        while k < len(groups) and any(u <= S for u in groups[k]):
            k += 1
        if k == len(groups):
            if least[0] is None or len(S) < least[0]:
                least[0] = len(S)
                found.clear()
            found.add(frozenset(S))
            return
        for u in sorted(groups[k], key=lambda u: (len(u - S), sorted(u))):
            search(k + 1, S | u)
    search(0, frozenset(forced))
    best = None
    for S in sorted(found, key=sorted):
        steps = sum(min(n for u, n in rs if u <= S) for rs in U.values())
        if best is None or steps < best[0]:
            best = (steps, [set(S)])
        elif steps == best[0]:
            best[1].append(set(S))
    # sets that tie on units and steps cost the learner the same by every measure the objective has until unit
    # durations are measured (note 144 §4), so each is a least bag: the first by its units' names is taught,
    # and the DAG's notes say which were tied
    common = set.intersection(*best[1]) if best else set()
    ties = [sorted(T - common) for T in best[1]] if best and len(best[1]) > 1 else []
    S = best[1][0] if best else set()
    out = {}
    for i, it in items.items():
        ms = it.get("methods")
        if not ms:
            out[i] = it
        elif i in dom:
            k = min(range(len(ms)), key=lambda k: (not units(ms[k]) <= S, len(ms[k]["steps"]), k))
            out[i] = dict(it, methods=[ms[k]])
        elif all(units(m) <= S for m in ms):
            out[i] = it
    choose_methods.ties = ties
    return out, S, every - S


def build(items_record, split_record, P, subject="?", equivalences=None, names=None, separate=None):
    """The DAG dict, or DagError listing every refusal.

    `separate` is the route search (note 158; `run` gives procedure/routes.py): separate(jobs) -> {(node, item):
    result}, each job (node, gate item, its new unit, the units the player holds when the gate is posed). A
    node is certified only when every one of its gate items separates its unit (`routes.separation`); without
    `separate` every node is provisional. The results are returned under "_routes" for the skill-side record.

    `equivalences` is the declared registry equivalence (note 35 L1; note 67 C5): {family: family it is the same
    task as}. Declared-equivalent families are one problem class: one node, whose realizations are both families'."""
    names = names or {}
    base = set(P.BASE)
    aof = construct.atom_of(split_record)
    atoms_steps = {a: blk["steps"] for a, blk in split_record["atoms"].items()}
    items, kept, dropped = choose_methods(items_record["items"], aof, base)
    errs = []
    routes = {i: [route_of(m) for m in it["methods"]] for i, it in items.items() if it.get("methods")}
    for i, it in items.items():
        for m in it.get("methods") or []:
            for s in m["steps"]:
                if s["rule"] not in base and s["rule"] not in aof:
                    errs.append(f"{i}: step type {s['rule']} is neither base nor in the split (§7.3 step 3)")
    if errs:
        raise DagError(errs)
    U = {i: [frozenset(aof[r] for _, r, *_ in rt if r not in base) for rt in rs] for i, rs in routes.items()}

    # C5: declared registry equivalences name one class by its canonical family
    eq = dict(equivalences or {})
    fams = {it["family"] for it in items.values()}
    for F, G in sorted(eq.items()):
        if F not in fams or G not in fams:
            errs.append(f"the registry equivalence {F} = {G} names a family with no compiled item (note 67 C5)")
        elif F == G:
            errs.append(f"the registry equivalence {F} = {G} names the family itself (note 67 C5)")
        elif G in eq:
            errs.append(f"the registry equivalence {F} = {G} points at {G}, itself declared equivalent to {eq[G]}; "
                        f"declare each family against the class's one canonical family (note 67 C5)")
    if errs:
        raise DagError(errs)
    cls = lambda F: eq.get(F, F)
    members = {}
    for F in sorted(fams):
        members.setdefault(cls(F), []).append(F)

    # C2: realizations per class in L1 order, feasible (certified) ones first
    cands = {}
    for i, it in items.items():
        if i in routes:
            cands.setdefault(cls(it["family"]), []).append(i)
    # a family whose problems are all readings (no non-base step on any route) teaches nothing: a problem of
    # the domain, not a skill (ruling 10; P §7.16 rule 9)
    readings = sorted(F for F in cands if not any(any(U[i]) for i in cands[F]))
    for F in readings:
        del cands[F]
    for F in cands:
        cands[F].sort(key=lambda i: _size_key(i, items[i]))
    for F in sorted(cands):
        if F in aof.values():
            errs.append(f"family {F} has the same id as an atom; node ids would collide")
    if errs:
        raise DagError(errs)

    # C3 (generated part): forms in which each atom occurs, over every compiled item
    forms = {}
    for rs in routes.values():
        for rt in rs:
            for _, r, kind, ins, _ in rt:
                if r not in base:
                    forms.setdefault(aof[r], set()).add((r, kind, len(ins)))

    memo = {}

    def emb(key, small, i, k):
        m = (key, i, k)
        if m not in memo:
            memo[m] = embeds(small, routes[i][k])
        return memo[m]

    written_atoms = {aof[it["anchor"]] for it in items.values() if it.get("anchor") in aof}

    # C5 over the domain: what doing a unit always involves, read off every use of it on the problems of the
    # domain (whole problems, nothing supplied), never off the problem written to pose it (P, locked: the
    # graph is "independent of how any skill is presented"; §7.9 item 1 as restricted by §7.13). A use
    # involves the units of the steps whose products it reads, followed back to the givens, and the decisions
    # it follows; a choice or pick also involves the step it is made on.
    # Whose uses (note 156 §5): "Edges come from the same solutions" (P, locked), the worked solutions of the
    # problems that cover the subject (the sampled ones and those written to extend the bank), never a problem
    # written to pose one skill, which is a presentation. A step's units are its own and the choices and picks
    # recorded on it (fifteenth review: a method's earlier choices were missed).
    # "Always" over the bank is "always" over the subject only when every problem of its domain is traced, which
    # the subject declares from its domain screen (DOMAIN_TRACED, note 156 §4); otherwise the bank's uses are a
    # sample, their intersection a superset of the edges, and only the gates' own edges are read.
    traced = bool(getattr(P, "DOMAIN_TRACED", False))
    involves = {}
    for i, it in items.items():
        if it.get("anchor") or i not in routes:
            continue
        for rt in routes[i]:
            by, units_at = {}, {}
            for sig, r, kind, ins, deps in rt:
                by.setdefault(sig, (r, deps))
                if r not in base:
                    units_at.setdefault(sig.split("#")[0], set()).add(aof[r])
            cone = {}

            def back(sig):
                if sig not in cone:
                    cone[sig] = set()
                    r, deps = by.get(sig, (None, []))
                    acc = set()
                    for d in deps:
                        acc |= units_at.get(d, set())
                        acc |= back(d)
                    cone[sig] = acc
                return cone[sig]
            for sig, r, kind, ins, deps in rt:
                if r in base:
                    continue
                own = sig.split("#")[0]
                acc = set(back(own))
                if own != sig and by.get(own, (None,))[0] not in (None, *base):
                    acc.add(aof[by[own][0]])
                a = aof[r]
                acc.discard(a)
                involves[a] = involves[a] & acc if a in involves else acc

    def beyond_of(n):
        return {aof[t] for i in n["items"] for t in items[i].get("beyond", ()) if t in aof}

    def attempt(choice):
        """(dag pieces, {family: reason}) for one realization per family."""
        nodes, bad = {}, {}
        for F in sorted(choice):
            i = choice[F]
            if not any(U[i]):
                bad[F] = f"its gate {i} has no non-base step, so it certifies nothing (§7.15 item 5)"
                continue
            us = set().union(*U[i])
            # a step picked among rival results posed alone realizes its pick: the inference is the pick's
            # predecessor and the choice the new unit (P §7.15 item 13; note 54 C2)
            picks = {aof[t] for rt in routes[i] for _, t, kind, *_ in rt if kind == "pick"}
            alone = len(picks) == 1 and all(u == us for u in U[i]) and len(us) == 2 and \
                all(aof.get(t) in us for rt in routes[i] for _, t, kind, *_ in rt if kind != "pick" and t not in base)
            # a written anchor isolates its atom on top of earlier ones by construction (P §7.3 step 4), so it is
            # that atom's gate, whatever else its steps execute (an auxiliary construction's anchor executes the
            # step it is made for, note 147 §4)
            anchored = aof.get(items[i].get("anchor")) if items[i].get("anchor") in aof else None
            if anchored is not None and anchored in us:
                alone, picks = True, {anchored}
            if alone or (all(len(u) == 1 for u in U[i]) and len(us) == 1):
                x = next(iter(picks)) if alone else next(iter(U[i][0]))
                if x in written_atoms and not items[i].get("anchor"):
                    # a sampled problem that does an atom alone is a problem of the domain; the node is defined
                    # by the problem written for its step (note 147 C5: nothing sampled crosses)
                    continue
                n = nodes.setdefault(x, {"kind": "step", "unit": x, "items": [], "generated": False, "families": []})
                n["items"].append(i)
                n["families"].append(F)
            else:
                nodes[F] = {"kind": "composition", "unit": None, "items": [i], "generated": False, "families": [F]}
        gen = {}
        for a in sorted(set(aof.values())):
            if a in nodes or a not in forms:
                continue   # realized, or a unit no route uses: not a node (§7.15 item 5)
            if len(atoms_steps[a]) != 1:
                bad[a] = f"atom {a} merges {atoms_steps[a]} and has no realized gate; no gate is generated for a merged atom (note 67 C3)"
                continue
            nodes[a] = {"kind": "step", "unit": a, "items": [], "generated": True, "families": []}
            gen[a] = [[(f"gen:{a}", r, kind, [f"given:{k}" for k in range(n)], [])] for r, kind, n in sorted(forms[a])]
        prov = {}
        for v, n in nodes.items():
            if n["generated"]:
                prov[v] = [(f"g:{v}:{k}", r) for k, r in enumerate(gen[v])]
            else:
                # called by contract (C4): a route calls v when the worked solution of any problem of v's
                # families, not only its gate's, embeds in it; a host that solves an instance of v inside it
                # does v whatever that instance's size
                its = list(dict.fromkeys(list(n["items"]) + [i for F in n["families"] for i in cands.get(F, [])]))
                prov[v] = [(f"i:{i}:{k}", strip_base(r, base)) for i in its for k, r in enumerate(routes[i])]
                if n["kind"] == "step" and v in forms:
                    # a step node teaches its step in every form the bank uses (pv.compose has one input per
                    # digit; its stored instances span the arities), so it is called wherever any form runs,
                    # as a generated gate is (C3); otherwise each arity re-introduces the unit
                    prov[v] += [(f"g:{v}:{r}:{kind}:{m}", [(f"gen:{v}", r, kind, [f"given:{k}" for k in range(m)], [])])
                                for r, kind, m in sorted(forms[v])]
        pred, extra = {}, {}
        for v, n in nodes.items():
            ps = set()
            for i in n["items"]:
                per = [{u for u, prs in prov.items() if u != v and any(emb(key, p, i, k) for key, p in prs)}
                       for k in range(len(routes[i]))]
                ps |= set.intersection(*per)
            # a gate's own prerequisites beyond its skill's (a choice posed with one of the steps it can serve,
            # which no other use shares) are not edges: the skill comes after only what every use involves
            # (P, locked; design A5)
            pred[v] = ps - beyond_of(n)
            if traced and n["kind"] == "step" and n["unit"] in involves:
                # a skill comes after what every use of it in the solutions involves, never after what the problem
                # written to pose it happens to do (fifteenth review: an anchor's form of the operation was an edge)
                pred[v] = {u for u in involves[n["unit"]] if u in nodes and u != v}
                # what its posed problem does beyond that (one form of the operation the choice is made for) is
                # that problem's own prerequisite, posed once the player holds it, not an edge (design A5)
                extra[v] = (ps - beyond_of(n)) - pred[v]
        # A sampled family whose gate and a step node's written anchor each execute the other's whole contract
        # is that step done on a problem of the domain: the step node is the skill, and the family is not a
        # node (note 147 C5: a node is defined by the problem written for its step; ruling 10)
        same = {v for v, n in nodes.items() if n["kind"] == "composition" and not any(items[i].get("anchor") for i in n["items"])
                and any(v in pred.get(u, ()) and nodes[u]["kind"] == "step" for u in pred[v])}
        for v in same:
            del nodes[v], pred[v]
        for v in pred:
            pred[v] -= same
        # Any cycle of distinct nodes is a construction error (§7.13 item 2; note 35 L2). Two families that
        # are one task are a registry equivalence the subject declares; the tool never infers it (L1).
        cycles = [sorted(c) for c in _sccs(pred) if len(c) > 1]
        if cycles:
            raise DagError([f"containment cycle among {c}: every route of each gate executes the others' whole "
                            f"contracts, so the bank has a circular call, a construction error (§7.13 item 2; note 35 L2). "
                            f"If they are one task, the subject declares it: translation.json families[F].same_task = G with a why (L1; note 67 C5)."
                            for c in cycles])
        topo = list(graphlib.TopologicalSorter({v: sorted(pred[v]) for v in sorted(nodes)}).static_order())
        closure = {}
        for v in topo:
            c = set()
            for u in pred[v]:
                c |= {u} | closure[u]
            closure[v] = c
        K = {v: ({nodes[v]["unit"]} if nodes[v]["generated"] else set().union(*[frozenset.intersection(*U[i]) for i in nodes[v]["items"]]))
             for v in nodes}
        new, held = {}, {}
        for v in topo:
            n = nodes[v]
            M = set().union(*[K[u] for u in closure[v]]) if closure[v] else set()
            # the gate is posed once the player also holds its own extra prerequisites (and what they contain)
            # a gate cannot need first what needs it: such a unit is left to C8 to refuse, never held as given
            for b in beyond_of(n) | {b for b in extra.get(v, set()) if v not in closure.get(b, ())}:
                M |= K.get(b, {b}) | set().union(*[K[u] for u in closure.get(b, ())])
            held[v] = set(M)        # what a player holds when the gate is posed: its mask (P §7.15 item 10)
            if n["generated"]:
                new[v] = {n["unit"]}
                continue
            nv = None
            for i in n["items"]:
                best = min((u - M for u in U[i]), key=len)
                nv = set(best) if nv is None else nv
                if not any(u <= M | nv for u in U[i]):
                    for F in n["families"]:
                        bad[F] = f"gate {i} has no route doable with its predecessors' units plus {sorted(nv)} (§7.14 item 4)"
            if len(nv) > 1:
                for F in n["families"]:
                    bad.setdefault(F, f"gate {n['items'][0]}'s lesson would introduce {len(nv)} units {sorted(nv)}, none on every "
                                      f"route of a predecessor (§7.15 item 1; §7.13 item 2)")
            if n["kind"] == "step" and nv != {n["unit"]}:
                for F in n["families"]:
                    bad.setdefault(F, f"step node {v}: new units {sorted(nv)}, not its atom")
            new[v] = nv
        return (nodes, gen, pred, topo, closure, K, new, held), bad

    def refuted_alone(F, i):
        """True when realization i of F fails C7 or C8 under every choice of the other families: tested with
        the largest mastered set any choice could give, M_max = the units of every candidate gate or atom whose
        contract embeds in every route of i. More mastered units only make C7 and C8 easier, so failing at
        M_max is failing everywhere (note 67 C2)."""
        if not any(U[i]):
            return True
        if all(len(u) == 1 for u in U[i]) and len(set().union(*U[i])) == 1:
            return False
        M = set()
        for G, gs in cands.items():
            for g in gs:
                if G == F and g == i:
                    continue
                prs = [strip_base(r, base) for r in routes[g]]
                if all(any(emb(f"i:{g}:{k}", p, i, m) for k, p in enumerate(prs)) for m in range(len(routes[i]))):
                    M |= set(frozenset.intersection(*U[g]))
        for a, fs in forms.items():
            for r, kind, n in fs:
                p = [(f"gen:{a}", r, kind, [f"given:{k}" for k in range(n)], [])]
                if all(emb(f"g:{a}:{r}:{kind}:{n}", p, i, m) for m in range(len(routes[i]))):
                    M.add(a)
        nv = set(min((u - M for u in U[i]), key=len))
        return len(nv) > 1 or not any(u <= M | nv for u in U[i])

    choice = {F: c[0] for F, c in cands.items()}
    pos = {F: 0 for F in cands}
    tried = {F: [] for F in cands}
    dead = set()
    while True:
        try:
            pieces, bad = attempt(choice)
        except graphlib.CycleError as e:
            raise DagError([f"containment cycle {e.args[1]}: the bank has a circular call, a construction error (§7.13 item 2)"])
        if not bad:
            break
        other = {k: r for k, r in bad.items() if k not in cands}
        if other:
            raise DagError([f"{k}: {r}" for k, r in sorted(other.items())])
        live = {F: r for F, r in bad.items() if F not in dead}
        for F in dead:
            if F in bad and not tried[F][-1].startswith(choice[F] + ":"):
                tried[F].append(f"{choice[F]}: {bad[F]}")
        if not live:
            break
        for F, r in live.items():
            tried[F].append(f"{choice[F]}: {r}")
            if pos[F] + 1 >= len(cands[F]):
                dead.add(F)
            else:
                pos[F] += 1
                choice[F] = cands[F][pos[F]]
    # The search above advances refused classes one realization at a time. It returns L1's least feasible
    # tuple, and its refusals are sound, exactly when every realization it passed over or refused is refuted
    # alone (infeasible whatever the others choose). Otherwise the bank's choices are coupled and this search
    # does not decide them: refuse rather than return a tuple that may not be the least (note 67 C2).
    coupled = [(F, g) for F in sorted(cands) for g in cands[F][:pos[F] + (1 if F in dead else 0)] if not refuted_alone(F, g)]
    # A coupled choice ships the feasible tuple found, its nodes marked provisional with the reason: a playable
    # DAG now is worth more than a least tuple later (decision 2026-12-01 "Process has to earn its place").
    coupled_fams = {F for F, _ in coupled}
    # dag.json names nothing sampled, families included (they are problems of the domain, note 147 C5;
    # procedure/tasks.md §4): a note gives counts; which families they are follows from the bank on the skill side
    notes = [f"{len(coupled_fams)} families: a realization was passed over only under the other families' current "
             f"choices, so the tuple may not be the least (note 67 C2)"] if coupled_fams else []
    if readings:
        notes.append(f"{len(readings)} families are readings only, with no step to teach: problems of the domain, "
                     f"not skills")
    if choose_methods.ties:
        T = choose_methods.ties
        notes.append(f"methods tied on units and steps (note 144 §2): of the unit sets {T}, the first is taught; "
                     f"the objective tells them apart only once unit durations are measured")
    if dropped:
        notes.append(f"methods not taught (another method of every problem that uses them needs fewer units; note 144): "
                     f"{', '.join(sorted(dropped))}")
    if dead:
        # A family none of whose realizations can ship refuses the build, saying why for each.
        raise DagError([f"family {F}: {tried[F][-1]}" for F in sorted(dead)])
    nodes, gen, pred, topo, closure, K, new, held = pieces
    # C2: a combination is a skill only when it needs something new (the project lead, 12-07 00:18; note 147).
    # A class whose gate adds no unit over the nodes it calls is a problem of D, not a node. Its units are each
    # taught, and K of such a class lies within its predecessors' units (some route's units are mastered there),
    # so no other node's new unit changes; a node it preceded inherits its predecessors.
    gone = {v for v in nodes if nodes[v]["kind"] == "composition" and not new[v]}
    if gone:
        for v in topo:
            if v in pred:
                ps = set()
                for u in pred[v]:
                    ps |= pred[u] if u in gone else {u}
                pred[v] = ps
        for v in gone:
            del nodes[v], pred[v]
        topo = [v for v in topo if v not in gone]
        closure = {v: {u for u in closure[v] if u not in gone} for v in topo}
        notes.append(f"{len(gone)} families add no unit over the skills they call: problems of the domain, not skills (note 147)")
    reduced = {v: sorted(u for u in pred[v] if not any(u in closure[w] for w in pred[v] if w != u)) for v in nodes}
    # dag.json crosses to the problem side, which never sees a sampled problem (procedure/tasks.md §3): where a
    # node is gated by written problems, only those are named; a sampled family that also isolates the atom
    # stays here
    written = {i for i, it in items.items() if it.get("anchor")}
    for n in nodes.values():
        if any(i in written for i in n["items"]):
            n["items"] = [i for i in n["items"] if i in written]
            n["families"] = [F for F in n["families"] if any(items[i]["family"] == F for i in n["items"])]
    # the route search (note 158): does each gate separate its node's new unit, under the mask of what a player
    # holds when it is posed (P §7.15 items 10, 12)? Generated gates have no problem to search.
    jobs = [(v, i, sorted(new[v])[0], sorted(held[v])) for v in topo for i in nodes[v]["items"]
            if not nodes[v]["generated"] and len(new[v]) == 1]
    searched = separate(jobs) if separate is not None else {}
    out_nodes = []
    for v in topo:
        n = nodes[v]
        # a node is titled by its step's own name; a family's title only where the node has no step name of its
        # own (a sampled family's title describes problems, not the skill; note 147 C5)
        fam_title = next((names["families"][F]["title"] for F in n["families"] if F in names.get("families", {})), None)
        step_name = names.get("types", {}).get(v)
        if v.startswith("aux:") and step_name is None:
            # a where-step is named by the step it chooses the inputs of, and the method whose layout they are in
            step_name = _where_title(v, names)
        seps = [searched.get((v, i), {}).get("status") for i in n["items"]]
        node = {"id": v, "title": (step_name[:1].upper() + step_name[1:]) if step_name else (fam_title or v), "newUnit": (sorted(new[v])[0] if new[v] else v), "composite": not new[v], "prereqs": reduced[v],
                "components": sorted(K[v]), "defined_by": list(n["items"]),
                "status": "provisional" if (n["generated"] or not seps or any(x != "separated" for x in seps)
                                            or coupled_fams & set(n["families"] or ())) else "certified"}
        if n["generated"]:
            node["generated_gate"] = {"forms": [{"rule": r[0][1], "kind": r[0][2], "arity": len(r[0][3])} for r in gen[v]]}
        if n["families"]:
            node["families"] = sorted({G for F in n["families"] for G in members.get(F, [F])})
        out_nodes.append(node)
    if not traced:
        # the edges the bank's uses would give if it were the whole domain: an upper bound on the edges, of which
        # the published ones (the gates' own) are the lower; the true set lies between (note 156 §4)
        up = {(u, v) for v in nodes for u in involves.get(nodes[v]["unit"], set()) if u in nodes and u != v}
        notes.append(f"edges: {sum(len(r) for r in reduced.values())} published, the gates' own (a lower bound); "
                     f"{len(up)} before reduction if every use in the bank's solutions were always so (an upper bound); the domain is "
                     f"not traced whole, so the edges between are undecided (P §7.13 item 2; note 156 §4, §5)")
    prov = sum(n["status"] == "provisional" for n in out_nodes)
    if prov:
        import collections
        why = collections.Counter(r.get("status") for r in searched.values())
        said = {"shortcut": "a route found without the node's unit passes its gate (a shortcut; fixed by choosing the "
                            "problem, §7.16 rule 11)",
                "stopped": "the search reached its limit before its closure was complete",
                "unsearched": "the search cannot judge every valid derivation of the gate (procedure/routes.json says why)"}
        notes.append(f"{prov} of {len(out_nodes)} nodes are provisional, not certified (P §7.15 items 7, 12; note 158): "
                     + ("; ".join(f"{why[k]} gate items: {t}" for k, t in said.items() if why[k]) or
                        "no route search was run") + "; a generated gate stays provisional until an item realizes it")
    used = set().union(*K.values()) if K else set()
    # a where-step's unit is a choice of inputs (note 151): titled as its node, with role "where"
    unit_rows = {a: {"title": names.get("types", {}).get(a) or (_where_title(a, names)
                                                                if a.startswith("aux:") else a),
                     "role": "where" if a.startswith("aux:") else P.PRODUCTIONS.get(atoms_steps[a][0], {}).get("role")}
                 for a in sorted(used)}
    return {"schema": SCHEMA, "subject": subject,
            "build": "procedure/dag.py (note 15 §§7.13-7.15; note 67 §3; routes: procedure/routes.py, note 158)",
            "_routes": searched,
            "base": sorted(P.BASE), "units": unit_rows, "nodes": out_nodes,
            **({"notes": notes} if notes else {})}


def run(subject):
    subject = pathlib.Path(subject)
    from guard import require_procedure_p
    require_procedure_p(subject)                                   # C11
    name = subject.resolve().name
    proc = subject / "procedure"
    rec = traced_problems(proc / "bank")
    P = construct.signature(proc)
    # registry equivalences (note 35 L1, note 67 C5) come from the step library, never from the problem side's
    # translation record (procedure/tasks.md: the skill side does not read what the problem side writes)
    fams = {it["family"] for it in rec["items"].values()}
    eq = {}
    for F, d in sorted(getattr(P, "SAME_TASK", {}).items()):
        canon, why = d if isinstance(d, (tuple, list)) else (d, "")
        if not str(why or "").strip():
            raise DagError([f"productions.py: SAME_TASK[{F!r}] declares an equivalence without a reason (note 67 C5)"])
        if F in fams:
            eq[F] = canon
    names_path = subject / "names.json"            # player-facing titles, when the subject writes them
    names = json.loads(names_path.read_text()) if names_path.exists() else {}
    split = json.loads((proc / "split.json").read_text())
    import routes
    dag = build(rec, split, P, name, eq, names, separate=lambda jobs: routes.separate_all(proc, P, split, jobs))
    # the route search's findings stay on the skill side: a route is the gate's own figure and values
    searched = dag.pop("_routes")
    (proc / "routes.json").write_text(json.dumps(
        {"about": "procedure/routes.py (note 158): for each node's gate, whether a route without its unit passes",
         "limit": routes.LIMIT,
         "gates": [dict(node=v, item=i, **r) for (v, i), r in sorted(searched.items())]},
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
        print(f"dag: {len(d['nodes'])} nodes, {sum(len(n['prereqs']) for n in d['nodes'])} covering edges")
    except DagError as e:
        errs = e.args[0]
        print(f"dag: refused, {len(errs)} findings (note 67):", file=sys.stderr)
        for x in errs:
            print("  -", x, file=sys.stderr)
        sys.exit(1)
