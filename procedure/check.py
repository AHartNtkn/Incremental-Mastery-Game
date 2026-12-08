"""Procedure P compliance check (note 15 §7.3, §7.16; note 39 S4).

Subject-free. A build of any subject's skill graph must pass this before
anything is built on its units. It fails unless the units trace back to
procedure P run on stored, step-checked worked solutions:

  1. Sample   domain/ exists (note 39 S4): statements.json (each sampled
              problem's id, family, givens and weight, procedure/tasks.md
              row 1), or sources.csv and items.csv where a subject writes
              no statements; families.json; every named family exists.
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
  Base       B is exactly the productions that carry a `base` reason (P
              "Where the graph starts"; §7.15 item 6; construct.base_of).
  Shape      what a skill is (P, how skills are found), on the collected problems' solutions: no given
              holds a sentence (Story); no skill takes in or produces one (Pieces); no choice is
              written apart from the step it decides where no solution shows them apart (One step);
              a skill only one collected problem uses is declared in ONE_PROBLEM as taught in its own
              right or left out as that problem's quirk (Quirk). A choice is named by the option it
              picks, and a line that picks a rival result and uses it is one step (construct.line_units).
  Units       every unit a published dag.json names is an atom of split.json
              (at --stage translate only: the units stage and guard.py run before dag.json is rebuilt).
  5. Translate (only with --stage translate; note 15 §7.18, from the
              resolution of problem 38) translation.json records the build:
              published instrument conventions; declared media that are
              registered productions and not choices, recognitions,
              inferences or scope steps; exactly one mode (drag or entry)
              and one template of that mode per step type used in the
              traces; positive evidence at every type; and, for every
              in-scope family, a layout and a stored pool.
              The entry set 𝒯 is printed; it is an output of the build.
              Joint selection (§7.18 rule 11): the recorded candidates are
              enumerated jointly and the selected build must be the least
              under the rule's lexicographic order and tie rule.

The subject supplies its productions as Python in procedure/productions.py:

  PRODUCTIONS = {id: dict(role=..., arity=n or None,
                          run=callable(inputs) -> result        # executable
                          or check=callable(inputs, result) -> bool,
                          in_bounds=callable(inputs) -> bool,   # optional
                          base="<why no intended player could fail it>")}  # base only
  BASE = set of production ids that are base (performed, not taught);
         must equal the set of productions that carry a `base` reason
  READERS = set of declared free readers (note 15 §7.12 item 8)
  CHECKERS = {checker name: callable(givens, params, result) -> bool}; a checker
             that takes `family` and `steps` keywords also receives the family's
             declaration and the trace (so the goal comes from the declaration).
             The sampled families' checkers may sit in procedure/checkers.py beside it
             (its CHECKERS join these; construct.signature), so the step library the
             problem side reads names no sampled problem (note 147 C5)
  SORTS = {sort: callable(value) -> bool}, REFINE = {sort: callable(value) -> str}, and on each
         production ports=[[<sort token> per input], ...] (optionally extras=n): the sort of
         carrier each input port takes (note 69 §5; the grammar is in construct.py, 'port
         sorts'). Checked wherever declared; required for every production at --stage translate
  procedure/anchor_families.json (optional): written single-step anchor families, each of kind
         'anchor', read by the trace and anchor steps only (anchors are outside D's support)
  POSITIONAL_FACTS = optional set of fact kinds that state positions (note 52);
             such a fact may be an input only as a scope's supposition (arg:0) or as a
             given, a datum the problem states (note 61 F2)

Usage:  python3 procedure/check.py content/<subject> [--stage translate]
        Steps 1-4 must pass before the translation is built; interfaces
        and their gates require --stage translate.
Exit 0 when compliant, 1 otherwise, with every failure listed.

Why this check exists ("Adding a step to the work", CLAUDE.md):
  1. Failure: before procedure P, a hand-written list of units was accepted as a
     subject's skills (2026-11-25). Lessons built on it would have taught the wrong skills.
  2. Why it isn't prevented instead: construct.py derives the units from the traces, but the
     traces are written by threads, and only running every step shows that a trace is sound.
  3. Cost: seconds per run, against shipping lessons built on wrong skills.
  4. Removal test: removed if its next 20 refusals include no real fault.
"""
import csv, inspect, itertools, json, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import construct  # noqa: E402
from construct import ConstructionError, ROLES_NEVER_MERGED  # noqa: E402,F401

ROLES_NEVER_MEDIUM = {"choose", "recognize", "infer", "scope"}
CONVENTIONS = ("carriers", "readers", "drag_templates", "field_templates", "canvas",
               "error_model", "able_law", "blind_law", "bounds")


def load_productions(path):
    """The subject's signature with B read from the `base` reasons (construct.signature)."""
    return construct.signature(pathlib.Path(path).parent)


joint_best, brute_best = construct.joint_best, construct.brute_best


class Checker:
    def __init__(self, subject, stage="units", published=True):
        self.root = pathlib.Path(subject)
        self.stage = stage
        self.published = published   # check the published dag.json too (not when about to rebuild it)
        self.entry_types = None
        self.proc = self.root / "procedure"
        self.errors = []
        self.outstanding = []   # recorded obstructions: reported, not failures (resolution of 38, Result)

    def fail(self, msg):
        self.errors.append(msg)

    # ---- step 1: the domain (note 39 S4)
    def domain(self):
        d = self.proc / "domain"
        if (d / "statements.json").exists():
            return self.statements(d)
        missing = False
        for f in (d / "sources.csv", d / "items.csv", self.proc / "families.json"):
            if not f.exists():
                self.fail(f"Sample: {f} is missing (note 39 S4: the domain is stored before any trace)")
                missing = True
        if missing:   # only this step's own findings stop it (procedure-p review 1 F1)
            return {}
        fams = {f["id"]: f for f in json.loads((self.proc / "families.json").read_text())}
        for fid, f in fams.items():
            for k in ("givens", "requested", "checker"):
                if k not in f:
                    self.fail(f"Sample: family {fid} has no '{k}'")
        with open(d / "items.csv", newline="") as fh:
            rows = list(csv.DictReader(fh))
        if not rows:
            self.fail("Sample: items.csv has no item rows")
        # D's support: the families an in-scope item names. A written anchor lies outside it (§7.3 step 4)
        # An in-scope item with no family is in D at its weight and is traced
        # when its family is built for a pool (note 134 C3); a named family must exist
        self.support = {r.get("family", "") for r in rows
                        if str(r.get("in_scope", "")).strip().lower() in ("1", "true", "yes", "y")} - {""}
        for r in rows:
            if str(r.get("in_scope", "")).strip().lower() in ("1", "true", "yes", "y"):
                if r.get("family", "") and r.get("family", "") not in fams:
                    self.fail(f"Sample: in-scope item {r.get('source')}/{r.get('item')} names no family in families.json")
        return fams

    def statements(self, d):
        """The domain as the skill side reads it: the sample stage's stripped statements (procedure/tasks.md
        row 1), each naming a family of families.json; never the item table's standards or tags."""
        fp = self.proc / "families.json"
        fams = {f["id"]: f for f in json.loads(fp.read_text())} if fp.exists() else {}
        if not fams:
            self.fail(f"Sample: {fp} is missing (note 39 S4: the domain is stored before any trace)")
            return {}
        for fid, f in fams.items():
            for k in ("givens", "requested", "checker"):
                if k not in f:
                    self.fail(f"Sample: family {fid} has no '{k}'")
        rows = json.loads((d / "statements.json").read_text())
        if not rows:
            self.fail("Sample: statements.json has no problems")
        # a part no family names yet is in D at its weight, traced when its family is built (note 134 C3)
        self.support = {r["family"] for r in rows if r.get("family")}
        for r in rows:
            if r.get("family") and r["family"] not in fams:
                self.fail(f"Sample: sampled problem {r['id']} names no family in families.json")
        return fams

    # ---- step 2: traces (§7.16 rules 1, 2, 8–12)
    ports_ok = False
    support = frozenset()

    @staticmethod
    def fits(P, rule, vals):
        try:
            return construct.fits(P, rule, vals)
        except Exception:   # a membership test that cannot read the value: the value is not of the sort
            return False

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
                elif kind == "place" and name.isdigit() and not comp:
                    # a column's place on a displayed layout, counted from the ones: `place:k` is k (a column
                    # heading, an input of the step that uses it; P §7.16 rules 1, 9)
                    vals.append(int(name))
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
                    elif not comp.isdigit() and isinstance(v, dict) and isinstance(v.get("points"), dict) \
                            and comp in v["points"]:
                        # a construction that makes several points: the point named
                        vals[-1] = {"pt": comp, "at": v["points"][comp]}
                    else:
                        self.fail(f"Trace: {at} input '{ref}#{comp}' names no component of that value")
                        vals[-1] = None
                v = vals[-1] if len(vals) > n0 else None
                if isinstance(v, list) and v and isinstance(v[0], str) and v[0] in getattr(P, "POSITIONAL_FACTS", ()) \
                        and not (kind == "arg" and name == "0" and scope_figure is not None) \
                        and not (kind == "given" and scope_figure is None):
                    # note 52 P2-P3: a fact about positions stands for the figure only as
                    # the supposition of a scope, or as a datum the problem states
                    # (note 61 F2); everywhere else positions are read
                    self.fail(f"Trace: {at} takes the positional fact {v} as an input; only a scope's supposition (arg:0) or a stated datum (a given) may stand for the figure (note 52, note 61 F2)")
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
                card = pk.get("card") or st["rule"] if isinstance(pk, dict) else st["rule"]
                if not isinstance(menu, list) or len(menu) < 2 or card not in menu or not str(pk.get("goal", "")).strip():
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
                elif self.ports_ok and "ports" in prod and not self.fits(P, st["rule"], vals):
                    self.fail(f"Trace: {at} inputs do not fit the port sorts of '{st['rule']}' (note 69 §5; construct.fits)")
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

    def with_anchor_families(self, fams):
        """The families the trace and anchor steps read: D's families plus the written single-step anchor
        families a subject's split-anchor stage outputs (procedure/anchor_families.json). Anchors are
        outside D's support (§7.3 step 4), so the domain step and the translation read D's alone."""
        p = self.proc / "anchor_families.json"
        if not p.exists():
            return fams
        out = dict(fams)
        for f in json.loads(p.read_text()):
            fid = f.get("id")
            if f.get("kind") != "anchor":
                self.fail(f"Anchor: anchor_families.json family {fid} is not of kind 'anchor'; D's families live in families.json")
            elif fid in fams:
                self.fail(f"Anchor: anchor family {fid} has the id of a domain family (§7.3 step 4: anchors are outside D's support)")
            else:
                out[fid] = f
        return out

    def bank(self, fams, P):
        rows, rows_seq, written = {}, {}, {}
        self.rows_seq, self.written_rows, self.problems, self.P = rows_seq, written, {}, P
        files = sorted((self.proc / "bank").glob("*.json")) if (self.proc / "bank").exists() else []
        if not files:
            self.fail("Trace: procedure/bank/ has no problems (P step 2 reads the sampled bank)")
        stated = self.proc / "domain" / "statements.json"
        if stated.exists():
            # a sampled problem the sample stage gave a family is traced before anything is built on the bank:
            # a bank behind its statements certifies a bag that misses that problem's steps
            have = {json.loads(f.read_text()).get("id", f.stem) for f in files}
            for x in json.loads(stated.read_text()):
                if x.get("family") and x["id"] not in have:
                    self.fail(f"Trace: sampled problem {x['id']} has a family but no stored worked solution; run the trace stage")
        for f in files:
            q = json.loads(f.read_text())
            qid = q.get("id", f.stem)
            self.problems[qid] = q
            if q.get("family") not in fams:
                self.fail(f"Trace: problem {qid} names no family of the domain (P step 1 comes first)")
                continue
            # a problem is a written anchor exactly when its family is outside D's support (§7.3 step 4):
            # otherwise a written anchor would count as sampled, or a sampled problem as written
            outside = q["family"] not in self.support
            if outside and not q.get("written_anchor"):
                self.fail(f"Trace: problem {qid} is in family {q['family']}, which no in-scope item names, but is not marked "
                          f"written_anchor; only a written anchor lies outside D's support (§7.3 step 4)")
            elif q.get("written_anchor") and not outside:
                self.fail(f"Trace: problem {qid} is marked written_anchor but its family {q['family']} is in D's support; "
                          f"a written anchor lies outside it (§7.3 step 4)")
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
                # a subject whose rules read a figure declares what a step must have drawn;
                # its figure checks may read the family's box (note 62 G2)
                ff = getattr(P, "figure_findings", lambda g, s: [])
                args = (env["given"], steps) + ((fam,) if ff.__code__.co_argcount >= 3 else ())
                for msg in dict.fromkeys(ff(*args)):
                    self.fail(f"Trace: {where} {msg} (§7.16 rule 1: what a step speaks of is on the figure, and drawing it is a step)")
                chk = P.CHECKERS.get(fam["checker"])
                last = steps[-1].get("id")
                if chk is None:
                    self.fail(f"Trace: family {q['family']} checker '{fam['checker']}' is not defined")
                elif last in res and not chk(env["given"], q.get("params", {}), res[last], **(
                        {"family": fam, "steps": steps} if "family" in inspect.signature(chk).parameters else {})):
                    self.fail(f"Trace: {where} final result fails the family's checker ✓ (§7.16 rule 2)")
                # row (problem, method): the step types it uses (construct.step_types, the one definition)
                rows[where] = set(construct.step_types(steps, P))
                rows_seq[where] = construct.step_types(steps, P)
                if q.get("written_anchor"):
                    written[where] = q["written_anchor"]
        return rows

    # ---- step 3: split, step 4: anchors. Both are constructions (construct.split, construct.anchor_order);
    # the check reproduces them from the stored traces and compares (note 56 §2).
    def split(self, rows, P):
        p = self.proc / "split.json"
        if not p.exists():
            self.fail("Split: procedure/split.json is missing (P step 3); write it with construct.split")
            return {}
        stored = json.loads(p.read_text())
        merges = [{"id": a, **blk} for a, blk in stored.get("atoms", {}).items() if len(blk.get("steps", [])) > 1]
        try:
            built = construct.split(rows, P, merges)
        except ConstructionError as e:
            self.fail(str(e))
            return {}
        if stored != built:
            sa, ba = set(stored.get("atoms", {})), set(built["atoms"])
            self.fail(f"Split: split.json is not construct.split of the stored traces "
                      f"(atoms not constructed: {sorted(sa - ba)[:5]}; constructed but missing: {sorted(ba - sa)[:5]}); rebuild it")
        return construct.atom_of(built)

    def anchors(self, rows, atom_of):
        p = self.proc / "anchors.json"
        if not p.exists():
            self.fail("Anchor: procedure/anchors.json is missing (P step 4); write it with construct.anchor_order")
            return
        an = json.loads(p.read_text())
        sampled = {k: v for k, v in self.rows_seq.items() if k not in self.written_rows}
        by_atom = {}
        for k, a in self.written_rows.items():
            by_atom.setdefault(a, self.problems[k.split("/")[0]])
        def write(a, row, t):
            return by_atom.get(a)   # None: the subject wrote none for a, so the construction tries the next atom
        try:
            written_ids = {k.split("/")[0] for k in self.written_rows}
            sampled_ids = {k.split("/")[0] for k in sampled}
            inputs = construct.decision_inputs([q for i, q in self.problems.items() if i not in written_ids], self.P)
            built = construct.anchor_order(sampled, atom_of, write, self.P, inputs=inputs)
        except ConstructionError as e:
            self.fail(str(e))
            return
        # a sampled problem that does the step alone places its atom in the order but may not stand as its
        # anchor (note 147 C5: nothing sampled crosses): the subject's written problem for that atom stands in
        for a in built["order"]:
            got = an.get("anchors", {}).get(a)
            if (built["anchors"][a] != got and built["anchors"][a] in sampled_ids
                    and (self.problems.get(got) or {}).get("written_anchor") == a):
                built["anchors"][a] = got
        if an.get("order") != built["order"] or an.get("anchors") != built["anchors"]:
            diff = [a for a in built["order"] if an.get("anchors", {}).get(a) != built["anchors"][a]]
            self.fail(f"Anchor: anchors.json is not construct.anchor_order of the stored traces"
                      f"{' (order differs)' if an.get('order') != built['order'] else ''}"
                      f"{f'; anchors differ at {diff[:5]}' if diff else ''}; rebuild it")
        # a written single-step problem of an atom a sampled problem anchors is allowed: it is that atom's
        # node's item in the DAG (the project lead, 2026-12-01)


    # ---- step 5: translation into hands-on items (note 15 §7.18)
    def posed(self):
        """The problems the game poses, {family, traces}: every skill's problems (procedure/solved/, the
        problems stage; P "A skill's problems"). A sampled problem is never posed."""
        solved = self.proc / "solved"
        return [{"family": d["family"], "traces": x["traces"]} for f in sorted(solved.glob("*.json"))
                for d in [json.loads(f.read_text())] for x in d["seeds"]] if solved.exists() else []

    def definitions(self):
        """The skill definitions the problem side reads (content/<subject>/skills.json, procedure/definitions.py):
        the translate stage runs in a checkout without the sampled material (procedure/tasks.md)."""
        p = self.proc.parent / "skills.json"
        if not p.exists():
            self.fail("Translate: skills.json is missing (the dag stage writes it with procedure/definitions.py)")
            return {}
        self.defs = json.loads(p.read_text())
        return self.defs["families"]

    def used_rules(self):
        used = set()
        def walk(steps):
            for st in steps:
                if st.get("kind") == "call":
                    walk(st.get("expansion") or [])
                elif st.get("rule"):
                    used.add(st["rule"])
        for q in self.posed():
            for t in q.get("traces") or []:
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
        rtypes, rfams = self.refusals(tr, fams)
        # the build is selected for the families it delivers: a type only refused families use is left with them
        uses = self.bank_rules()
        kept = set().union(*[v for k, v in uses.items() if k not in rfams]) if uses else set()
        only_refused = set().union(*[v for k, v in uses.items() if k in rfams]) - kept if rfams else set()
        for rule in sorted(self.used_rules() - set(rtypes) - only_refused):
            t = types.get(rule)
            if t is None:
                self.fail(f"Translate: step type {rule} occurs in the traces but has no mode and template (§7.18 rule 7d: one template per type)")
                continue
            mode = t.get("mode")
            if mode != "drag":
                self.fail(f"Translate: step type {rule} has mode {mode!r}; every commit is a drag (§7.18 rule 8)")
            # a field's response is built by dragging, never typed (§7.18 rule 8), so a step may take a
            # published field template as well as a drag one
            elif t.get("template") not in {**drags, **fields}:
                self.fail(f"Translate: step type {rule} uses template {t.get('template')!r}, which is not a published template (§7.18 rules 6, 7d)")
            # note 91 rule 1: e is taken over the type's required commits; free commits (every legal response a
            # correct act that continues a route) are listed beside it and never refuse the type. A null e
            # means no required commit, which only a non-empty free list can stand for.
            e, free = t.get("min_evidence"), t.get("free_commits")
            if free is not None and (not isinstance(free, list) or not all(isinstance(x, str) and x.strip() for x in free)):
                self.fail(f"Translate: step type {rule} free_commits must be a list of commit sites (note 91 rule 1)")
            elif e is None and not free:
                self.fail(f"Translate: step type {rule} has no evidence and no free commits; every required commit needs "
                          "e = 1 - s - g > 0 (§7.18 rule 8), and a type without one lists its free commits (note 91 rule 1)")
            elif e is not None and (isinstance(e, bool) or not isinstance(e, (int, float)) or e <= 0):
                self.fail(f"Translate: step type {rule} has evidence {e!r}; every required commit needs e = 1 - s - g > 0 (§7.18 rule 8)")
        in_scope = {f for f, d in fams.items() if d.get("in_scope")}
        frec = tr.get("families", {})
        # a family is translated when its skill has problems; one with none yet is short (the problems stage)
        have = {q["family"] for q in self.posed()}
        for fid in sorted(in_scope & set(fams) - have):
            self.outstanding.append(f"family {fid}: its skill has no problems yet")
        in_scope &= have
        self.lost_mass(tr, rfams)
        for fid in sorted(in_scope & set(fams) - set(rfams)):
            f = frec.get(fid)
            if f is None:
                self.fail(f"Translate: in-scope family {fid} has no translation record (§7.18 rule 14)")
                continue
            if not f.get("layout"):
                self.fail(f"Translate: family {fid} has no initial layout (§7.18 rule 10)")
            sup = f.get("support") or {}
            if sup.get("status") != "certified":
                self.fail(f"Translate: family {fid} parameter support is {sup.get('status', 'missing')!r}: an uncovered cell is an outstanding obligation, not a pass (§7.18 rule 12)")
            elif sup.get("method") != "pool":
                self.fail(f"Translate: family {fid} support must be its stored pool (§7.18 rule 12)")
        self.entry_types = sorted(r for r, t in types.items() if t.get("mode") == "entry")
        for r in sorted(only_refused - set(rtypes)):
            self.outstanding.append(f"type {r} left out with the refused families (only they use it)")
        self.selection(tr, sorted(self.used_rules() - set(rtypes) - only_refused), in_scope & set(fams) - set(rfams))
        for fid in sorted(in_scope & set(fams) - set(rfams)):
            if fid in frec:
                self.support_certificate(fid, fams[fid], frec[fid].get("support") or {})

    # The resolution of 38 (Result): "A problem for which this construction fails has a reportable
    # obstruction. It need not have a hands-on translation." A step type with no feasible candidate is
    # refused under rule 7(d) with its obstruction named; every family whose traces use it is refused with
    # it, and the lost in-scope weight is stated, as rule 12 states a restricted scope's. Each part is
    # reproduced here (decision 2026-11-30 "A family refused under rule 7(d) is a reported obstruction"):
    # a refusal no candidate's infeasibility gives, or a family left out that uses no refused type, fails.
    def bank_rules(self):
        out = {}
        def walk(steps, acc):
            for st in steps:
                if st.get("kind") == "call":
                    walk(st.get("expansion") or [], acc)
                elif st.get("rule"):
                    acc.add(st["rule"])
        for d in self.posed():
            acc = out.setdefault(d.get("family"), set())
            for t in d.get("traces") or []:
                walk(t.get("steps") or [], acc)
        return out

    def refusals(self, tr, fams):
        ref = tr.get("refused") or {}
        rtypes, rfams = ref.get("types") or {}, ref.get("families") or {}
        if not isinstance(rtypes, dict) or not isinstance(rfams, dict):
            self.fail("Translate: refused.types and refused.families are maps (rule 7(d) refusals)")
            return {}, {}
        ct = (tr.get("candidates") or {}).get("types", {})
        for r, why in sorted(rtypes.items()):
            if not str(why).startswith("rule 7(d):") or len(str(why).strip()) <= len("rule 7(d):"):
                self.fail(f"Translate: refused type {r} must name its obstruction ('rule 7(d): ...')")
            if not ct.get(r):
                self.fail(f"Translate: type {r} is refused but has no recorded candidates; a refusal is read off "
                          "candidates that are all infeasible or ineligible (rule 7(d))")
            feasible = []
            for c in ct.get(r) or []:
                try:
                    if construct._feasible(c) and not c.get("ineligible"):
                        feasible.append(c)
                except ConstructionError:
                    pass
            if feasible:
                self.fail(f"Translate: type {r} is refused but has a feasible candidate "
                          f"{feasible[0].get('mode')}/{feasible[0].get('template')}; only a type with none is refused (rule 7(d))")
            self.outstanding.append(f"type {r} refused: {why}")
        uses = self.bank_rules()
        for fid, rec in sorted(rfams.items()):
            ts = set((rec or {}).get("types") or [])
            if not str((rec or {}).get("reason", "")).startswith("rule 7(d):"):
                self.fail(f"Translate: refused family {fid} must name its obstruction ('rule 7(d): ...')")
            if not ts or not ts <= set(rtypes):
                self.fail(f"Translate: refused family {fid} must name the refused types it uses; {sorted(ts - set(rtypes))} are not refused")
            if fid in uses and not (uses[fid] & set(rtypes)):
                self.fail(f"Translate: family {fid} is refused but its traces use no refused type")
            self.outstanding.append(f"family {fid} refused: {(rec or {}).get('reason')}")
        for fid, used in sorted((k, v) for k, v in uses.items() if k):
            if used & set(rtypes) and fid not in rfams and fid in fams:
                self.fail(f"Translate: family {fid} uses refused type(s) {sorted(used & set(rtypes))} but is not refused with them (rule 7(d))")
        return rtypes, rfams

    def lost_mass(self, tr, rfams):
        if not rfams:
            return
        lm = (tr.get("refused") or {}).get("lost_mass") or {}
        of = self.defs["weight_of"]
        w = sum(d["weight"] for f, d in self.defs["families"].items() if f in rfams)
        got = (lm.get("weight"), lm.get("of"), lm.get("share"))
        ok = all(isinstance(v, (int, float)) for v in got) and abs(got[0] - w) < 1e-3 and abs(got[1] - of) < 1e-3 \
            and abs(got[2] - (w / of if of else 0)) < 1e-5
        if not ok:
            self.fail(f"Translate: refused.lost_mass is {got}; the refused families' in-scope weight is "
                      f"{w:.4f} of {of:.4f} (share {w / of if of else 0:.6f}), stated as rule 12 states a restricted scope")
        else:
            self.outstanding.append(f"lost in-scope weight {w:.4f} of {of:.4f} (share {w / of:.6f})")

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
            if any(l.get("requires") for f in families for l in cl[f]):
                self.fail(f"Translate: {n} joint candidates and a layout that requires a template; give a finite representation proved equivalent for the comparison (§7.18 rule 11)")
            else:
                self.fail("Translate: a component of the carrier search (types joined by a shared carrier, note 81 rule 7) has "
                          "more than 2^20 sets of shared carriers; give a finite representation proved equivalent for the comparison (§7.18 rule 11)")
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

    # §7.18 rule 12: a family's support is its stored pool, the problems the game poses.
    def support_certificate(self, fid, fam, sup):
        if sup.get("status") == "certified" and not sup.get("instances"):
            self.fail(f"Translate: family {fid} has an empty pool (§7.18 rule 12)")

    # ---- what a skill is (P, how skills are found: "A source's story is presentation", "Every skill can be done
    # with pieces", "One step, however it is written", "A skill isn't one problem's quirk")
    def skill_shape(self, P):
        """Findings on the collected problems' solutions, each counted once per skill or problem:
          Story    a collected problem whose givens hold a sentence (step 1 stores the things themselves);
          Pieces   a skill a line takes in or produces a sentence with (no skill takes in a sentence, and a
                   sentence is no piece);
          One step a choice and the line it decides (`after` names the choice) that no collected solution shows
                   apart, in either direction: one step written on two lines;
          Quirk    a skill only one collected problem uses, with no ONE_PROBLEM declaration (taught in its own
                   right, or left out as that problem's quirk), and declarations that do not fit the bank.

        Why this check exists ("Adding a step to the work", CLAUDE.md):
          1. Failure: grade 4's graph came out with skills that read story sentences, choices written apart
             from the step they decide, and steps only one unusual problem needed (note 164 §3), so its whole
             skill side has to be redone.
          2. Why it isn't prevented instead: where a tool made the split (a pick and its step), line_units now
             makes one step. The rest is how solutions are written; no tool can decide which strings are a
             story, rewrite a solution, or know whether the material teaches a step in its own right.
          3. Cost: one pass over the bank, seconds, against redoing a subject's skill side.
          4. Removal test: removed if its first 20 findings after grade 4's redo include no real fault."""
        gone = construct.left_out(P)
        story, pieces, problems_of, problems_all = set(), {}, {}, {}
        choice_n, decided, rule_n = {}, {}, {}

        def value(ref, givens, res):
            base_, _, comp = str(ref).partition("#")
            kind, _, name = base_.partition(":")
            v = givens.get(name) if kind == "given" else res.get(name) if kind == "step" else None
            for c in comp.split("#") if comp else []:
                v = v[int(c)] if c.isdigit() and isinstance(v, list) and int(c) < len(v) else None
            return v

        def walk(qid, steps, givens, res):
            ids = {}
            for st in steps:
                if st.get("kind") == "suppose":
                    walk(qid, st.get("expansion") or [], givens, res)
                    continue
                for u in construct.line_units(st, P):
                    problems_all.setdefault(u, set()).add(qid)
                us = [u for u in construct.line_units(st, P) if u not in gone]
                for u in us:
                    problems_of.setdefault(u, set()).add(qid)
                # a choice's result is the option it picks, which names it (naming rule 3), not a piece
                vals = [value(i, givens, res) for i in st.get("inputs") or []] + \
                    ([] if st.get("kind") == "decision" else [st.get("result")])
                if us and any(construct.holds_sentence(v) for v in vals):
                    for u in us[:1]:
                        pieces.setdefault(u, set()).add(qid)
                own = us[0] if us and not us[0].startswith("aux:") else None
                if own is not None:
                    rule_n[own] = rule_n.get(own, 0) + 1
                if st.get("kind") == "decision" and own is not None:
                    choice_n[own] = choice_n.get(own, 0) + 1
                    ids[st.get("id")] = own
                for a in st.get("after") or []:
                    c = ids.get(str(a).replace("step:", ""))
                    if c is not None and own is not None:
                        decided.setdefault(c, {}).setdefault(own, 0)
                        decided[c][own] += 1
                if "id" in st:
                    res[st["id"]] = st.get("result")

        for qid, q in sorted(self.problems.items()):
            if q.get("written_anchor"):
                continue
            if construct.holds_sentence(q.get("givens") or {}):
                story.add(qid)
            for t in q.get("traces") or []:
                walk(qid, t.get("steps") or [], q.get("givens") or {}, {})
        if story:
            self.fail(f"Story: {len(story)} collected problems store a sentence among their givens; a source's story is "
                      f"presentation, and step 1 stores the things it describes (P \"A source's story is presentation\"): "
                      f"{', '.join(sorted(story)[:5])}{' ...' if len(story) > 5 else ''}")
        for u in sorted(pieces):
            self.fail(f"Pieces: skill {u} takes in or produces a sentence in {len(pieces[u])} collected problems; no skill "
                      f"takes in a sentence, and the fix is in the solutions (P \"Every skill can be done with pieces\")")
        for c in sorted(decided):
            for r, n in sorted(decided[c].items()):
                # every time c is chosen, r is done after it, and r is never done but after c: one step
                if n == choice_n[c] and n == rule_n.get(r, 0):
                    self.fail(f"One step: the choice {c} and the step {r} it decides are never apart in any collected "
                              f"solution ({n} times together); a learner cannot do one without the other, so they are one "
                              f"step written on two lines (P \"One step, however it is written\")")
        decl = getattr(P, "ONE_PROBLEM", {}) or {}
        for u, qs in sorted(problems_of.items()):
            if len(qs) == 1 and u not in decl:
                self.fail(f"Quirk: skill {u} is used by one collected problem only; declare in ONE_PROBLEM whether the "
                          f"material teaches it in its own right (taught) or it is that problem's quirk (quirk) "
                          f"(P \"A skill isn't one problem's quirk\")")
        for u, d in sorted(decl.items()):
            ok = isinstance(d, dict) and len(d) == 1 and next(iter(d)) in ("taught", "quirk") and str(next(iter(d.values()))).strip()
            if not ok:
                self.fail(f"Quirk: ONE_PROBLEM[{u!r}] must be {{'taught': where}} or {{'quirk': why}}, with its reason")
            elif len(problems_all.get(u, ())) != 1:
                self.fail(f"Quirk: ONE_PROBLEM declares {u}, which {len(problems_all.get(u, ()))} collected problems use, not one")

    def dag_units(self, atom_of):
        atoms = set(atom_of.values())
        for dag in sorted(self.root.glob("**/dag.json")):
            d = json.loads(dag.read_text())
            for n in d.get("nodes", []):
                own = n.get("newUnit")
                # a composite skill's own unit is its node id: it has its own memory, not an atom of P
                for u in ([] if n.get("composite") and own == n.get("id") else [own]) + list(n.get("components", [])):
                    if u is not None and u not in atoms and not str(u).startswith("node:"):
                        self.fail(f"Units: {dag} node {n.get('id')} uses unit {u}, which is not an atom produced by P")

    def run(self):
        if not self.proc.exists():
            self.fail(f"{self.proc} does not exist: these units were not produced by procedure P (decision 2026-11-25)")
            return self.errors
        prod_py = self.proc / "productions.py"
        if not prod_py.exists():
            self.fail("procedure/productions.py is missing: no registered productions, so no step can be checked")
            return self.errors
        try:
            P = load_productions(prod_py)   # B is read from the `base` reasons here (construct.signature)
        except ConstructionError as e:
            self.fail(str(e))
            return self.errors
        try:   # note 69 §5: every production's port sorts, as data, before items are compiled
            construct.port_table(P, require_all=self.stage == "translate")
            self.ports_ok = True
        except ConstructionError as e:
            self.fail(str(e))
            self.ports_ok = False
        if self.stage == "translate":
            # the problem side's check: it reads the skill definitions, never the sampled material, whose
            # checks are the units stage's (procedure/tasks.md)
            fams = self.definitions()
            if fams:
                self.translation(fams, P)
            return self.errors
        fams = self.domain()
        rows = self.bank(self.with_anchor_families(fams), P)
        atom_of = self.split(rows, P)
        self.anchors(rows, atom_of)
        self.skill_shape(P)
        if self.published:
            self.dag_units(atom_of)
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
    # the published dag.json is checked only at the translate stage: the units stage runs before the dag
    # stage rebuilds it, so a dag.json older than the traces is expected there (it stopped `pipeline run all`)
    c = Checker(args[0], stage, published=stage == "translate")
    errs = c.run()
    if errs:
        print(f"PROCEDURE P CHECK FAILED for {args[0]} ({len(errs)} findings):")
        for e in errs:
            print("  -", e)
        return 1
    print(f"Procedure P check passed for {args[0]} (stage {stage}).")
    if c.outstanding:
        print("Outstanding obligations (reported, not passed; resolution of 38, Result):")
        for o in c.outstanding:
            print("  -", o)
    if c.entry_types is not None:
        print("Entry set 𝒯 (types the build assigns fields): " + (", ".join(c.entry_types) or "none"))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
