"""Procedure P's constructions (note 15 §7.3, §7.16, §7.17, §7.18; note 56).

Subject-free. Every value procedure P determines from earlier artefacts is
computed here, by the one function that implements its rule, and is never
written by hand. A subject's tools call these functions to write their
files; `procedure/check.py` calls the same functions on the stored sources
and compares, so the check reproduces the construction instead of
implementing the rule a second time (note 56 §2).

  signature(proc)         the subject's productions, with B derived from the
                          gestures (B = G, note 43 Q1; note 15 §7.15 item 6)
  port_table(P), fits(..) the sort of carrier each input port takes, as data
                          the item compiler reads (note 69 §5)
  rows(bank, P)           each (problem, method)'s step types (Σ_D's sources)
  split(rows, P, merges)  the atoms: one per step type, plus only the merges
                          supplied with a stopping certificate (§7.3 step 3,
                          §7.17 item 2)
  anchor_order(...)       the order of the atoms and an anchor per atom,
                          sampled problems first, written single-step anchors
                          only where missing (§7.3 step 4); a computed
                          decision by note 77 rule 3
  decision_inputs(..)     the input tuples each computed decision takes on
                          the bank (note 77)
  finite_units(..)        each step with a declared finite input domain: the
                          best skill-free rate of any posing of it, and
                          whether it is a unit at all (note 137)
  joint_best(...)         the joint selection of §7.18 rule 11
  enumerated_support(fam) every parameter θ of a finite declared set (§7.18
                          rule 12)
  cells_from_cuts(...)    a box partition of the declared ranges (integer or real), from cut
                          points: covering and disjoint by construction
  far(a, b)               how different two stored problems (or step inputs) are: the distance a
                          pool is chosen by, farthest first (P §7.3 step 1, §7.18 rule 12)

A construction refuses (ConstructionError) when its inputs cannot yield a
valid artefact; it never writes a partial or failing one.
"""
import functools
import importlib.util, itertools, json, math, pathlib

ROLES_NEVER_MERGED = {"execute", "infer", "recognize"}
ROLES_MERGEABLE = {"choose", "scope"}   # §7.17 item 2: only choices and scopes merge


class ConstructionError(Exception):
    pass


# ---------------------------------------------------------------- the signature and B

def base_of(productions):
    """B = G: exactly the productions an interface gesture performs directly (note 43 Q1)."""
    return {k for k, p in productions.items() if p.get("gesture")}


def signature(proc):
    """Load content/<subject>/procedure/productions.py with BASE derived from the gestures.

    A subject may bind BASE = construct.base_of(PRODUCTIONS) for its own tools; any other value is
    a second, hand-written copy of a derived set and is refused."""
    path = pathlib.Path(proc) / "productions.py"
    spec = importlib.util.spec_from_file_location("productions", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    derived = base_of(mod.PRODUCTIONS)
    declared = getattr(mod, "BASE", None)
    if declared is not None and set(declared) != derived:
        extra, missing = sorted(set(declared) - derived), sorted(derived - set(declared))
        raise ConstructionError(
            f"Base: BASE is derived from the gestures (note 43 Q1), but productions.py declares a different set "
            f"(declared without a gesture: {extra}; gestures not declared: {missing}). "
            f"Bind BASE = {{k for k, p in PRODUCTIONS.items() if p.get('gesture')}} or delete it.")
    decision_declarations(mod.PRODUCTIONS)
    mod.BASE = derived
    for name in ("READERS", "CHECKERS"):
        if not hasattr(mod, name):
            setattr(mod, name, set() if name == "READERS" else {})
    return mod


# ---------------------------------------------------------------- computed decisions (note 77)

def computed_decision(prod):
    """A `choose` production with a `run`: its run computes the correct option from the inputs, so it is
    typed by its production id (role, goal, feature, option set) and the option picked is its result
    (note 77 rule 1). Method choices and picks among rival productions have no such run (rule 2)."""
    return isinstance(prod, dict) and prod.get("role") == "choose" and "run" in prod


def _key(x):
    return json.dumps(x, sort_keys=True, ensure_ascii=False)


def decision_declarations(productions):
    """Refuse what note 77 §5 rules out in the declarations alone: a computed decision that also declares
    `picks` (one production stands for the whole test, so the option is its result, not its key), a
    `domain` on any other production, and a declared domain that is not a finite list of input tuples on
    each of which `in_bounds` holds and `run` returns (rule 3, review 5 T1)."""
    errs = []
    for k, p in sorted(productions.items()):
        if not isinstance(p, dict):
            continue
        if computed_decision(p) and "picks" in p:
            errs.append(f"{k} has a run and picks: a computed decision is one production keyed by its feature, and the "
                        "option it picks is its result (note 77 rule 1, §5); drop `picks` and merge the productions of "
                        "the same test into one")
        if "domain" not in p:
            continue
        if "run" not in p:
            errs.append(f"{k} declares a domain, but only a production with a run takes one (note 77 rule 3, note 137)")
            continue
        dom = p["domain"]
        if not isinstance(dom, (list, tuple)) or not dom or not all(isinstance(v, (list, tuple)) for v in dom):
            errs.append(f"{k}: domain must be a non-empty list of input tuples (note 77 rule 3)")
            continue
        for v in dom:
            v = list(v)
            try:
                ok = p["in_bounds"](v) if "in_bounds" in p else True
            except Exception:  # a bound that raises does not admit the tuple
                ok = False
            if not ok:
                errs.append(f"{k}: domain tuple {v} is outside its in_bounds (note 77 rule 3)")
                continue
            try:
                p["run"](v)
            except Exception as e:
                errs.append(f"{k}: run fails on domain tuple {v} ({type(e).__name__}: {e}) (note 77 rule 3)")
    if errs:
        raise ConstructionError("Decision: " + "; ".join(errs))


def decision_inputs(bank, P):
    """{production: [input tuple, ...]} for every computed-decision step on the given problems' traces, in
    bank order: the values its inputs take there (a given, an earlier step's result, '#k' a component of
    a list). This is the Θ the bank shows (note 77 rule 3 step 2). Pass the sampled bank, not written
    anchors. Refuses an input it cannot resolve to a stored value."""
    out = {}
    for q in bank:
        for tr in q.get("traces") or []:
            res = {}
            for st in tr.get("steps") or []:
                prod = P.PRODUCTIONS.get(st.get("rule"))
                if computed_decision(prod):
                    vals = []
                    for ref in st.get("inputs") or []:
                        ref, _, comp = str(ref).partition("#")
                        kind, _, name = ref.partition(":")
                        if kind == "given" and name in (q.get("givens") or {}):
                            v = q["givens"][name]
                        elif kind == "step" and name in res:
                            v = res[name]
                        else:
                            raise ConstructionError(f"Decision: {q.get('id')}/{tr.get('method')} step {st.get('id')} input "
                                                    f"{ref} is not a given or an earlier step, so its value is not stored")
                        if comp:
                            if not (comp.isdigit() and isinstance(v, list) and int(comp) < len(v)):
                                raise ConstructionError(f"Decision: {q.get('id')} step {st.get('id')} input {ref}#{comp} names no component")
                            v = v[int(comp)]
                        vals.append(v)
                    out.setdefault(st["rule"], []).append(vals)
                if "id" in st:
                    res[st["id"]] = st.get("result")
    return out


def decision_units(aof, P, inputs):
    """For each atom that is one computed decision: its outcomes on the bank, its Θ for a written anchor
    (the bank's input tuples, then the declared domain's, without repeats) and whether it is constant
    (no declared domain and one outcome on the bank: committed on the trace but not a unit, rule 3
    step 3). Refuses a declared domain whose outcomes omit one the bank shows (rule 3)."""
    steps = {}
    for t, a in aof.items():
        steps.setdefault(a, []).append(t)
    out = {}
    for a, ts in steps.items():
        if len(ts) != 1 or not computed_decision(P.PRODUCTIONS.get(ts[0])):
            continue
        t = ts[0]
        prod = P.PRODUCTIONS[t]
        if inputs is None:
            raise ConstructionError(f"Anchor: {a} is a computed decision (note 77), so anchor_order needs the bank's "
                                    "inputs: pass inputs=construct.decision_inputs(sampled bank, P)")
        seen = list(inputs.get(t) or [])
        outcomes = {_key(prod["run"](list(v))) for v in seen}
        dom = [list(v) for v in prod.get("domain") or []]
        if dom:
            missing = outcomes - {_key(prod["run"](v)) for v in dom}
            if missing:
                raise ConstructionError(f"Decision: {t}'s declared domain omits outcomes the bank shows: "
                                        f"{sorted(missing)} (note 77 rule 3)")
        if dom and len(outcomes | {_key(prod["run"](v)) for v in dom}) < 2:
            # rule 4: a Θ that gives the decision one outcome is not evidence for it and cannot be its gate
            raise ConstructionError(f"Decision: {t}'s declared domain and the bank give it one outcome only, so no "
                                    "anchor over them separates (note 77 rules 3-4); declare a domain on which its "
                                    "run gives every option, or none")
        theta, keys = [], set()
        for v in seen + dom:
            if _key(v) not in keys:
                keys.add(_key(v))
                theta.append(list(v))
        out[a] = {"step": t, "outcomes": outcomes, "theta": theta, "constant": not dom and len(outcomes) <= 1}
    return out


def guess_bound():
    """MAX_GUESS, the bound on a posing's skill-free pass rate, from the one place it is defined
    (interfaces/src/engine/presentation.ts)."""
    src = (pathlib.Path(__file__).resolve().parents[1] / "interfaces/src/engine/presentation.ts").read_text()
    return float(_re.search(r"export const MAX_GUESS = ([0-9.]+);", src).group(1))


def finite_units(aof, P, bound, inputs=None):
    """Note 137. For each atom that is one step type whose production computes its result (`run`) and declares
    its whole input domain (`domain`): holding the domain's answers is holding the step (note 135 §2), so
    recall is not a skill-free strategy, and the best a player without the step does on any posing is to
    know how many of each result it holds and guess which members have which. That passes a posing of the
    tuples S with 1 / (|S|! / Π_o n_o(S)!), least at S = the whole domain (adding a tuple never lowers the
    count). So the step's best posing is its whole domain, `rate` = Π_o n_o! / |V|!, and where rate > bound
    no posing certifies it: it is not a unit (`local`), and stays on the traces as local work of every
    gate where it occurs (P §7.14 item 3). Refuses a domain with a tuple outside in_bounds, or one that
    omits a tuple the bank shows (`inputs`, for computed decisions)."""
    import math
    steps = {}
    for t, a in aof.items():
        steps.setdefault(a, []).append(t)
    out = {}
    for a, ts in steps.items():
        prod = P.PRODUCTIONS.get(ts[0]) if len(ts) == 1 else None
        if not isinstance(prod, dict) or "run" not in prod or not prod.get("domain"):
            continue
        dom = [list(v) for v in prod["domain"]]
        ok = prod.get("in_bounds") or (lambda v: True)
        bad = [v for v in dom if not ok(v)]
        if bad:
            raise ConstructionError(f"Finite: {ts[0]}'s declared domain holds {bad[:3]}, outside its bounds (note 137)")
        keys = {_key(v) for v in dom}
        gone = [v for v in (inputs or {}).get(ts[0], []) if _key(list(v)) not in keys]
        if gone:
            raise ConstructionError(f"Finite: {ts[0]}'s declared domain omits {gone[:3]}, which the bank shows: "
                                    "a declared domain is the step's whole domain (note 137)")
        counts = {}
        for v in dom:
            o = _key(prod["run"](v))
            counts[o] = counts.get(o, 0) + 1
        rate = math.prod(math.factorial(n) for n in counts.values()) / math.factorial(len(dom))
        out[a] = {"step": ts[0], "domain": dom, "rate": rate, "local": rate > bound}
    return out


# ---------------------------------------------------------------- port sorts (note 69 §§4-5)
#
# Every production declares, as data, the sort of carrier each input port takes, so that the item
# compiler can compute the legal bindings from the display (note 69 §4 rule 1) instead of from the
# traces. The subject supplies
#
#   PRODUCTIONS[id]["ports"] = [signature, ...]     one or more; a step fits if it fits one
#       signature = [token, ...]                    one per port, in input order
#       token = "<sort>"                            one input of the sort
#             | "<sort>:<r1>|<r2>..."               one input of the sort whose refinement is listed
#             | "<sort>{lo,hi}"                     lo to hi inputs of the sort (hi None: any number)
#             | "<sort>*"                           one or more, last token only
#   PRODUCTIONS[id]["extras"] = n  (optional)       inputs after the first n are the step builder's,
#                                                   not ports a learner binds
#   SORTS = {sort: callable(value) -> bool}         membership of a value in a sort
#   REFINE = {sort: callable(value) -> str}         a value's refinement, for sorts used with ":"
#
# The grammar is the one Book I's productions already stored (note 57 R3), made subject-free.

import re as _re

_TOKEN = _re.compile(r"^(?P<sort>[A-Za-z][\w.-]*)(?::(?P<ref>[^{}*]+))?(?P<rep>\*|\{(?P<lo>\d+),(?P<hi>\d+|None)\})?$")


def parse_token(tok):
    """(sort, refinements or None, lo, hi) for a port token; hi None is unbounded."""
    if isinstance(tok, str):
        return _parse_token(tok)
    return _parse_token_once(tok)


@functools.lru_cache(maxsize=None)
def _parse_token(tok):
    """parse_token of a string: a pure function of it, so parsed once (the translation's counts parse
    the same few tokens millions of times)."""
    return _parse_token_once(tok)


def _parse_token_once(tok):
    m = _TOKEN.match(tok) if isinstance(tok, str) else None
    if not m:
        raise ConstructionError(f"Ports: {tok!r} is not a port token (<sort>, <sort>:<r>|..., <sort>{{lo,hi}} or <sort>*)")
    ref = frozenset(m["ref"].split("|")) if m["ref"] else None
    if m["rep"] == "*":
        return m["sort"], ref, 1, None
    if m["rep"]:
        lo, hi = int(m["lo"]), (None if m["hi"] == "None" else int(m["hi"]))
        if hi is not None and hi < lo:
            raise ConstructionError(f"Ports: {tok!r} takes at most fewer than at least")
        return m["sort"], ref, lo, hi
    return m["sort"], ref, 1, 1


def port_table(P, require_all=True):
    """The port declaration as data: {'sorts': [...], 'productions': {id: {'ports': [[token...]...],
    'extras': n or None}}}. Refuses a production without ports (when require_all), an undeclared sort,
    a refinement on a sort with no REFINE, a '*' before the last token, and a signature whose length
    cannot equal the production's arity. This is what the item compiler reads (note 69 §5)."""
    sorts = getattr(P, "SORTS", None) or {}
    refine = getattr(P, "REFINE", None) or {}
    errs, out = [], {}
    if not isinstance(sorts, dict) or not all(callable(v) for v in sorts.values()):
        raise ConstructionError("Ports: SORTS must map each sort name to a membership test, callable(value) -> bool")
    for k, p in sorted(P.PRODUCTIONS.items()):
        sigs = p.get("ports")
        if sigs is None:
            if require_all:
                errs.append(f"'{k}' declares no ports")
            continue
        if not isinstance(sigs, list) or not sigs or not all(isinstance(s, list) for s in sigs):
            errs.append(f"'{k}' ports must be a non-empty list of signatures, each a list of tokens")
            continue
        ex = p.get("extras")
        for sig in sigs:
            try:
                parsed = [parse_token(t) for t in sig]
            except ConstructionError as e:
                errs.append(f"'{k}': {e}")
                continue
            for i, (srt, ref, lo, hi) in enumerate(parsed):
                if srt not in sorts:
                    errs.append(f"'{k}' port sort '{srt}' is not in SORTS")
                if ref is not None and srt not in refine:
                    errs.append(f"'{k}' refines sort '{srt}', which has no REFINE")
                if hi is None and lo == 1 and sig[i].endswith("*") and i != len(sig) - 1:
                    errs.append(f"'{k}' has '{sig[i]}' before its last port")
            ar = p.get("arity")
            if ar is not None and ex is None:
                lo_n = sum(t[2] for t in parsed)
                hi_n = None if any(t[3] is None for t in parsed) else sum(t[3] for t in parsed)
                if ar < lo_n or (hi_n is not None and ar > hi_n):
                    errs.append(f"'{k}' has arity {ar}, but its signature {sig} takes {lo_n} to {hi_n} inputs")
        out[k] = {"ports": sigs, "extras": ex}
    if errs:
        raise ConstructionError("Ports (note 69 §5: the sort of carrier each input port takes, as data): " + "; ".join(dict.fromkeys(errs))
                                + ". Declare PRODUCTIONS[id]['ports'] = [[<sort token> per input]] and SORTS = {sort: membership test} "
                                  "in productions.py (procedure/construct.py, 'port sorts').")
    return {"sorts": sorted(sorts), "productions": out}


def fits(P, rule, vals):
    """Do the inputs vals fit one of the production's signatures (note 69 §4 rule 1)? The inputs after
    the production's `extras` may be left to the step builder."""
    p = P.PRODUCTIONS[rule]
    sorts, refine, ex = getattr(P, "SORTS", {}), getattr(P, "REFINE", {}), p.get("extras")

    def one(tok, x):
        srt, ref, _, _ = tok
        if not sorts[srt](x):
            return False
        return ref is None or refine[srt](x) in ref

    def go(i, toks):
        if not toks:
            return i == len(vals) or (ex is not None and i == ex)
        tok, rest = toks[0], toks[1:]
        _, _, lo, hi = tok
        top = len(vals) - i if hi is None else min(hi, len(vals) - i)
        n = 0
        while n < lo:
            if i + n >= len(vals) or not one(tok, vals[i + n]):
                return False
            n += 1
        while True:
            if go(i + n, rest):
                return True
            if n >= top or not one(tok, vals[i + n]):
                return False
            n += 1

    return any(go(0, [parse_token(t) for t in sig]) for sig in p.get("ports") or [])


def sorts_of(P, v):
    """The sorts a value is in, each with its refinement (productions.py SORTS and REFINE): what a port
    token is matched against (note 69 §4 rule 1). Empty when it is in none."""
    S, R = getattr(P, "SORTS", {}), getattr(P, "REFINE", None) or {}
    return [[k, R[k](v) if k in R else None] for k, f in S.items() if f(v)]


def judge(P, rule, vals, result):
    """One act of `rule` on its actual inputs `vals` with the result `result`, judged as the step check
    judges a trace step (check.py, §7.16 rules 2 and 12): "right" when the production gives the result
    (its `run`, or its `check` for a decision whose option set is open), "wrong" when it does not, "out"
    when the inputs are outside its arity, ports or bounds (an act there carries no evidence, note 79
    §2.2), None for an unregistered rule. The game runs this same function on every act a player makes
    (decision 2026-12-01 "Items are playgrounds, not replays of one stored method", rule 2)."""
    prod = P.PRODUCTIONS.get(rule)
    if prod is None:
        return None
    ar = prod.get("arity")
    if ar is not None and ar != len(vals):
        return "out"
    if "ports" in prod and getattr(P, "SORTS", None) is not None and not fits(P, rule, vals):
        return "out"
    try:
        if "in_bounds" in prod and not prod["in_bounds"](vals):
            return "out"
        if "run" in prod:
            return "right" if prod["run"](vals) == result else "wrong"
        if "check" in prod:
            return "right" if prod["check"](vals, result) else "wrong"
    except (TypeError, ValueError, IndexError, KeyError, ZeroDivisionError, AttributeError):
        # a production applied to values of the wrong shape (a player's own pick) is outside its ports
        return "out"
    return None


# ---------------------------------------------------------------- Σ_D and the split (§7.3 step 3)

def step_types(steps, P):
    """The step types a trace uses: calls as their callee node, a supposition as the step of
    supposing plus its argument's steps (note 51), base steps excluded."""
    out = []
    for s in steps:
        if s.get("kind") == "suppose":
            for t in ["suppose"] + step_types(s.get("expansion") or [], P):
                if t not in out:
                    out.append(t)
        elif s.get("kind") == "call":
            t = "node:" + s["node"]
            if t not in out:
                out.append(t)
        elif s.get("rule") not in P.BASE and s.get("rule") not in out:
            out.append(s.get("rule"))
        if isinstance(s.get("pick"), dict):
            # note 54 C2: a pick among rival results is its own step type, keyed by goal and option
            t = f"pick:{s['pick'].get('goal')}:{s.get('rule')}"
            if t not in out:
                out.append(t)
    return out


def rows(bank, P):
    """{'<problem>/<method>': [step types in order of first use]} over the given bank problems."""
    out = {}
    for q in bank:
        for t in q.get("traces") or []:
            out[f"{q['id']}/{t.get('method', '?')}"] = step_types(t.get("steps") or [], P)
    return out


def sigma(rws):
    return sorted({x for ts in rws.values() for x in ts if not x.startswith("node:")})


def split(rws, P, merges=()):
    """The atoms. Every step type of Σ_D is its own atom, named by the step type, except the blocks
    in `merges` ({'id', 'steps', 'certificate'}), which stand only if they meet §7.3 step 3: no
    execution, inference or recognition (§7.17 item 2), equal supports in the bank, and a stopping
    certificate (§7.4 (A))."""
    sig = sigma(rws)
    atoms, seen = {}, {}
    for m in merges:
        a, steps, cert = m.get("id"), list(m.get("steps") or []), str(m.get("certificate", "")).strip()
        if len(steps) < 2:
            raise ConstructionError(f"Split: merge {a} has fewer than two step types")
        for s in steps:
            if s not in sig:
                raise ConstructionError(f"Split: merge {a} names step type {s}, which no stored trace uses")
            if s in seen:
                raise ConstructionError(f"Split: step type {s} is in two merges ({seen[s]}, {a})")
            seen[s] = a
        roles = {P.PRODUCTIONS.get(s, {}).get("role") for s in steps}
        if roles - ROLES_MERGEABLE:
            raise ConstructionError(f"Split: merge {a} merges a step whose role is not choose or scope "
                                    f"({sorted(map(str, roles - ROLES_MERGEABLE))}); only choices and scopes merge (§7.15 item 9, §7.17 item 2)")
        supports = {frozenset(r for r, ts in rws.items() if s in ts) for s in steps}
        if len(supports) > 1:
            raise ConstructionError(f"Split: merge {a} merges step types the bank already separates")
        if not cert:
            raise ConstructionError(f"Split: merge {a} has no stopping certificate (§7.4 (A); §7.17 item 2)")
        if a in atoms or a in sig:
            raise ConstructionError(f"Split: merge id {a} collides with another atom")
        atoms[a] = {"steps": steps, "certificate": cert}
    for s in sig:
        if s not in seen:
            atoms[s] = {"steps": [s]}
    return {"atoms": dict(sorted(atoms.items()))}


def atom_of(split_record):
    return {s: a for a, blk in split_record["atoms"].items() for s in blk["steps"]}


# ---------------------------------------------------------------- anchors (§7.3 step 4)

def anchor_order(rws, aof, write, P, inputs=None, support=None, bound=None):
    """Order the atoms so that each has an anchor: a bank problem whose atoms are that atom plus
    earlier ones. Sampled problems are used first: in each round, every atom that some (problem,
    method) row isolates on top of the atoms already placed is placed, in order of first use
    (row order, then position on the trace). When no row isolates a new atom, an anchor is written
    where it is missing: write(atom, row, step_type) must return the id of a single-step bank
    problem for that atom, made from the row with the fewest atoms not yet placed (ties: row
    order), and its first such atom on the trace.

    A written problem whose atoms are not that atom plus atoms already placed is refused.

    An atom that is one computed decision (note 77 rule 3; `inputs` from decision_inputs) is placed by
    three steps. (1) A sampled row anchors it only if support(atom, row, placed) returns the outcomes the
    row's family's certified support gives the decision, restricted to the parameters where the trace's
    atoms are the decision plus placed ones, and those include every outcome its run returns on the bank;
    support None, or returning None (no function computes the restriction), moves on to the next row.
    (2) Otherwise it gets a written anchor, the family step:<production> over Θ: the bank's input tuples
    plus the declared domain, set on the written problem as 'theta' (a different stored 'theta' is
    refused). (3) With no declared domain and one outcome on the bank it is constant: committed on the
    trace, not a unit, so it is neither ordered nor anchored and no row waits for it.

    An atom with a declared finite domain that no posing certifies (finite_units, note 137) is not a unit
    either ('local'), and is handled as a constant one; one that a posing certifies gets its whole domain
    as 'theta' on its written anchor, where it has one.
    Returns {'order': [...], 'anchors': {atom: problem id}, 'written': [atoms], 'problems': [written problems],
    'constant': [atoms], 'local': [atoms]}."""
    keys = list(rws)
    dec = decision_units(aof, P, inputs)
    fin = finite_units(aof, P, guess_bound() if bound is None else bound, inputs)
    local = sorted(a for a, d in fin.items() if d["local"])
    constant = sorted(a for a, d in dec.items() if d["constant"])
    gone = set(constant) | set(local)
    arows = {}
    for k in keys:
        seq = []
        for t in rws[k]:
            a = aof.get(t)
            if a is not None and a not in seq and a not in gone:
                seq.append(a)
        arows[k] = seq
    atoms = sorted(set(aof.values()) - gone)
    first_use = {}
    for i, k in enumerate(keys):
        for j, a in enumerate(arows[k]):
            first_use.setdefault(a, (i, j))
    for a in atoms:
        if a not in first_use:
            raise ConstructionError(f"Anchor: atom {a} occurs on no trace")
    order, anchors, written, placed, problems = [], {}, [], set(), []

    def separates(a, k):
        """Note 77 rule 3 step 1: a sampled row anchors a decision only if its restricted support gives
        every outcome the bank shows."""
        if a not in dec:
            return True
        got = support(a, k, frozenset(placed)) if support is not None else None
        return got is not None and dec[a]["outcomes"] <= {_key(x) for x in got}

    while len(placed) < len(atoms):
        new = {}
        for k in keys:
            rest = [a for a in arows[k] if a not in placed]
            if len(rest) == 1 and rest[0] not in new and separates(rest[0], k):
                new[rest[0]] = k.split("/")[0]
        if new:
            for a in sorted(new, key=lambda a: first_use[a]):
                order.append(a)
                placed.add(a)
                anchors[a] = new[a]
            continue
        open_ = sorted((k for k in keys if any(a not in placed for a in arows[k])),
                       key=lambda k: (len([a for a in arows[k] if a not in placed]), keys.index(k)))
        for k, a in ((k, a) for k in open_ for a in arows[k] if a not in placed):
            t = next(t for t in rws[k] if aof.get(t) == a)
            got = write(a, k, t)
            if got is not None and a in dec:
                # note 77 rule 3 step 2: the written decision anchor's Θ is constructed here, never typed
                if "theta" in got and got["theta"] != dec[a]["theta"]:
                    raise ConstructionError(f"Anchor: the problem written for {a} stores a theta that is not the bank's "
                                            "input tuples plus the declared domain (note 77 rule 3 step 2)")
                got["theta"] = dec[a]["theta"]
            if got is not None and a in fin and a not in dec:
                # note 137: a finite step's posing is its whole domain (a decision's Θ above already holds it)
                if "theta" in got and got["theta"] != fin[a]["domain"]:
                    raise ConstructionError(f"Anchor: the problem written for {a} stores a theta that is not its declared domain (note 137)")
                got["theta"] = fin[a]["domain"]
            if got is not None:
                bad = [b for q in [got] for tr in q.get("traces") or [] for x in step_types(tr.get("steps") or [], P)
                       for b in [aof.get(x)] if b != a and b not in placed]
                if bad or a not in {aof.get(x) for tr in got.get("traces") or [] for x in step_types(tr.get("steps") or [], P)}:
                    raise ConstructionError(f"Anchor: the problem written for {a} is not an anchor of it "
                                            f"(atoms not placed before it: {sorted(set(map(str, bad)))[:5]})")
                anchors[a] = got["id"]
                problems.append(got)
                written.append(a)
                order.append(a)
                placed.add(a)
                break
        else:
            raise ConstructionError(f"Anchor: no atom left can be anchored: no sampled problem isolates one and the subject "
                                    f"writes no single-step problem for any of {sorted(set(atoms) - placed)[:5]}")
    return {"order": order, "anchors": anchors, "written": written, "problems": problems, "constant": constant, "local": local}


# ---------------------------------------------------------------- translation: joint selection (§7.18 rule 11)

def _e(c, key="e"):
    """A candidate's least evidence over its required commits (note 91 rule 1). `e` null means the type
    has no required commit under this template, every commit being free: the least over an empty set,
    +inf, so it never limits the build. A null e must list the free commits it stands for."""
    e = c.get(key)
    if e is None:
        if not c.get("free_commits"):
            raise ConstructionError(f"Translate: candidate {c.get('mode')}/{c.get('template')} records no {key} and no "
                                    "free_commits; e is null only when every commit is free, each listed (note 91 rule 1)")
        return float("inf")
    return e


def _feasible(c):
    """Rule 8's feasibility, on the declared law (note 78: 'rule 8's feasibility is unchanged'), over the
    required commits only (note 91 rule 1). A candidate that records `e_declared` is feasible by it; `e`
    is rule 4's ranking value."""
    return _e(c, "e_declared" if "e_declared" in c else "e") > 0


def _carriers(tys):
    """C (note 81 rule 7): the distinct response carriers of the build, each board, tray, option set and
    field counted once however many types and families use it. Each type candidate names its carrier;
    null names none: a drop onto the item's own objects (its cards, gaps, chart places) is a place on
    the method's own object, the skill's knowledge and not an interface rule (note 81 §3)."""
    miss = sorted(r for r, c in tys.items() if "carrier" not in c or c["carrier"] is not None and not str(c["carrier"]).strip())
    if miss:
        raise ConstructionError(f"Translate: type candidates without a 'carrier' ({miss[:5]}); rule 11's last "
                                "criterion counts them (note 81 rule 7); null names none")
    return len({c["carrier"] for c in tys.values()} - {None})


def _score(tys, lays):
    """§7.18 rule 11's order on a joint build (amended 2026-12-01) (types: rule -> candidate; layouts: family -> candidate)."""
    if not all(_feasible(c) for c in tys.values()):
        return None
    for l in lays.values():
        if any(tys[r]["template"] != t for r, t in (l.get("requires") or {}).items() if r in tys):
            return None
        if l.get("feasible") is False:
            return None
    # §7.18 rule 11 as amended 2026-12-01: every commit is a drag (rule 8); among feasible builds the
    # one that resists guessing best (largest least e = 1 - a/m), then the fewest distinct carriers
    if any(c["mode"] != "drag" for c in tys.values()):
        return None
    return (-min((_e(c) for c in tys.values()), default=0), _carriers(tys))


def _least_carriers(ok, rules, limit):
    """The types of least (C, code) when each rule may take any of ok[rule] (all tied on every earlier
    criterion), or "too many". Exact, by components: two rules are joined when some carrier other than
    null could be taken by both. C is the number of distinct carriers, and a carrier belongs to one
    component, so C is the sum of the components' C; the code is compared entry by entry in key order,
    and each entry belongs to one component, so the least code among the builds of least C is each
    component's least (if two builds differ first at a rule, its component decides; grade 4's record
    has 27 shared carriers but one per component, procedure-p review of the grade 4 record). Within a
    component, the search is over S, the set of its shared carriers that are used: given S, a rule takes
    a candidate whose carrier is in S or null if it has one, and otherwise one whose carrier no other
    rule can take; C = |S| + the rules of the second kind. "too many" when a component has more than
    `limit` subsets."""
    _carriers({r: c for r in rules for c in ok[r]})   # every candidate names its carrier
    takers = {}
    for r in rules:
        for c in ok[r]:
            if c["carrier"] is not None:
                takers.setdefault(c["carrier"], set()).add(r)
    shared_all = sorted(k for k, rs in takers.items() if len(rs) > 1)
    parent = {r: r for r in rules}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for k in shared_all:
        rs = sorted(takers[k])
        for r in rs[1:]:
            parent[find(r)] = find(rs[0])
    comps = {}
    for r in rules:
        comps.setdefault(find(r), []).append(r)
    out = {}
    for comp in sorted(comps.values()):
        shared = [k for k in shared_all if takers[k] <= set(comp)]
        if 2 ** len(shared) > limit:
            return "too many"
        best = None
        for n in range(len(shared) + 1):
            for S in itertools.combinations(shared, n):
                S = set(S)
                tys = {}
                for r in comp:
                    inS = [c for c in ok[r] if c["carrier"] is None or c["carrier"] in S]   # null adds nothing
                    own = [c for c in ok[r] if c["carrier"] is not None and len(takers[c["carrier"]]) == 1]
                    pool = inS or own
                    if not pool:
                        break
                    tys[r] = min(pool, key=lambda c: json.dumps([c["mode"], c["template"]]))
                else:
                    if {c["carrier"] for c in tys.values()} & set(shared) != S:
                        continue   # a carrier of S unused: a smaller S gives the same build
                    key = (_carriers(tys), json.dumps({r: [c["mode"], c["template"]] for r, c in sorted(tys.items())}, sort_keys=True))
                    if best is None or key < best[0]:
                        best = (key, tys)
        if best is None:
            return None
        out.update(best[1])
    return out


def _code(tys, lays):
    return json.dumps([{r: [c["mode"], c["template"]] for r, c in sorted(tys.items())},
                       {f: l["id"] for f, l in sorted(lays.items())}], sort_keys=True)


def joint_best(ct, cl, rules, fams, limit=1_000_000):
    """The least joint build under _score, ties by _code. Returns (key, types, layouts), None when no
    build is feasible, or "too many" when brute force is needed and exceeds the limit.

    §7.18 rule 11 as amended 2026-12-01: only drag candidates count (rule 8), and the order is the
    largest least e (guess resistance), then the fewest distinct carriers, then the type code; a layout
    is only checked for feasibility and the least id is taken. When no layout requires a template, types
    and layouts do not interact and each is decided directly (the bottleneck e* = the least over types of
    the best e within the type, then _least_carriers on the candidates with e >= e*);
    procedure/tests/test_check.py checks this against brute force."""
    if not any(l.get("requires") for f in fams for l in cl[f]):
        tys = {}
        ok = {r: [c for c in ct[r] if _feasible(c) and c["mode"] == "drag"] for r in rules}
        if any(not ok[r] for r in rules):
            return None
        if rules:
            e_star = min(max(_e(c) for c in ok[r]) for r in rules)
            tied = {r: [c for c in ok[r] if _e(c) >= e_star] for r in rules}
            tys = _least_carriers(tied, rules, limit)
            if tys == "too many" or tys is None:
                return tys
        okl = {f: [l for l in cl[f] if l.get("feasible") is not False] for f in fams}
        if any(not okl[f] for f in fams):
            return None
        lays = {f: min(okl[f], key=lambda l: json.dumps(l["id"])) for f in fams}
        sc = _score(tys, lays)
        return None if sc is None else ((sc, _code(tys, lays)), tys, lays)
    n = 1
    for r in rules:
        n *= len(ct[r])
    for f in fams:
        n *= len(cl[f])
    if n > limit:
        return "too many"
    return brute_best(ct, cl, rules, fams)


def brute_best(ct, cl, rules, fams):
    best = None
    for tchoice in itertools.product(*[ct[r] for r in rules]):
        tys = dict(zip(rules, tchoice))
        for lchoice in itertools.product(*[cl[f] for f in fams]):
            lays = dict(zip(fams, lchoice))
            sc = _score(tys, lays)
            if sc is None:
                continue
            key = (sc, _code(tys, lays))
            if best is None or key[0] < best[0][0] or (key[0] == best[0][0] and key[1] < best[0][1]):
                best = (key, tys, lays)
    return best


def select(candidates, rules, families):
    """The selected build written from the candidates (§7.18 rule 11): ({rule: {mode, template,
    min_evidence}}, {family: layout id}). Refuses when nothing is feasible or the menu is too large."""
    ct, cl = candidates.get("types", {}), candidates.get("layouts", {})
    missing = [r for r in rules if not ct.get(r)] + [f for f in families if not cl.get(f)]
    if missing:
        raise ConstructionError(f"Translate: no candidates recorded for {missing}")
    best = joint_best(ct, cl, sorted(rules), sorted(families))
    if best is None:
        raise ConstructionError("Translate: no recorded joint candidate is feasible (§7.18 rule 8)")
    if best == "too many":
        raise ConstructionError("Translate: the joint menu is too large for brute force; give a finite representation proved equivalent (§7.18 rule 11)")
    _, bt, bl = best
    return ({r: {"mode": c["mode"], "template": c["template"], "min_evidence": c["e"],
                 **({"free_commits": list(c["free_commits"])} if c.get("free_commits") else {})} for r, c in bt.items()},
            {f: l["id"] for f, l in bl.items()})


# ---------------------------------------------------------------- parameter supports (§7.18 rule 12)

class RealInterval:
    """A declared real range [lo, hi] ({"range": [lo, hi], "real": true}): uncountable, so it has no
    enumeration and is certified by cells only (§7.18 rule 12)."""
    def __init__(self, lo, hi):
        self.lo, self.hi = lo, hi

    def __eq__(self, other):
        return isinstance(other, RealInterval) and (self.lo, self.hi) == (other.lo, other.hi)

    def __repr__(self):
        return f"RealInterval({self.lo}, {self.hi})"


def param_domain(fam):
    """{name: list of values; None for an integer range without a bound; RealInterval for a real range}.
    A range is the integers in [lo, hi] unless it is declared {"range": [lo, hi], "real": true}, the
    reals in [lo, hi]. An integer range with a non-integer endpoint is refused, so a real range cannot
    be read as integers by omission. Refuses a parameter no certificate can cover."""
    dom = {}
    for k, v in (fam.get("params") or {}).items():
        if isinstance(v, dict) and "values" in v:
            dom[k] = list(v["values"])
        elif isinstance(v, dict) and "range" in v and len(v["range"]) == 2:
            lo, hi = v["range"]
            real = v.get("real", False)
            if real is not True and real is not False:
                raise ConstructionError(f"Translate: family {fam.get('id')} parameter {k} declares real={real!r}; it is true or false")
            if lo is not None and hi is not None and lo > hi:
                raise ConstructionError(f"Translate: family {fam.get('id')} parameter {k} has an empty range [{lo}, {hi}]")
            if real:
                dom[k] = RealInterval(lo, hi)
            elif any(e is not None and (isinstance(e, bool) or not isinstance(e, int)) for e in (lo, hi)):
                raise ConstructionError(f"Translate: family {fam.get('id')} parameter {k} range [{lo}, {hi}] has a non-integer "
                                        "endpoint; an integer range has integer endpoints, a real one is declared "
                                        "{'range': [lo, hi], 'real': true} (§7.18 rule 12)")
            else:
                dom[k] = None if lo is None or hi is None else list(range(lo, hi + 1))
        else:
            raise ConstructionError(f"Translate: family {fam.get('id')} parameter {k} is not declared as "
                                    "{'values': [...]} or {'range': [lo, hi]}, so no certificate can cover it (§7.18 rule 12)")
    return dom


def enumerated_support(fam, lost=()):
    """Every θ of the family's finite declared parameter set, less the lost ones, in a fixed order."""
    dom = param_domain(fam)
    names = sorted(dom)
    if any(not isinstance(dom[k], list) for k in names):
        raise ConstructionError(f"Translate: family {fam.get('id')} has an unbounded or real parameter; certify it by cells (§7.18 rule 12)")
    drop = {tuple(th.get(k) for k in names) for th in lost}
    return [dict(zip(names, t)) for t in itertools.product(*[dom[k] for k in names]) if t not in drop]


def cells_from_cuts(fam, cuts):
    """A partition of the declared ranges into boxes. cuts: {param: [c1 < c2 < ...]}, each cut the
    first value of a new cell along that parameter. The boxes are the product of the intervals, so
    they cover the declared set and are disjoint by construction; each box's representative is its
    least corner. Every parameter must be named (an uncut one has the single interval).
    Integer and listed axes give closed intervals [first, last] of their values. A real axis
    [lo, hi] cut at c1 < ... < ck gives [lo, c1), [c1, c2), ..., [ck, hi]: the cell's box holds the
    interval's ends and "upper_open" lists the parameters whose upper end the cell excludes (present
    only when some is), so the boxes are disjoint and cover [lo, hi], and the least corner lies in
    each."""
    dom = param_domain(fam)
    names = sorted(dom)
    if set(cuts) - set(names):
        raise ConstructionError(f"Translate: cuts name parameters the family does not declare: {sorted(set(cuts) - set(names))}")
    axes = []
    for k in names:
        vals = dom[k]
        cs = list(cuts.get(k, []))
        if cs != sorted(set(cs)):
            raise ConstructionError(f"Translate: cuts for {k} must be strictly increasing")
        if isinstance(vals, RealInterval):
            lo, hi = vals.lo, vals.hi
            if lo is None:
                raise ConstructionError(f"Translate: {k} has no least value, so no cell has a least corner to represent it (§7.18 rule 12)")
            if any(isinstance(c, bool) or not isinstance(c, (int, float)) for c in cs) or any(c <= lo for c in cs) \
                    or hi is not None and any(c >= hi for c in cs):
                raise ConstructionError(f"Translate: cut {cs} for {k} is not an inner value of its real range [{lo}, {hi}] "
                                        "(each cut starts a new cell and every cell has positive width, so lo < cut < hi)")
            pts = [lo] + cs + [hi]
            axes.append([(pts[i], pts[i + 1], i < len(pts) - 2) for i in range(len(pts) - 1)])
        elif vals is None:
            lo, hi = fam["params"][k]["range"]
            if lo is not None and any(c <= lo for c in cs) or hi is not None and any(c > hi for c in cs):
                raise ConstructionError(f"Translate: cut {cs} for {k} is not an inner value of its range [{lo}, {hi}] "
                                        "(each cut starts a new cell, so lo < cut <= hi)")
            if lo is None:
                raise ConstructionError(f"Translate: {k} has no least value, so no cell has a least corner to represent it (§7.18 rule 12)")
            pts = [lo] + cs + [None]
            axes.append([(pts[i], (pts[i + 1] - 1) if pts[i + 1] is not None else hi, False) for i in range(len(pts) - 1)])
        else:
            ordered = sorted(vals)
            if any(c not in ordered or c == ordered[0] for c in cs):
                raise ConstructionError(f"Translate: cut {cs} for {k} is not an inner value of its declared set")
            starts = [ordered[0]] + cs
            ends = [ordered[ordered.index(c) - 1] for c in cs] + [ordered[-1]]
            axes.append([(a, b, False) for a, b in zip(starts, ends)])
    cells = []
    for i, box in enumerate(itertools.product(*axes)):
        b = {k: [iv[0], iv[1]] for k, iv in zip(names, box)}
        cell = {"id": f"c{i + 1}", "box": b, "representative": {k: iv[0] for k, iv in b.items()}}
        upper_open = [k for k, iv in zip(names, box) if iv[2]]
        if upper_open:
            cell["upper_open"] = upper_open
        cells.append(cell)
    return cells


# ---------------------------------------------------------------- the pool's distance (§7.3 step 1)

def far(a, b):
    """How different two problems (or step inputs) are: the log distance between numbers, summed over the
    parts of a list or of a problem's givens, and 1 for any other difference (a word, a missing part).
    A pool is its sampled problems and candidates chosen farthest first by it (§7.18 rule 12; decision
    2026-12-02 "A pool is chosen, not drawn")."""
    if a == b:
        return 0.0
    if isinstance(a, dict) and isinstance(b, dict):
        return sum(far(a.get(k), b.get(k)) if k in a and k in b else 1.0 for k in set(a) | set(b))
    if isinstance(a, list) and isinstance(b, list) and len(a) == len(b):
        return sum(far(x, y) for x, y in zip(a, b))
    if isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool) and not isinstance(b, bool):
        return abs(math.log1p(abs(a)) - math.log1p(abs(b)))
    return 1.0
