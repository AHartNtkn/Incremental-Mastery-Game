"""The DAG from containment in execution (note 15 §7.13-7.15).

Gates are whole problems with no supplied work. A gate is a set of items;
each item has admitted routes. A gate certifies the union over its items of
the calls common to all of that item's routes (§7.15 item 2).

Nodes and dedicated gates (§7.14 item 3, role-neutral per §7.15 item 3):
- a tool is the node of the problem that provides it;
- an authored problem whose only new unit is one atom is that atom's
  dedicated gate (choice and scope steps included);
- an execute/infer/recognize step with no such problem gets a generated
  single-step gate, marked provisional until realized (review P7).
Steps that always occur together (equal occurrence support) are one atom.

Calls (§7.15 item 4): a contiguous stretch of a route that matches an
admitted route of a provider problem is a call of that problem, whether or
not the tool token is used. Declared menus add negative judgments (§7.15
item 5). Every node must introduce at most one new unit (§7.15 item 1).
Run from the repo root: python3 content/euclid-book1/containment.py
"""
import pathlib as _pl, sys as _sys
_sys.path.insert(0, str(_pl.Path(__file__).resolve().parents[2] / "procedure"))
from guard import require_procedure_p
require_procedure_p(_pl.Path(__file__).resolve().parent)   # blocked until Book I is rebuilt under P (README)
import pathlib, runpy, collections, json
HERE = pathlib.Path(__file__).parent
T = runpy.run_path(str(HERE / "traces.py"))
REG, BASE, menu_checks = T["REGISTRY"], T["BASE"], T["with_menu_checks"]
P = {q: v for q, v in T["PROBLEMS"].items() if not v.get("practice")}   # practice items are not nodes
PROVIDES = {"tool.equilateral": "equilateral-on-segment", "tool.cut": "cut-off-from-greater",
            "tool.bisect_angle": "bisect-angle", "tool.copy": "copy-segment-to-point",
            "tool.copy_angle": "copy-angle", "tool.parallel": "parallel-through-point",
            "infer.equilateral": "equilateral-on-segment"}   # the tool's statement move belongs to its contract

def admitted(q):
    mask = set(P[q].get("gate_mask", []))
    return {r: menu_checks(seq) for r, seq in P[q]["routes"].items() if not set(seq) & mask}
ROUTES = {q: admitted(q) for q in P}
# Realized gates from the interfaces thread (derived/routes.json): exhaustive enumeration of the real
# interface replaces the hand routes of that gate. Unfinished enumerations leave the hand routes.
DERIVED = json.loads((HERE / "derived" / "routes.json").read_text()) if (HERE / "derived" / "routes.json").exists() else {}
def engine_events(seq):
    """Menu decision events from the engine: choose[X] followed by judge-not[Y]... becomes one choice keyed
    by the selected rule and the menu class (§7.10 item 3). A shelf pick does not grade the judge-not events."""
    out, i = [], 0
    while i < len(seq):
        x = seq[i]
        if x.startswith("choose[") and "|" in x:        # engine token choose[X|sorted menu]
            # One node per selected option (note 15 §7.15 item 13): the key is the pick, and the menu is a
            # distraction field. Callers' menus are collected so the gate can be built at their union.
            sel, menu = x[7:x.index("|")], x[x.index("|") + 1:-1].split(",")
            tok = f"choose[{sel}]"
            REG.setdefault(tok, dict(role="choose", inputs=(), output=sel, goal=REG.get(sel, {}).get("output", "?")))
            MENU_SEEN.setdefault(tok, []).append(set(menu))
            out.append(tok); i += 1; continue
        if x.startswith("choose["):
            sel, j, menu = x[7:-1], i + 1, [x[7:-1]]
            while j < len(seq) and seq[j].startswith("judge-not["): menu.append(seq[j][10:-1]); j += 1
            tok = f"choose[{sel}|{','.join(sorted(menu))}]"
            REG.setdefault(tok, dict(role="choose", inputs=(), output=sel, goal=REG.get(sel, {}).get("output", "?")))
            out.append(tok)        # the judge-not events give the menu class only (note 15 §7.15 item 5)
            i = j
        else: out.append(x); i += 1
    return out
MENU_SEEN, MENU_NEED, MENU_GATE = {}, {}, {}
for _g in list(DERIVED):
    _v = DERIVED[_g]
    MENU_SEEN.clear()
    _v["routes"] = {r: engine_events(seq) for r, seq in _v.get("routes", {}).items()}
    if _g.startswith("gate:choose[") and "|" in _g:      # a choice gate: record the menu it was realized at
        _n = "gate:choose[" + _g[12:_g.index("|")] + "]"
        MENU_GATE[_n] = set(_g[_g.index("|") + 1:-1].split(","))
        DERIVED[_n] = DERIVED.pop(_g)
    else:
        for _t, _ms in MENU_SEEN.items(): MENU_NEED.setdefault(_t, set()).update(*_ms)
REALIZED = {g for g, v in DERIVED.items() if v.get("exhausted") and v.get("routes")}
# a choice gate realized at a smaller menu than some caller presents does not cover that caller
SHORT_MENU = {g: sorted(MENU_NEED.get(g[5:], set()) - MENU_GATE[g]) for g in MENU_GATE if MENU_NEED.get(g[5:], set()) - MENU_GATE[g]}
REALIZED -= set(SHORT_MENU)
for g in REALIZED:
    if g in P: ROUTES[g] = {r: menu_checks(seq) for r, seq in DERIVED[g]["routes"].items()}
ITEM = {q: {r: P[q].get("item_of", {}).get(r, "item") for r in P[q]["routes"]} for q in P}

def contract_calls(seq, q):
    """Replace stretches matching a provider's admitted route by a call token (longest first)."""
    pats = sorted(((tuple(rt), h) for h in PROVIDES.values() if h != q for rt in ROUTES[h].values() if len(rt) > 1),
                  key=lambda t: -len(t[0]))
    seq = [x for x in seq if x != "op.mark"]
    out, i = [], 0
    while i < len(seq):
        for pat, h in pats:
            pat = tuple(x for x in pat if x != "op.mark")      # hand traces predate the explicit mark move
            if tuple(x for x in seq[i:i + len(pat)]) == pat: out.append("call:" + h); i += len(pat); break
        else: out.append(seq[i]); i += 1
    return out
CR = {q: {r: contract_calls(seq, q) for r, seq in rs.items()} for q, rs in ROUTES.items()}

# atoms: non-base, non-call steps grouped by identical occurrence support
support = collections.defaultdict(set)
for q, rs in CR.items():
    for r, seq in rs.items():
        for x in seq:
            if x not in BASE and not x.startswith("call:"): support[x].add((q, r))
atom_of = {}
for x, sup in support.items():
    # only choice/scope steps that always co-occur are merged; executions, inferences and recognitions
    # each get their own gate (merging them by co-occurrence in the bank is an artefact, interfaces thread)
    atom_of[x] = x if REG[x]["role"] not in ("choose", "scope") else min(
        y for y, s2 in support.items() if s2 == sup and REG[y]["role"] in ("choose", "scope"))

node = {x: PROVIDES[x] for x in support if x in PROVIDES}
def units(seq):
    return {atom_of[x] for x in seq if x not in BASE and not x.startswith("call:") and x not in PROVIDES}
def assign(a, q):
    for x in support:
        if atom_of[x] == a and x not in node: node[x] = q
def has_node(a): return any(x in node for x in support if atom_of[x] == a)
# 1. authored problems whose routes hold exactly one unit: that unit's dedicated gate
for q, rs in CR.items():
    us = [units(seq) for seq in rs.values()]
    if all(len(u) == 1 for u in us) and len(set.union(*us)) == 1: assign(next(iter(us[0])), q)
# 2. remaining execute/infer/recognize atoms: generated single-step gates (provisional)
generated = set()
for x in sorted(support):
    if x not in node and REG[x]["role"] in ("execute", "infer", "recognize"):
        node[x] = "gate:" + atom_of[x]; generated.add(node[x])
# 3. choice and scope atoms: an authored problem whose only unit without a node is that atom, on every route
changed = True
while changed:
    changed = False
    for q, rs in sorted(CR.items(), key=lambda t: (sum(map(len, t[1].values())), t[0])):
        open_units = [{a for a in units(seq) if not has_node(a)} for seq in rs.values()]
        if all(len(u) == 1 for u in open_units) and len(set.union(*open_units)) == 1:
            a = next(iter(open_units[0]))
            # A choice's minimal gate grades only the pick, the recognitions it needs and the inference the
            # commit performs (note 15 §7.15 item 13). A larger problem is not its dedicated gate: the
            # choice gets a generated gate instead, so it does not bring the host's content (note 35, L3).
            if a.startswith("choose[") and not all(
                    u == a or u == REG[a]["output"] or REG[u]["role"] == "recognize" for seq in rs.values() for u in units(seq)):
                continue
            assign(a, q); changed = True
# 4. choice atoms left without an authored gate: generated single-choice gates
for x in sorted(support):
    if x not in node and x.startswith("choose["):
        node[x] = "gate:" + atom_of[x]; generated.add(node[x])
local = sorted({atom_of[x] for x in support if x not in node})

nodes = sorted(set(P) | generated)
def calls(seq, q):
    out = {s[5:] for s in seq if s.startswith("call:")}
    out |= {node[x] for x in seq if x in node}
    return out - {q}
need = {q: [calls(seq, q) for seq in rs.values()] for q, rs in CR.items()}
for g in generated:
    need[g] = [calls(contract_calls(menu_checks(seq), g), g) for seq in DERIVED[g]["routes"].values()] if g in REALIZED else [set()]
certified = {}
for q in nodes:
    if q in generated: certified[q] = set.intersection(*need[q]); continue
    by_item = collections.defaultdict(list)
    for r, seq in CR[q].items(): by_item[ITEM[q].get(r, "item")].append(calls(seq, q))
    certified[q] = set().union(*[set.intersection(*v) for v in by_item.values()])
edges = {(a, q) for q in nodes for a in certified[q]}

succ = collections.defaultdict(set)
for a, b in edges: succ[a].add(b)
def reach(a):
    seen, st = set(), [a]
    while st:
        for b in succ[st.pop()]:
            if b not in seen: seen.add(b); st.append(b)
    return seen
R = {a: reach(a) for a in nodes}
pred = {b: {a for a in nodes if b in R[a]} for b in nodes}
cyc = [a for a in nodes if a in R[a]]
red = sorted((a, b) for a, b in edges if not any(b in R[c] for c in succ[a] if c != b))
depth = {}
def d(n):
    if n not in depth: depth[n] = 1 + max([d(a) for a, b in edges if b == n], default=0)
    return depth[n]
match = {}
def aug(u, seen):
    for v in R[u]:
        if v in seen: continue
        seen.add(v)
        if v not in match or aug(match[v], seen): match[v] = u; return True
    return False
width = len(nodes) - sum(aug(u, set()) for u in nodes)
levels = collections.defaultdict(list)
for n in nodes: levels[d(n)].append(n)

# lesson availability and one new unit per node, on a witness route
report_units, unavailable, bundling, composition = {}, [], [], []
for q in nodes:
    if q in generated: report_units[q] = 1; continue
    ok = [seq for seq in CR[q].values() if calls(seq, q) <= pred[q]]
    if not ok: unavailable.append(q); continue
    best = min(({a for a in units(seq) if all(node.get(x) in (None, q) for x in support if atom_of[x] == a)} for seq in ok), key=len)
    report_units[q] = len(best)
    if len(best) > 1: bundling.append((q, sorted(best)))
    if not best: composition.append(q)

# move cap for gates with a palette mask (§7.12 item 6): d+ on admitted routes, d- on masked routes fully expanded
def cost(seq, depth=0):
    c = 0
    for x in seq:
        if x in BASE: continue
        if x in PROVIDES and depth < 5:
            c += min(cost(r, depth + 1) for r in P[PROVIDES[x]]["routes"].values())
        else: c += 1
    return c
caps = []
for q in P:
    m = set(P[q].get("gate_mask", []))
    if m:
        dp = min(cost(seq) for seq in ROUTES[q].values())
        dm = min(cost([y for y in menu_checks(seq)]) for seq in P[q]["routes"].values() if set(seq) & m)
        caps.append((q, sorted(m), dp, dm))
prov = sum(1 for a, b in red if a in generated and a not in REALIZED)

out = ["# The DAG from containment in execution (note 15 §7.13-7.15)", "", "Generated by `containment.py`.", "",
       f"Nodes: {len(nodes)} = {len(P)} authored problems + {len(generated)} generated single-step gates.",
       f"Edges: {len(edges)} certified call edges, {len(red)} after transitive reduction; {sum(len(R[a]) for a in nodes)}"
       f" ordered pairs in the closure of {len(nodes)*(len(nodes)-1)}. Cycles: {cyc or 'none'}.",
       f"Shape: longest chain {max(levels)} nodes, width {width}, {len(levels[1])} sources.",
       f"Realized by enumerating the interface (derived/routes.json): {', '.join(sorted(REALIZED & set(nodes))) or 'none'}.",
       f"Realized but called by no gate (not DAG nodes): {', '.join(sorted(REALIZED - set(nodes))) or 'none'}.",
       "Choice gates realized at a smaller menu than a caller presents (provisional until rebuilt at the union): "
       + ("; ".join(f"`{g}` lacks {', '.join(m)}" for g, m in SHORT_MENU.items()) or "none") + ".",
       f"Provisional (review P7): {len(generated - REALIZED)} of {len(generated)} generated gates unrealized; {prov} of {len(red)} covering edges start at one.",
       f"Authored gates still on hand-written routes (edges into them uncertified): {len(set(P) - REALIZED)} of {len(P)}; "
       f"{sum(1 for a, b in red if b in P and b not in REALIZED)} of {len(red)} covering edges end at one.", "",
       "Lesson availability: " + (", ".join(f"`{q}` fails" for q in unavailable) or "every node passes") + ".",
       "One new unit per node: " + ("; ".join(f"`{q}` introduces {len(u)} ({', '.join(u)})" for q, u in bundling) or "every node passes") + ".",
       "Composition-only nodes (no new unit; the lesson teaches only the combination): "
       + (", ".join(f"`{q}`" for q in composition) or "none") + ".",
       "Steps with no gate anywhere (none should remain): " + (", ".join(f"`{a}`" for a in local) or "none") + ".", ""]
for q, m, dp, dm in caps:
    out.append(f"Move cap for `{q}` (masks {', '.join(m)}): d+ = {dp}, d- = {dm}; cap b = {dp} gives d+ <= b < d-: {dp <= dp < dm}.")
out += ["", "## Dedicated gates of choice and scope atoms", ""]
for x in sorted(support):
    if REG[x]["role"] in ("choose", "scope") and x in node: out.append(f"- `{x}` → `{node[x]}`")
out += ["", "## Levels", ""]
for k in sorted(levels):
    out.append(f"{k}. " + ", ".join(f"`{n}`" for n in sorted(levels[k])))
out += ["", "## Covering edges", ""] + [f"- `{a}` → `{b}`" for a, b in red]
out += ["", "## Called on only some routes (not edges)", ""]
for q in P:
    extra = set().union(*need[q]) - certified[q]
    if extra: out.append(f"- `{q}`: " + ", ".join(f"`{x}`" for x in sorted(extra)))
(HERE / "containment_report.md").write_text("\n".join(out) + "\n")
print("\n".join(out[:16]))
