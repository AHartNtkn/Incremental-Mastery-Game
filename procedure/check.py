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

The subject supplies its productions as Python in procedure/productions.py:

  PRODUCTIONS = {id: dict(role=..., arity=n or None,
                          run=callable(inputs) -> result        # executable
                          or check=callable(inputs, result) -> bool,
                          in_bounds=callable(inputs) -> bool,   # optional
                          gesture="<interface gesture id>")}    # direct primitives only
  BASE = set of production ids that are base (performed, not taught);
         must equal the set of productions that name a gesture
  READERS = set of declared free readers (note 15 §7.12 item 8)
  CHECKERS = {checker name: callable(givens, params, result) -> bool}

Usage:  python3 procedure/check.py content/<subject> [--stage translate]
        Steps 1-4 must pass before the translation is built; interfaces
        and their gates require --stage translate.
Exit 0 when compliant, 1 otherwise, with every failure listed.
"""
import csv, importlib.util, json, pathlib, sys

ROLES_NEVER_MERGED = {"execute", "infer", "recognize"}
ROLES_NEVER_MEDIUM = {"choose", "recognize", "infer", "scope"}
CONVENTIONS = ("carriers", "readers", "drag_templates", "field_templates", "canvas",
               "error_model", "able_law", "blind_law", "bounds")


def load_productions(path):
    spec = importlib.util.spec_from_file_location("productions", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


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
    def steps_ok(self, where, steps, env, P, scope_inputs=None):
        """Check a list of steps. env: values visible by reference. Returns the step results by id."""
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
                kind, _, name = str(ref).partition(":")
                if kind == "given" and name in env["given"]:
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
            kind = st.get("kind", "op")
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
                fam = fams[q["family"]]
                chk = P.CHECKERS.get(fam["checker"])
                last = steps[-1].get("id")
                if chk is None:
                    self.fail(f"Trace: family {q['family']} checker '{fam['checker']}' is not defined")
                elif last in res and not chk(env["given"], q.get("params", {}), res[last]):
                    self.fail(f"Trace: {where} final result fails the family's checker ✓ (§7.16 rule 2)")
                # row (problem, method): the step types it uses, calls counted as the callee node
                rows[where] = {("node:" + s["node"]) if s.get("kind") == "call" else s.get("rule")
                               for s in steps if s.get("rule") not in P.BASE}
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
