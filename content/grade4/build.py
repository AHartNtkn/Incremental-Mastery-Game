"""Build the 4th-grade DAG by containment in execution (note 15 §§7.13-7.15).

    python3 content/grade4/build.py

Reads traces.py (hand traces) and, where present, derived/routes.json
(routes enumerated from the real interfaces, interfaces/src/grade4/; an
exhausted enumeration replaces the hand routes of that item). Writes
dag.json (schema mastery-dag/1, documented in README.md) and report.md.
Deterministic: the same inputs give byte-identical outputs.

Rules applied, all from content alone (decision 2026-11-25):
- a -> b iff node a is called on every admitted route of some item of b's
  gate (gate = set of items; union over items of the per-item common calls).
  A commit of unit u is a call of u's node; ("call", X, ...) is a call of X.
- every unit has exactly one node (the gate where it is the one new unit);
- each node introduces at most one new unit, and exactly its claim;
- every lesson is available when it opens: every node a witness route of
  each item calls precedes the node;
- no cycles; publish the transitive reduction.
"""
import collections, hashlib, json, pathlib, runpy, sys

HERE = pathlib.Path(__file__).parent
T = runpy.run_path(str(HERE / "traces.py"))
UNITS, BASE, NODES, TOY, ALIAS = T["UNITS"], T["BASE"], T["NODES"], T["TOY"], T["TOPIC_ALIAS"]
errors = []

DERIVED = {}
if (HERE / "derived" / "routes.json").exists():
    DERIVED = json.loads((HERE / "derived" / "routes.json").read_text())

def item_id(q, i): return f"{q}/{i}"

def flat_(seq):
    out = []
    for x in seq:
        if isinstance(x, (tuple, list)) and x and x[0] == "call": out += flat_(x[2])
        else: out.append(x)
    return out

# realized items: an exhausted enumeration replaces the hand routes
route_source = {}
for q, n in NODES.items():
    for i, it in n["items"].items():
        d = DERIVED.get(item_id(q, i))
        if d and d.get("exhausted") and d.get("routes"):
            # The enumeration certifies which units every route executes; which stretches are calls of a
            # composition node is the hand trace's call structure, kept when the unit sets agree.
            hand = it["routes"]
            it["hand_routes"] = hand
            routes = {}
            for r, seq in d["routes"].items():
                match = [h for h in hand.values() if set(flat_(h)) == set(seq)]
                if not match:
                    errors.append(f"{q}/{i}: enumerated route {r} executes {sorted(set(seq))}, which no hand route does (trace change)")
                    continue
                routes[r] = list(seq) + [x for x in match[0] if isinstance(x, (tuple, list))]
            it["routes"] = routes or hand
            route_source[item_id(q, i)] = "enumerated" if routes else "hand"
        else:
            route_source[item_id(q, i)] = "hand"

def flat(seq):
    out = []
    for x in seq:
        if isinstance(x, (tuple, list)) and x and x[0] == "call": out += flat(x[2])
        elif isinstance(x, (tuple, list)): out += flat(x)
        else: out.append(x)
    return out

def explicit_calls(seq):
    out = set()
    for x in seq:
        if isinstance(x, (tuple, list)) and x and x[0] == "call":
            out.add(x[1]); out |= explicit_calls(x[2])
    return out

# 1. every unit has exactly one node
node_of = {}
for q, n in NODES.items():
    if n["claim"] is not None:
        if n["claim"] in node_of: errors.append(f"unit {n['claim']} claimed by {node_of[n['claim']]} and {q}")
        node_of[n["claim"]] = q
for u in UNITS:
    if u not in node_of: errors.append(f"unit {u} has no node")
for q, n in NODES.items():
    if n["claim"] is not None and n["claim"] not in UNITS: errors.append(f"{q}: claim {n['claim']} is not a unit")

# 2. routes use registered units only; calls match an admitted route of the callee
for q, n in NODES.items():
    for i, it in n["items"].items():
        for r, seq in it["routes"].items():
            for u in flat(seq):
                if u not in UNITS: errors.append(f"{q}/{i}/{r}: unknown unit {u}")
            def check(s):
                for x in s:
                    if isinstance(x, (tuple, list)) and x and x[0] == "call":
                        callee, sub = x[1], flat(x[2])
                        if callee not in NODES: errors.append(f"{q}/{i}/{r}: call of unknown node {callee}"); continue
                        setup = NODES[callee]["setup"]
                        # set-based: enumerated routes list commits in search order, not layout order
                        ok = any(set(sub) == set(flat(rr)) or set(sub) | set(setup) == set(flat(rr))
                                 for it2 in NODES[callee]["items"].values() for rr in it2["routes"].values())
                        if not ok: errors.append(f"{q}/{i}/{r}: call of {callee} does not match its admitted routes")
                        check(x[2])
            check(seq)

def calls(seq, q):
    return ({node_of[u] for u in flat(seq) if u in node_of} | explicit_calls(seq)) - {q}

# 3. certified calls and edges
certified, forced_units = {}, {}
for q, n in NODES.items():
    per_item = [set.intersection(*[calls(s, q) for s in it["routes"].values()]) for it in n["items"].values()]
    certified[q] = set().union(*per_item)
    forced_units[q] = set().union(*[set.intersection(*[set(flat(s)) for s in it["routes"].values()]) for it in n["items"].values()])
edges = {(a, b) for b in NODES for a in certified[b]}
succ = collections.defaultdict(set)
for a, b in edges: succ[a].add(b)
def reach(a):
    seen, st = set(), [a]
    while st:
        for b in succ[st.pop()]:
            if b not in seen: seen.add(b); st.append(b)
    return seen
R = {a: reach(a) for a in NODES}
cycles = sorted(a for a in NODES if a in R[a])
if cycles: errors.append(f"cycles through {cycles}")
pred = {b: {a for a in NODES if b in R[a]} for b in NODES}
red = sorted((a, b) for a, b in edges if not any(b in R[c] for c in succ[a] if c != b))
prereqs = {b: sorted(a for a, bb in red if bb == b) for b in NODES}

# 4. one new unit per node, and lesson availability
new_units, unavailable = {}, []
for q, n in NODES.items():
    for i, it in n["items"].items():
        witness_ok = [s for s in it["routes"].values() if calls(s, q) <= pred[q]]
        if not witness_ok: unavailable.append(f"{q}/{i}"); continue
        best = min(({u for u in flat(s) if node_of[u] not in pred[q]} for s in witness_ok), key=len)
        new_units.setdefault(q, set()).update(best)
    want = {n["claim"]} if n["claim"] else set()
    if new_units.get(q, set()) != want:
        errors.append(f"{q}: introduces {sorted(new_units.get(q, set()))}, claims {sorted(want)}")
if unavailable: errors.append("lessons unavailable when they open: " + ", ".join(unavailable))

# 5. shape
depth = {}
def d(nd):
    if nd not in depth: depth[nd] = 1 + max([d(a) for a in prereqs[nd]], default=0)
    return depth[nd]
for nd in NODES: d(nd)
match = {}
def aug(u, seen):
    for v in R[u]:
        if v in seen: continue
        seen.add(v)
        if v not in match or aug(match[v], seen): match[v] = u; return True
    return False
width = len(NODES) - sum(aug(u, set()) for u in sorted(NODES))
levels = collections.defaultdict(list)
for nd in NODES: levels[depth[nd]].append(nd)

# 6. topic-level comparison with the simulator's toy graph (comparison only, never evidence)
topic = {q: n["topic"] for q, n in NODES.items()}
alias = lambda t: ALIAS.get(t, t)
topic_pairs = {(alias(topic[a]), alias(topic[b])) for b in NODES for a in pred[b] if topic[a] != topic[b]}
toy_pairs = set()
def toy_closure(t, seen=None):
    seen = set() if seen is None else seen
    for p in TOY[t]:
        if p not in seen: seen.add(p); toy_closure(p, seen)
    return seen
for t in TOY:
    for p in toy_closure(t): toy_pairs.add((p, t))

# 7. outputs
src = (HERE / "traces.py").read_bytes() + (HERE / "build.py").read_bytes()
if DERIVED: src += (HERE / "derived" / "routes.json").read_bytes()
build_id = hashlib.sha256(src).hexdigest()[:12]
order = sorted(NODES, key=lambda q: (depth[q], list(NODES).index(q)))
items = {}
for q in order:
    for i, it in NODES[q]["items"].items():
        items[item_id(q, i)] = dict(node=q, kind="gate", format=NODES[q]["format"], params=it["params"],
                                    example=it["example"], status="certified" if route_source[item_id(q, i)] == "enumerated" else "provisional",
                                    routes={r: flat(s) for r, s in it["routes"].items()} if route_source[item_id(q, i)] == "hand"
                                    else {r: [x for x in s if not isinstance(x, (tuple, list))] for r, s in it["routes"].items()})
dag = {
    "schema": "mastery-dag/1",
    "subject": "grade4",
    "built": build_id,
    "base": BASE,
    "units": {u: dict(title=v["title"], role=v["role"], caption=v["caption"]) for u, v in UNITS.items()},
    "topics": {t: [q for q in order if alias(topic[q]) == t] for t in TOY},
    "nodes": [dict(id=q, title=NODES[q]["title"], topic=alias(topic[q]), newUnit=NODES[q]["claim"],
                   prereqs=prereqs[q], components=sorted(forced_units[q]),
                   gate=[item_id(q, i) for i in NODES[q]["items"]], lesson=[], target=NODES[q]["target"])
              for q in order],
    "items": items,
    "edges": [list(e) for e in red],
}
(HERE / "dag.json").write_text(json.dumps(dag, indent=1, ensure_ascii=False) + "\n")

n_comp = [q for q in NODES if NODES[q]["claim"] is None]
cert = sum(1 for v in route_source.values() if v == "enumerated")
out = ["# 4th-grade DAG: build report", "", f"Generated by `build.py` (build `{build_id}`). Do not edit by hand.", "",
       f"Nodes: {len(NODES)} ({len(NODES) - len(n_comp)} introduce one unit each, {len(n_comp)} composition-only: {', '.join(f'`{q}`' for q in n_comp)}).",
       f"Units: {len(UNITS)}. Base operations: {len(BASE)}.",
       f"Edges: {len(edges)} certified calls, {len(red)} covering edges after transitive reduction; "
       f"{sum(len(R[a]) for a in NODES)} ordered pairs in the closure. Cycles: {cycles or 'none'}.",
       f"Shape: longest chain {max(levels)} nodes, width {width}, {len(levels[1])} sources.",
       f"Gate items: {len(route_source)}; routes certified by enumerating the real interface: {cert}; on hand traces (provisional): {len(route_source) - cert}.", "",
       "One new unit per node: " + ("every node passes." if not any("introduces" in e for e in errors) else "FAILS, see errors."),
       "Lesson availability: " + ("every node passes." if not unavailable else "FAILS: " + ", ".join(unavailable)), ""]
if errors: out += ["## Errors", ""] + [f"- {e}" for e in errors] + [""]
out += ["## Levels (longest chain of prerequisites ending at the node)", ""]
for k in sorted(levels):
    out.append(f"{k}. " + ", ".join(f"`{q}`" for q in sorted(levels[k], key=list(NODES).index)))
out += ["", "## Nodes", "", "| node | topic | new unit | prerequisites (covering) | components (forced units) |", "|---|---|---|---|---|"]
for q in order:
    out.append(f"| `{q}` | {alias(topic[q])} | {('`' + NODES[q]['claim'] + '`') if NODES[q]['claim'] else '(composition)'} | "
               f"{', '.join(f'`{a}`' for a in prereqs[q]) or 'none'} | {', '.join(sorted(forced_units[q]))} |")
out += ["", "## Covering edges", ""] + [f"- `{a}` → `{b}`" for a, b in red]
out += ["", "## Against the simulator's toy graph (topic level, transitive)", "",
        "The toy graph was written by hand before the procedure existed; it is not evidence. "
        "A topic pair is in the DAG when some node of the first topic precedes some node of the second.", "",
        "In the toy graph but not implied by containment:", ""]
out += [f"- {a} → {b}" for a, b in sorted(toy_pairs - topic_pairs)] or ["- none"]
out += ["", "Implied by containment but not in the toy graph:", ""]
out += [f"- {a} → {b}" for a, b in sorted(topic_pairs - toy_pairs)] or ["- none"]
(HERE / "report.md").write_text("\n".join(out) + "\n")
print("\n".join(out[4:12]))
if errors:
    print("\n".join(errors)); sys.exit(1)
