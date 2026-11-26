"""Procedure P compliance check (note 15 §7.3, §7.16; note 39 S4).

Subject-free. A build of any subject's skill graph must pass this before
anything is built on its units. It fails unless the units trace back to
procedure P run on stored, step-checked worked solutions:

  1. Sample   domain/ exists (note 39 S4): sources.csv, items.csv,
              families.json; every in-scope item row names a family.
  2. Trace    bank/*.json: every bank problem names a family, and every
              trace is a §7.16 worked solution: each step records its
              inputs, one registered production, its result and its reason;
              the step check runs the production on the recorded inputs
              (rules 2 and 12); decisions record options and the deciding
              feature; calls carry the callee's trace as their expansion
              (rule 8); readings are declared (rule 9); the last result
              passes the family's checker.
  3. Split    split.json partitions exactly the non-base step types that
              occur in the traces (Σ_D). A block of several step types
              needs equal occurrence supports in the bank and a stopping
              certificate (§7.17 item 2); executions, inferences and
              recognitions are never merged (§7.15 item 9).
  4. Anchor   anchors.json gives an order of the atoms and, for each atom,
              a bank problem whose atom set is that atom plus earlier ones.
  Base       B is exactly the productions the player performs directly with
              an interface gesture (note 15 §7.15 item 6; note 43 Q1): every
              base production names its gesture, and every production that
              names a gesture is base.
  Units       every unit a published dag.json names is an atom of split.json.
  5. Translate (only with --stage translate; note 15 §7.18, from the
              resolution of problem 38) translation.json records the build:
              published instrument conventions; declared media that are
              registered productions and not choices, recognitions,
              inferences or scope steps; exactly one mode (drag or entry)
              and one template of that mode per step type used in the
              traces; positive evidence at every type; and, for every
              in-scope family, a layout and a certified parameter support.
              The entry set 𝒯 is printed; it is an output of the build.
              Joint selection (§7.18 rule 11): the recorded candidates are
              enumerated jointly and the selected build must be the least
              under the rule's lexicographic order and tie rule.
              Parameter certificates (§7.18 rule 12): 'enumerated' must list
              every θ of the declared finite parameter set (or record the
              lost ones); 'cells' must partition the declared ranges into
              boxes, each with a representative inside and a proof file.

The subject supplies its productions as Python in procedure/productions.py:

  PRODUCTIONS = {id: dict(role=..., arity=n or None,
                          run=callable(inputs) -> result        # executable
                          or check=callable(inputs, result) -> bool,
                          in_bounds=callable(inputs) -> bool,   # optional
                          gesture="<interface gesture id>")}    # direct primitives only
  BASE = set of production ids that are base (performed, not taught);
         must equal the set of productions that name a gesture
  READERS = set of declared free readers (note 15 §7.12 item 8)
  CHECKERS = {checker name: callable(givens, params, result) -> bool}; a checker
             that takes `family` and `steps` keywords also receives the family's
             declaration and the trace (so the goal comes from the declaration)
  POSITIONAL_FACTS = optional set of fact kinds that state positions (note 52);
             such a fact may be an input only as a scope's supposition (arg:0)

Usage:  python3 procedure/check.py content/<subject> [--stage translate]
        Steps 1-4 must pass before the translation is built; interfaces
        and their gates require --stage translate.
Exit 0 when compliant, 1 otherwise, with every failure listed.
"""
import csv, importlib.util, inspect, itertools, json, pathlib, sys

ROLES_NEVER_MERGED = {"execute", "infer", "recognize"}
ROLES_NEVER_MEDIUM = {"choose", "recognize", "infer", "scope"}
CONVENTIONS = ("carriers", "readers", "drag_templates", "field_templates", "canvas",
               "error_model", "able_law", "blind_law", "bounds")


def load_productions(path):
    spec = importlib.util.spec_from_file_location("productions", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _score(tys, lays):
    """§7.18 rule 11's order on a joint build (types: rule -> candidate; layouts: family -> candidate)."""
    if any(c.get("e", 0) <= 0 for c in tys.values()):
        return None
    for l in lays.values():
        if any(tys[r]["template"] != t for r, t in (l.get("requires") or {}).items() if r in tys):
            return None
        if l.get("feasible") is False:
            return None
    drags = sum(1 for c in tys.values() if c["mode"] == "drag")
    fields = sum(1 for c in tys.values() if c["mode"] == "entry")
    return (sum(l.get("auxiliary_families", 0) for l in lays.values()), -drags, fields,
            -min(c["e"] for c in tys.values()),
            max((l.get("medium_commits", 0) for l in lays.values()), default=0),
            max((l.get("sentences", 0) for l in lays.values()), default=0),
            sum(l.get("cert_cost", 0) for l in lays.values()))


def _code(tys, lays):
    return json.dumps([{r: [c["mode"], c["template"]] for r, c in sorted(tys.items())},
                       {f: l["id"] for f, l in sorted(lays.items())}], sort_keys=True)


def joint_best(ct, cl, rules, fams, limit=1_000_000):
    """The least joint build under _score, ties by _code. Returns (key, types, layouts), None when no
    build is feasible, or "too many" when brute force is needed and exceeds the limit.

    When no layout requires a template, types and layouts do not interact: the order is
    (aux[L], drags[T], fields[T], min e[T], max commits[L], max sentences[L], cert[L], code T, code L),
    and the least of a product of independent sets in such an order is the least T with the least L.
    Each component is then decided exactly: per-type choices for drags and fields (every type with a
    feasible drag takes one), the minimum e as a bottleneck (e* = the least over types of the best e
    within the type's mode; then any candidate with e ≥ e*), per-family choices for the sums and
    bottlenecks for the maxima in order, and per-entry least codes (the code is compared entry by entry
    in key order, so its least is the per-entry least). procedure/tests/test_check.py checks this against
    brute force."""
    if not any(l.get("requires") for f in fams for l in cl[f]):
        tys = {}
        ok = {r: [c for c in ct[r] if c.get("e", 0) > 0] for r in rules}
        if any(not ok[r] for r in rules):
            return None
        for r in rules:
            mode = "drag" if any(c["mode"] == "drag" for c in ok[r]) else "entry"
            ok[r] = [c for c in ok[r] if c["mode"] == mode]
        if rules:
            e_star = min(max(c["e"] for c in ok[r]) for r in rules)
            for r in rules:
                tys[r] = min((c for c in ok[r] if c["e"] >= e_star), key=lambda c: json.dumps([c["mode"], c["template"]]))
        okl = {f: [l for l in cl[f] if l.get("feasible") is not False] for f in fams}
        if any(not okl[f] for f in fams):
            return None
        for f in fams:
            a = min(l.get("auxiliary_families", 0) for l in okl[f])
            okl[f] = [l for l in okl[f] if l.get("auxiliary_families", 0) == a]
        for key in ("medium_commits", "sentences"):
            if fams:
                bound = max(min(l.get(key, 0) for l in okl[f]) for f in fams)
                for f in fams:
                    okl[f] = [l for l in okl[f] if l.get(key, 0) <= bound]
        lays = {}
        for f in fams:
            c = min(l.get("cert_cost", 0) for l in okl[f])
            lays[f] = min((l for l in okl[f] if l.get("cert_cost", 0) == c), key=lambda l: json.dumps(l["id"]))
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


class Checker:
    def __init__(self, subject, stage="units"):
        self.root = pathlib.Path(subject)
        self.stage = stage
        self.entry_types = None
        self.proc = self.root / "procedure"
        self.errors = []

    def fail(self, msg):
        self.errors.append(msg)

    # ---- step 1: the domain (note 39 S4)
    def domain(self):
        d = self.proc / "domain"
        for f in ("sources.csv", "items.csv", "families.json"):
            if not (d / f).exists():
                self.fail(f"Sample: {d / f} is missing (note 39 S4: the domain is stored before any trace)")
        if self.errors:
            return {}
        fams = json.loads((d / "families.json").read_text())
        fams = {f["id"]: f for f in fams}
        for fid, f in fams.items():
            for k in ("givens", "requested", "params", "checker"):
                if k not in f:
                    self.fail(f"Sample: family {fid} has no '{k}'")
        with open(d / "items.csv", newline="") as fh:
            rows = list(csv.DictReader(fh))
        if not rows:
            self.fail("Sample: items.csv has no item rows")
        for r in rows:
            if str(r.get("in_scope", "")).strip().lower() in ("1", "true", "yes", "y"):
                if r.get("family", "") not in fams:
                    self.fail(f"Sample: in-scope item {r.get('source')}/{r.get('item')} names no family in families.json")
        return fams

    # ---- step 2: traces (§7.16 rules 1, 2, 8–12)
    def steps_ok(self, where, steps, env, P, scope_inputs=None, scope_figure=None):
        """Check a list of steps. env: values visible by reference. Returns the step results by id.
        scope_figure: inside a supposition (note 51 N1), the scope's own figure; then only
        arg:, fig: and earlier steps of the same expansion may be inputs."""
        res = {}
        for i, st in enumerate(steps):
            sid = st.get("id", f"#{i}")
            at = f"{where} step {sid}"
            for k in ("id", "rule", "inputs", "result", "reason"):
                if k not in st:
                    self.fail(f"Trace: {at} has no '{k}' (§7.16 rule 1)")
            if any(k not in st for k in ("rule", "inputs", "result")):
                continue
            if not str(st.get("reason", "")).strip() or st.get("reason") == st["rule"]:
                self.fail(f"Trace: {at} has no reason in the learner's terms (§7.16 rule 1)")
            vals = []
            for ref in st["inputs"]:
                ref, _, comp = str(ref).partition("#")
                kind, _, name = ref.partition(":")
                n0 = len(vals)
                if scope_figure is not None and kind not in ("arg", "fig", "step"):
                    self.fail(f"Trace: {at} input '{ref}' comes from outside the supposition; carry it in as an input of the scope (note 51 N1)")
                    vals.append(None)
                elif kind == "fig" and scope_figure is not None and name in scope_figure:
                    vals.append(scope_figure[name])
                elif kind == "given" and name in env["given"]:
                    vals.append(env["given"][name])
                elif kind == "step" and name in res:
                    vals.append(res[name])
                elif kind == "arg" and scope_inputs is not None and name.isdigit() and int(name) < len(scope_inputs):
                    vals.append(scope_inputs[int(name)])
                elif kind == "read":
                    reader, _, what = name.partition(":")
                    if reader not in P.READERS:
                        self.fail(f"Trace: {at} reads with undeclared reader '{reader}' (§7.16 rule 9; §7.12 item 8)")
                        vals.append(None)
                    elif what not in env["given"]:
                        self.fail(f"Trace: {at} reads '{what}', which is not displayed among the givens")
                        vals.append(None)
                    else:
                        vals.append(env["given"][what])
                else:
                    self.fail(f"Trace: {at} input '{ref}' is not a given, an earlier step or a declared reading (§7.16 rules 1, 9)")
                    vals.append(None)
                if comp and len(vals) > n0 and vals[-1] is not None:
                    # '#k': one displayed cell of a structured value (a digit in its column,
                    # a numerator). Reading a cell that is on display is a free reading (§7.16 rule 9).
                    v = vals[-1]
                    if comp.isdigit() and isinstance(v, list) and int(comp) < len(v):
                        vals[-1] = v[int(comp)]
                    elif comp.isdigit() and isinstance(v, dict) and isinstance(v.get("facts"), list) \
                            and int(comp) < len(v["facts"]):
                        # a construction's result: a new point with the facts it carries
                        vals[-1] = v["facts"][int(comp)]
                    else:
                        self.fail(f"Trace: {at} input '{ref}#{comp}' names no component of that value")
                        vals[-1] = None
                v = vals[-1] if len(vals) > n0 else None
                if isinstance(v, list) and v and isinstance(v[0], str) and v[0] in getattr(P, "POSITIONAL_FACTS", ()) \
                        and not (kind == "arg" and name == "0" and scope_figure is not None):
                    # note 52 P2-P3: a fact about positions stands for the figure only as
                    # the supposition of a scope; everywhere else positions are read
                    self.fail(f"Trace: {at} takes the positional fact {v} as an input; only a scope's supposition (arg:0) may stand for the figure (note 52)")
            kind = st.get("kind", "op")
            if kind == "suppose":
                exp, fig, sup = st.get("expansion"), st.get("figure"), st.get("supposed")
                if not isinstance(exp, list) or not exp or not isinstance(fig, dict) or sup is None:
                    self.fail(f"Trace: {at} is a supposition without its supposed fact, figure and expansion (note 51 N1)")
                else:
                    sub = self.steps_ok(f"{at} supposition", exp, env, P, scope_inputs=[sup] + vals, scope_figure=fig)
                    lastp = P.PRODUCTIONS.get(exp[-1].get("rule"), {})
                    if not lastp.get("contradiction"):
                        self.fail(f"Trace: {at} supposition does not end in a contradiction rule (note 51 N2)")
                    if st["result"] != ["not", sup]:
                        self.fail(f"Trace: {at} result is not the negation of the supposed fact (note 51 N3)")
                res[st["id"]] = st["result"]
                continue
            if kind == "call":
                exp = st.get("expansion")
                if not st.get("node") or not isinstance(exp, list) or not exp:
                    self.fail(f"Trace: {at} is a call without its node and the callee's trace as expansion (§7.16 rule 8)")
                else:
                    sub = self.steps_ok(f"{at} expansion", exp, env, P, scope_inputs=vals)
                    last = exp[-1].get("id")
                    if last in sub and sub[last] != st["result"]:
                        self.fail(f"Trace: {at} result differs from its expansion's last result (§7.16 rule 8)")
                res[st["id"]] = st["result"]
                continue
            prod = P.PRODUCTIONS.get(st["rule"])
            if prod is None:
                self.fail(f"Trace: {at} rule '{st['rule']}' is not a registered production (§7.16 rule 12)")
                res[st["id"]] = st["result"]
                continue
            if "free" in st and not (isinstance(st["free"], str) and st["free"].strip()):
                self.fail(f"Trace: {at} marks a free pick without naming its class of equivalent witnesses (§7.12 item 3)")
            if "pick" in st:
                pk = st["pick"]
                menu = pk.get("menu") if isinstance(pk, dict) else None
                if not isinstance(menu, list) or len(menu) < 2 or st["rule"] not in menu or not str(pk.get("goal", "")).strip():
                    self.fail(f"Trace: {at} records a pick without a goal and a menu of at least two that holds its rule (note 54 C1)")
                elif pk.get("complete") is False:
                    self.fail(f"Trace: {at} pick menu was not computed to the end; an outstanding obligation (note 54 C3)")
            if kind == "decision":
                opts = st.get("options")
                if not isinstance(opts, list) or len(opts) < 2 or not str(st.get("feature", "")).strip():
                    self.fail(f"Trace: {at} is a decision without at least two options and the deciding feature (§7.16 rule 1)")
                elif st["result"] not in opts:
                    self.fail(f"Trace: {at} decides an option it does not list")
            if None not in vals:
                ar = prod.get("arity")
                if ar is not None and ar != len(vals):
                    self.fail(f"Trace: {at} gives {len(vals)} inputs to '{st['rule']}', whose ports take {ar} (§7.16 rule 12)")
                elif "in_bounds" in prod and not prod["in_bounds"](vals):
                    self.fail(f"Trace: {at} inputs are outside the bounds of '{st['rule']}' (§7.16 rule 12)")
                elif "run" in prod:
                    if prod["run"](vals) != st["result"]:
                        self.fail(f"Trace: {at} result does not follow from its inputs by '{st['rule']}' (§7.16 rule 2)")
                elif "check" in prod:
                    if not prod["check"](vals, st["result"]):
                        self.fail(f"Trace: {at} result does not follow from its inputs by '{st['rule']}' (§7.16 rule 2)")
                else:
                    self.fail(f"Trace: production '{st['rule']}' can be neither run nor checked (§7.16 rule 2)")
            res[st["id"]] = st["result"]
        return res

    def bank(self, fams, P):
        rows = {}
        files = sorted((self.proc / "bank").glob("*.json")) if (self.proc / "bank").exists() else []
        if not files:
            self.fail("Trace: procedure/bank/ has no problems (P step 2 reads the sampled bank)")
        for f in files:
            q = json.loads(f.read_text())
            qid = q.get("id", f.stem)
            if q.get("family") not in fams:
                self.fail(f"Trace: problem {qid} names no family of the domain (P step 1 comes first)")
                continue
            traces = q.get("traces") or []
            if not traces:
                self.fail(f"Trace: problem {qid} has no stored worked solution (§7.16 rule 1)")
            env = {"given": q.get("givens", {})}
            for t in traces:
                where = f"{qid}/{t.get('method', '?')}"
                steps = t.get("steps") or []
                if not steps:
                    self.fail(f"Trace: {where} has no steps")
                    continue
                res = self.steps_ok(where, steps, env, P)
                # a subject whose rules read a figure declares what a step must have drawn
                for msg in dict.fromkeys(getattr(P, "figure_findings", lambda g, s: [])(env["given"], steps)):
                    self.fail(f"Trace: {where} {msg} (§7.16 rule 1: what a step speaks of is on the figure, and drawing it is a step)")
                fam = fams[q["family"]]
                chk = P.CHECKERS.get(fam["checker"])
                last = steps[-1].get("id")
                if chk is None:
                    self.fail(f"Trace: family {q['family']} checker '{fam['checker']}' is not defined")
                elif last in res and not chk(env["given"], q.get("params", {}), res[last], **(
                        {"family": fam, "steps": steps} if "family" in inspect.signature(chk).parameters else {})):
                    self.fail(f"Trace: {where} final result fails the family's checker ✓ (§7.16 rule 2)")
                # row (problem, method): the step types it uses, calls counted as the callee node;
                # the steps of a supposition's argument are steps the learner takes (note 51)
                def kinds(sts):
                    out = set()
                    for s in sts:
                        if s.get("kind") == "suppose":
                            out.add("suppose")      # supposing the contrary is itself a step taken
                            out |= kinds(s.get("expansion") or [])
                        elif s.get("kind") == "call":
                            out.add("node:" + s["node"])
                        elif s.get("rule") not in P.BASE:
                            out.add(s.get("rule"))
                        if isinstance(s.get("pick"), dict):
                            # note 54 C2: the choice is its own step type, keyed by goal and option
                            out.add(f"pick:{s['pick'].get('goal')}:{s.get('rule')}")
                    return out
                rows[where] = kinds(steps)
        return rows

    # ---- step 3: split, step 4: anchors
    def split(self, rows, P):
        p = self.proc / "split.json"
        if not p.exists():
            self.fail("Split: procedure/split.json is missing (P step 3)")
            return {}
        atoms = json.loads(p.read_text())["atoms"]
        sigma = set().union(*rows.values()) if rows else set()
        sigma = {x for x in sigma if not x.startswith("node:")}
        seen = {}
        for a, blk in atoms.items():
            for s in blk["steps"]:
                if s in seen:
                    self.fail(f"Split: step type {s} is in two atoms ({seen[s]}, {a})")
                seen[s] = a
                if s not in sigma:
                    self.fail(f"Split: atom {a} names step type {s}, which no stored trace uses (units come only from traces)")
            if len(blk["steps"]) > 1:
                sup = {s: frozenset(r for r, ts in rows.items() if s in ts) for s in blk["steps"]}
                if len(set(sup.values())) > 1:
                    self.fail(f"Split: atom {a} merges step types the bank already separates")
                if not str(blk.get("certificate", "")).strip():
                    self.fail(f"Split: atom {a} merges {len(blk['steps'])} step types without a stopping certificate (§7.4 (A); §7.17 item 2)")
                roles = {P.PRODUCTIONS.get(s, {}).get("role") for s in blk["steps"]}
                if roles & ROLES_NEVER_MERGED:
                    self.fail(f"Split: atom {a} merges an execution, inference or recognition (§7.15 item 9)")
        for s in sorted(sigma - set(seen)):
            self.fail(f"Split: step type {s} occurs in the traces but is in no atom")
        return {s: a for s, a in seen.items()}

    def anchors(self, rows, atom_of):
        p = self.proc / "anchors.json"
        if not p.exists():
            self.fail("Anchor: procedure/anchors.json is missing (P step 4)")
            return
        an = json.loads(p.read_text())
        order = an.get("order", [])
        atoms = set(atom_of.values())
        if set(order) != atoms or len(order) != len(atoms):
            self.fail("Anchor: the order must list every atom exactly once")
        pos = {a: i for i, a in enumerate(order)}
        for a in order:
            q = an.get("anchors", {}).get(a)
            row_ids = [r for r in rows if r.split("/")[0] == q]
            if not row_ids:
                self.fail(f"Anchor: atom {a} has no anchor problem in the bank")
                continue
            ok = False
            for r in row_ids:
                A = {atom_of[s] for s in rows[r] if s in atom_of}
                if a in A and all(pos.get(b, 1e9) < pos[a] for b in A - {a}):
                    ok = True
            if not ok:
                self.fail(f"Anchor: {q} is not an anchor of {a} (its other atoms must all come earlier)")

    # ---- step 5: translation into hands-on items (note 15 §7.18)
    def used_rules(self):
        used = set()
        def walk(steps):
            for st in steps:
                if st.get("kind") == "call":
                    walk(st.get("expansion") or [])
                elif st.get("rule"):
                    used.add(st["rule"])
        for f in sorted((self.proc / "bank").glob("*.json")) if (self.proc / "bank").exists() else []:
            for t in json.loads(f.read_text()).get("traces") or []:
                walk(t.get("steps") or [])
        return used

    def translation(self, fams, P):
        p = self.proc / "translation.json"
        if not p.exists():
            self.fail("Translate: procedure/translation.json is missing (note 15 §7.18 rule 14: the build's record comes before interfaces)")
            return
        tr = json.loads(p.read_text())
        conv = tr.get("conventions", {})
        for k in CONVENTIONS:
            if k not in conv:
                self.fail(f"Translate: conventions has no '{k}' (§7.18 rule 6: instrument conventions are published before candidates)")
        for k in ("typed", "entry_types", "fields_for"):
            if k in conv:
                self.fail(f"Translate: conventions declare '{k}': which types are typed is an output of the build, never a convention (§7.18 rules 6, 8)")
        for m in tr.get("media", []):
            prod = P.PRODUCTIONS.get(m)
            if prod is None:
                self.fail(f"Translate: medium '{m}' is not a registered production (§7.18 rule 2)")
            elif prod.get("role") in ROLES_NEVER_MEDIUM:
                self.fail(f"Translate: medium '{m}' has role {prod.get('role')}; a transport cannot discharge a choice, test or inference (§7.18 rule 2)")
        drags, fields = conv.get("drag_templates", {}), conv.get("field_templates", {})
        types = tr.get("types", {})
        for rule in sorted(self.used_rules()):
            t = types.get(rule)
            if t is None:
                self.fail(f"Translate: step type {rule} occurs in the traces but has no mode and template (§7.18 rule 7d: one template per type)")
                continue
            mode = t.get("mode")
            if mode not in ("drag", "entry"):
                self.fail(f"Translate: step type {rule} has mode {mode!r}; it must be 'drag' or 'entry'")
            elif t.get("template") not in (drags if mode == "drag" else fields):
                self.fail(f"Translate: step type {rule} uses template {t.get('template')!r}, which is not a published {mode} template (§7.18 rules 6, 7d)")
            e = t.get("min_evidence")
            if not isinstance(e, (int, float)) or e <= 0:
                self.fail(f"Translate: step type {rule} has evidence {e!r}; every required commit needs e = 1 - s - g > 0 (§7.18 rule 8)")
        in_scope = set()
        with open(self.proc / "domain" / "items.csv", newline="") as fh:
            for r in csv.DictReader(fh):
                if str(r.get("in_scope", "")).strip().lower() in ("1", "true", "yes", "y"):
                    in_scope.add(r.get("family", ""))
        frec = tr.get("families", {})
        for fid in sorted(in_scope & set(fams)):
            f = frec.get(fid)
            if f is None:
                self.fail(f"Translate: in-scope family {fid} has no translation record (§7.18 rule 14)")
                continue
            if not f.get("layout"):
                self.fail(f"Translate: family {fid} has no initial layout (§7.18 rule 10)")
            sup = f.get("support") or {}
            if sup.get("status") != "certified":
                self.fail(f"Translate: family {fid} parameter support is {sup.get('status', 'missing')!r}: an uncovered cell is an outstanding obligation, not a pass (§7.18 rule 12)")
            elif sup.get("method") not in ("enumerated", "cells"):
                self.fail(f"Translate: family {fid} support must be certified by enumeration or a cell partition, not by sampled seeds (§7.18 rule 12)")
            if sup.get("restricted") and not str(sup.get("lost", "")).strip():
                self.fail(f"Translate: family {fid} restricts its parameters without recording the lost cases and mass (§7.18 rule 12)")
        self.entry_types = sorted(r for r, t in types.items() if t.get("mode") == "entry")
        self.selection(tr, sorted(self.used_rules()), in_scope & set(fams))
        for fid in sorted(in_scope & set(fams)):
            if fid in frec:
                self.support_certificate(fid, fams[fid], frec[fid].get("support") or {})

    # §7.18 rule 11: the selected build is the optimum over the recorded joint candidates
    def selection(self, tr, rules, families):
        cand = tr.get("candidates")
        if not cand:
            self.fail("Translate: no recorded candidates, so the selection cannot be checked (§7.18 rules 11, 14)")
            return
        ct, cl = cand.get("types", {}), cand.get("layouts", {})
        for r in rules:
            if not ct.get(r):
                self.fail(f"Translate: step type {r} has no candidate templates recorded")
        for f in families:
            if not cl.get(f):
                self.fail(f"Translate: family {f} has no candidate layouts recorded")
        if any(not ct.get(r) for r in rules) or any(not cl.get(f) for f in families):
            return
        best = joint_best(ct, cl, rules, sorted(families))
        if best == "too many":
            n = 1
            for r in rules:
                n *= len(ct[r])
            for f in families:
                n *= len(cl[f])
            self.fail(f"Translate: {n} joint candidates and a layout that requires a template; give a finite representation proved equivalent for the comparison (§7.18 rule 11)")
            return
        fams = sorted(families)
        if best is None:
            self.fail("Translate: no recorded joint candidate is feasible; report the failed constraints (§7.18 rule 8)")
            return
        sel_t = {r: tr.get("types", {}).get(r, {}) for r in rules}
        sel_l = {f: (tr.get("families", {}).get(f) or {}).get("layout_id") for f in fams}
        _, bt, bl = best
        for r in rules:
            if (sel_t[r].get("mode"), sel_t[r].get("template")) != (bt[r]["mode"], bt[r]["template"]):
                self.fail(f"Translate: step type {r} is built as {sel_t[r].get('mode')}/{sel_t[r].get('template')}; the joint selection gives {bt[r]['mode']}/{bt[r]['template']} (§7.18 rule 11)")
        for f in fams:
            if sel_l[f] != bl[f]["id"]:
                self.fail(f"Translate: family {f} uses layout {sel_l[f]!r}; the joint selection gives {bl[f]['id']!r} (§7.18 rule 11)")

    # §7.18 rule 12: the parameter certificate covers the declared parameter set
    def support_certificate(self, fid, fam, sup):
        if sup.get("status") != "certified":
            return  # already reported
        params = fam.get("params", {})
        dom = {}
        for k, v in params.items():
            if isinstance(v, dict) and "values" in v:
                dom[k] = list(v["values"])
            elif isinstance(v, dict) and "range" in v and len(v["range"]) == 2:
                lo, hi = v["range"]
                dom[k] = None if lo is None or hi is None else list(range(int(lo), int(hi) + 1))
            else:
                self.fail(f"Translate: family {fid} parameter {k} is not declared as {{'values': [...]}} or {{'range': [lo, hi]}}, so no certificate can cover it (§7.18 rule 12)")
                return
        names = sorted(dom)
        if sup.get("method") == "enumerated":
            if any(dom[k] is None for k in names):
                self.fail(f"Translate: family {fid} has an unbounded parameter; enumeration cannot certify it, use cells (§7.18 rule 12)")
                return
            full = {tuple(t) for t in itertools.product(*[dom[k] for k in names])}
            listed = {tuple(th.get(k) for k in names) for th in sup.get("thetas", [])}
            lost = {tuple(th.get(k) for k in names) for th in sup.get("lost_thetas", [])}
            if listed - full:
                self.fail(f"Translate: family {fid} certifies parameters outside its declared set")
            missing = full - listed - lost
            if missing:
                self.fail(f"Translate: family {fid} certificate misses {len(missing)} of {len(full)} parameters, e.g. {dict(zip(names, sorted(missing)[0]))} (§7.18 rule 12)")
            if lost and (not sup.get("restricted") or not str(sup.get("lost", "")).strip() or "lost_mass" not in sup):
                self.fail(f"Translate: family {fid} drops {len(lost)} parameters without declaring a restricted scope, the lost cases and their mass (§7.18 rule 12)")
        elif sup.get("method") == "cells":
            cells = sup.get("cells") or []
            if not cells:
                self.fail(f"Translate: family {fid} has no cells")
                return
            boxes = []
            for c in cells:
                box = {k: [float("-inf") if v[0] is None else v[0], float("inf") if v[1] is None else v[1]]
                       for k, v in (c.get("box") or {}).items()}
                if set(box) != set(names):
                    self.fail(f"Translate: family {fid} cell {c.get('id')} must bound every parameter {names}")
                    return
                rep = c.get("representative") or {}
                if any(not (box[k][0] <= rep.get(k, float('nan')) <= box[k][1]) for k in names):
                    self.fail(f"Translate: family {fid} cell {c.get('id')} representative is outside its cell")
                proof = str(c.get("proof", "")).strip()
                if not proof or not ((self.root / proof).exists() or (self.root.parent.parent / proof).exists()):
                    self.fail(f"Translate: family {fid} cell {c.get('id')} has no proof file of its replay correspondence (§7.18 rule 12)")
                boxes.append(box)
            for a, b in itertools.combinations(boxes, 2):
                if all(a[k][0] <= b[k][1] and b[k][0] <= a[k][1] for k in names):
                    self.fail(f"Translate: family {fid} has overlapping cells; give a partition or prove agreement on overlaps")
                    break
            if all(dom[k] is not None for k in names):
                total = 1
                for k in names:
                    total *= len(dom[k])
                covered = 0
                for b in boxes:
                    v = 1
                    for k in names:
                        v *= len([x for x in dom[k] if b[k][0] <= x <= b[k][1]])
                    covered += v
                if covered < total and not sup.get("restricted"):
                    self.fail(f"Translate: family {fid} cells cover {covered} of {total} parameters (§7.18 rule 12)")

    def dag_units(self, atom_of):
        atoms = set(atom_of.values())
        for dag in sorted(self.root.glob("**/dag.json")):
            d = json.loads(dag.read_text())
            for n in d.get("nodes", []):
                for u in [n.get("newUnit", n.get("new_unit"))] + list(n.get("components", [])):
                    if u is not None and u not in atoms and not str(u).startswith("node:"):
                        self.fail(f"Units: {dag} node {n.get('id')} uses unit {u}, which is not an atom produced by P")

    # ---- the base: exactly the direct gesture primitives (note 43 Q1)
    def base(self, P):
        G = {k for k, v in P.PRODUCTIONS.items() if v.get("gesture")}
        for k in sorted(set(P.BASE) - set(P.PRODUCTIONS)):
            self.fail(f"Base: {k} is in BASE but is not a registered production")
        for k in sorted((set(P.BASE) & set(P.PRODUCTIONS)) - G):
            self.fail(f"Base: {k} is declared base but names no interface gesture that performs it; only direct primitive operations are base (note 15 §7.15 item 6, note 43 Q1)")
        for k in sorted(G - set(P.BASE)):
            self.fail(f"Base: {k} is performed directly by gesture {P.PRODUCTIONS[k]['gesture']!r} but is not in BASE (B = G, note 43 Q1)")

    def run(self):
        if not self.proc.exists():
            self.fail(f"{self.proc} does not exist: these units were not produced by procedure P (decision 2026-11-25)")
            return self.errors
        prod_py = self.proc / "productions.py"
        if not prod_py.exists():
            self.fail("procedure/productions.py is missing: no registered productions, so no step can be checked")
            return self.errors
        P = load_productions(prod_py)
        self.base(P)
        fams = self.domain()
        rows = self.bank(fams, P)
        atom_of = self.split(rows, P)
        self.anchors(rows, atom_of)
        self.dag_units(atom_of)
        if self.stage == "translate":
            self.translation(fams, P)
        return self.errors


def main(argv):
    args = [a for a in argv[1:] if not a.startswith("--")]
    stage = "units"
    if "--stage" in argv:
        i = argv.index("--stage")
        stage = argv[i + 1] if i + 1 < len(argv) else ""
        args = [a for a in args if a != stage]
    if len(args) != 1 or stage not in ("units", "translate"):
        print(__doc__)
        return 2
    c = Checker(args[0], stage)
    errs = c.run()
    if errs:
        print(f"PROCEDURE P CHECK FAILED for {args[0]} ({len(errs)} findings):")
        for e in errs:
            print("  -", e)
        return 1
    print(f"Procedure P check passed for {args[0]} (stage {stage}).")
    if c.entry_types is not None:
        print("Entry set 𝒯 (types the build assigns fields): " + (", ".join(c.entry_types) or "none"))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
