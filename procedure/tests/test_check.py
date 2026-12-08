"""Each planted violation must make the procedure check fail. Run: python3 -m unittest discover procedure/tests"""
import json, pathlib, shutil, sys, tempfile, unittest

HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE.parent))
from check import Checker, joint_best, brute_best  # noqa: E402
import definitions  # noqa: E402

O = definitions.opaque     # a traced family crosses to the problem side under its opaque name


class PlantedViolations(unittest.TestCase):
    def setUp(self):
        self.tmp = pathlib.Path(tempfile.mkdtemp())
        shutil.copytree(HERE / "fixture", self.tmp / "s")
        self.p = self.tmp / "s" / "procedure"
        # the translate stage reads the skill definitions and the posed problems, never the bank
        # (procedure/tasks.md): the fixture's are made from its bank, as the dag and problems stages would
        (self.tmp / "s" / "skills.json").write_text(json.dumps(definitions.build(self.tmp / "s")))
        solved = self.p / "solved"
        solved.mkdir()
        by = {}
        for f in sorted((self.p / "bank").glob("*.json")):
            q = json.loads(f.read_text())
            by.setdefault(q["family"], []).append({"seed": len(by.get(q["family"], [])) + 1, "givens": q["givens"], "traces": q["traces"]})
        for fam, seeds in by.items():
            (solved / f"{O(fam)}.json").write_text(json.dumps({"node": fam, "family": O(fam), "seeds": seeds}))
        # the problem side's record names the families as the skill definitions do
        def opaque(d):
            d["families"] = {O(k): v for k, v in d.get("families", {}).items()}
            lay = d.get("candidates", {}).get("layouts")
            if lay:
                d["candidates"]["layouts"] = {O(k): v for k, v in lay.items()}
        self.edit("translation.json", opaque)

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def errs(self, stage="units"):
        return Checker(self.tmp / "s", stage).run()

    def edit(self, rel, fn):
        f = self.p / rel
        d = json.loads(f.read_text())
        fn(d)
        f.write_text(json.dumps(d))

    def assertFails(self, needle, stage="units"):
        e = self.errs(stage)
        self.assertTrue(any(needle in x for x in e), f"expected a finding containing {needle!r}, got {e}")

    def test_fixture_passes(self):
        self.assertEqual(self.errs(), [])

    def test_no_procedure_dir(self):
        shutil.rmtree(self.p)
        self.assertFails("not produced by procedure P")

    def test_no_domain(self):
        (self.p / "families.json").unlink()
        self.assertFails("note 39 S4")

    def test_answer_only_step(self):
        # "Write 42.": a step whose rule is the answer, not a production over stated inputs
        self.edit("bank/p1.json", lambda d: d["traces"][0].update(steps=[
            {"id": "s1", "rule": "answer", "inputs": [], "result": 42, "reason": "write 42"}]))
        self.assertFails("not a registered production")

    def test_wrong_result(self):
        self.edit("bank/p1.json", lambda d: d["traces"][0]["steps"][1].update(result=3))
        self.assertFails("does not follow from its inputs")

    def test_missing_reason(self):
        self.edit("bank/p1.json", lambda d: d["traces"][0]["steps"][1].pop("reason"))
        self.assertFails("has no 'reason'")

    # note 51: suppositions
    def _suppose(self, d, last_rule="base.add_digits", inputs=None, result=None):
        exp = [{"id": "t1", "rule": last_rule, "inputs": inputs or ["arg:1", "arg:1"], "result": 14, "reason": "argue from the supposition"}]
        d["traces"][0]["steps"].insert(0, {"id": "s0", "rule": "suppose", "kind": "suppose", "inputs": ["given:a1"],
                                           "supposed": ["x"], "figure": {}, "expansion": exp,
                                           "result": result or ["not", ["x"]], "reason": "suppose the contrary"})

    def test_supposition_without_contradiction(self):
        self.edit("bank/p1.json", lambda d: self._suppose(d))
        self.assertFails("does not end in a contradiction rule")

    def test_supposition_reads_outside(self):
        self.edit("bank/p1.json", lambda d: self._suppose(d, inputs=["given:a1", "arg:1"]))
        self.assertFails("comes from outside the supposition")

    def test_supposition_wrong_result(self):
        self.edit("bank/p1.json", lambda d: self._suppose(d, result=["x"]))
        self.assertFails("not the negation of the supposed fact")

    # note 52: a positional fact stands for the figure only as a scope's supposition
    def _positional(self, d, ref):
        d["givens"]["pos"] = ["x"]
        self._suppose(d, last_rule="no_such_rule", inputs=[ref, ref])
        if ref == "arg:1":
            d["traces"][0]["steps"][0]["inputs"] = ["given:pos"]

    def test_positional_fact_carried_in(self):
        (self.p / "productions.py").write_text((self.p / "productions.py").read_text() + "\nPOSITIONAL_FACTS = {'x'}\n")
        self.edit("bank/p1.json", lambda d: self._positional(d, "arg:1"))
        self.assertFails("only a scope's supposition (arg:0)")

    def test_positional_fact_supposed(self):
        (self.p / "productions.py").write_text((self.p / "productions.py").read_text() + "\nPOSITIONAL_FACTS = {'x'}\n")
        self.edit("bank/p1.json", lambda d: self._positional(d, "arg:0"))
        self.assertFalse(any("note 52" in x for x in self.errs()))

    # note 54: a pick on an inference step
    def test_pick_without_menu(self):
        self.edit("bank/p1.json", lambda d: d["traces"][0]["steps"][1].update(pick={"goal": "digit", "menu": ["u.write_ones"]}))
        self.assertFails("note 54 C1")

    def test_pick_incomplete(self):
        self.edit("bank/p1.json", lambda d: d["traces"][0]["steps"][1].update(
            pick={"goal": "digit", "menu": ["u.write_ones", "u.carry"], "complete": False}))
        self.assertFails("note 54 C3")

    def test_free_without_class(self):
        self.edit("bank/p1.json", lambda d: d["traces"][0]["steps"][1].update(free=" "))
        self.assertFails("§7.12 item 3")

    # ---- what a skill is (P, how skills are found)
    def shape(self, problems, one_problem=None):
        import types
        c = Checker(self.tmp / "s")
        c.problems = problems
        P = types.SimpleNamespace(BASE={"b"}, ONE_PROBLEM=one_problem or {})
        c.skill_shape(P)
        return c.errors

    def test_story_given(self):
        q = {"traces": [{"steps": [{"id": "s1", "rule": "u", "inputs": ["given:n"], "result": 2}]}]}
        e = self.shape({"p": {**q, "givens": {"n": 3, "story": "Ann has three apples"}},
                        "q": {**q, "givens": {"n": 4}}})
        self.assertTrue(any(x.startswith("Story: 1 collected problems") for x in e), e)

    def test_sentence_input(self):
        q = lambda n: {"givens": {"n": n}, "traces": [{"steps": [{"id": "s1", "rule": "u", "inputs": ["given:n"], "result": 2}]}]}
        e = self.shape({"p": q("three apples in a bag"), "q": q(4)})
        self.assertTrue(any(x.startswith("Pieces: skill u") for x in e), e)

    def test_choice_split_from_its_step(self):
        steps = [{"id": "s1", "rule": "d", "kind": "decision", "inputs": ["given:n"], "result": "yes"},
                 {"id": "s2", "rule": "u", "inputs": ["given:n"], "result": 1, "after": ["step:s1"]}]
        e = self.shape({"p": {"givens": {"n": 1}, "traces": [{"steps": steps}]},
                        "q": {"givens": {"n": 2}, "traces": [{"steps": steps}]}})
        self.assertTrue(any("One step: the choice d=yes and the step u" in x for x in e), e)
        # u done once without the choice: a learner can do one without the other, so two steps
        alone = [{"id": "s1", "rule": "u", "inputs": ["given:n"], "result": 1}]
        e = self.shape({"p": {"givens": {"n": 1}, "traces": [{"steps": steps}]},
                        "q": {"givens": {"n": 2}, "traces": [{"steps": steps}]},
                        "r": {"givens": {"n": 3}, "traces": [{"steps": alone}]}})
        self.assertFalse(any("One step" in x for x in e), e)

    def test_one_problem_quirk(self):
        q = lambda r: {"givens": {"n": 1}, "traces": [{"steps": [{"id": "s1", "rule": r, "inputs": ["given:n"], "result": 1}]}]}
        probs = {"p": q("u"), "q": q("u"), "r": q("odd")}
        self.assertTrue(any(x.startswith("Quirk: skill odd") for x in self.shape(probs)))
        self.assertEqual(self.shape(probs, {"odd": {"quirk": "only r's figure needs it"}}), [])
        self.assertTrue(any("2 collected problems use" in x for x in self.shape(probs, {"u": {"taught": "x"}})))
        self.assertTrue(any("must be" in x for x in self.shape(probs, {"odd": {"maybe": "x"}})))

    def prod_edit(self, old, new):
        f = self.p / "productions.py"
        src = f.read_text()
        assert old in src
        f.write_text(src.replace(old, new))

    # ---- port sorts (note 69 §5)
    def test_ports_required_for_translation(self):
        self.prod_edit('"u.carry": [["number"]], ', '')
        self.assertEqual(self.errs(), [])  # steps 1-4 do not need them
        self.assertFails("'u.carry' declares no ports", "translate")

    def test_inputs_outside_port_sorts(self):
        self.prod_edit('"u.compose": [["digit", "digit"]]', '"u.compose": [["digit", "number"]]')
        self.assertEqual(self.errs(), [])
        self.prod_edit('"u.carry": [["number"]]', '"u.carry": [["digit"]]')   # s3 gives it 12
        self.assertFails("do not fit the port sorts of 'u.carry'")

    def test_port_finding_keeps_the_rest_of_the_check(self):
        # procedure-p review 1 F1: a port finding emptied the domain, so no trace was replayed
        self.prod_edit('"u.write_ones": [["number"]]', '"u.write_ones": [["tally"]]')
        self.edit("bank/p1.json", lambda d: d["traces"][0]["steps"][1].update(result=3))
        e = self.errs()
        self.assertTrue(any("not in SORTS" in x for x in e), e)
        self.assertTrue(any("does not follow from its inputs" in x for x in e), e)
        self.assertFalse(any("names no family" in x for x in e), e)

    def _anchor_family(self, fid="anchor.add", kind="anchor"):
        (self.p / "anchor_families.json").write_text(json.dumps([
            {"id": fid, "kind": kind, "givens": ["a1", "b1"], "requested": "one sum", "params": {}, "checker": "sum"}]))
        q = json.loads((self.p / "bank" / "p1.json").read_text())
        q.update(id="pa", family=fid)
        (self.p / "bank" / "pa.json").write_text(json.dumps(q))

    def test_anchor_families_name_their_problems(self):
        # Book I's split-anchor stage writes its anchor families beside the domain (audit S2)
        self._anchor_family()
        self.edit("bank/pa.json", lambda d: d.update(written_anchor="u.carry"))
        self.assertFalse(any("names no family" in x for x in self.errs()), self.errs())

    def test_anchor_family_problem_must_be_written(self):
        # procedure-p review 3: a problem in an anchor family without the mark counted as sampled
        self._anchor_family()
        self.assertFails("is not marked written_anchor")
        self.edit("bank/pa.json", lambda d: d.update(written_anchor="u.carry"))
        self.assertFalse(any("written_anchor" in x for x in self.errs()), self.errs())

    def test_written_anchor_in_domain_support_refused(self):
        self.edit("bank/p1.json", lambda d: d.update(written_anchor="u.carry"))
        self.assertFails("is in D's support")

    def test_anchor_family_cannot_shadow_the_domain(self):
        self._anchor_family("add2")
        self.assertFails("has the id of a domain family")

    def test_anchor_family_has_kind_anchor(self):
        self._anchor_family(kind="family")
        self.assertFails("is not of kind 'anchor'")

    def test_port_sort_undeclared(self):
        self.prod_edit('"u.write_ones": [["number"]]', '"u.write_ones": [["tally"]]')
        self.assertFails("port sort 'tally' is not in SORTS")

    def test_base_without_reason(self):
        self.prod_edit(', base="adding three digits"', "")
        self.assertFails("BASE is read from the productions' `base` reasons")

    def test_reason_not_in_base(self):
        self.prod_edit('"u.carry": dict(role="execute", arity=1, run=lambda v: v[0] // 10)', '"u.carry": dict(role="execute", arity=1, run=lambda v: v[0] // 10, base="r")')
        self.assertFails("BASE is read from the productions' `base` reasons")

    def test_out_of_bounds_base(self):
        self.edit("bank/p1.json", lambda d: d["traces"][0]["steps"][0].update(inputs=["given:a1", "step:s9"]))
        self.assertFails("is not a given, an earlier step")

    def test_unit_from_names(self):
        # a unit declared from a topic name, used by no trace
        self.edit("split.json", lambda d: d["atoms"].update({"A.place_value": {"steps": ["topic.place_value"]}}))
        self.assertFails("not construct.split")

    def test_step_type_without_atom(self):
        self.edit("split.json", lambda d: d["atoms"].pop("u.carry"))
        self.assertFails("not construct.split")

    def test_merge_of_executions(self):
        def f(d):
            d["atoms"].pop("u.carry")
            d["atoms"]["u.write_ones"]["steps"].append("u.carry")
            d["atoms"]["u.write_ones"]["certificate"] = "searched"
        self.edit("split.json", f)
        self.assertFails("§7.15 item 9")

    def test_bad_anchor(self):
        self.edit("anchors.json", lambda d: d["anchors"].update({"u.write_ones": "p1"}))
        self.assertFails("not construct.anchor_order")

    def test_dag_unit_not_an_atom(self):
        (self.tmp / "s" / "dag.json").write_text(json.dumps({"nodes": [{"id": "n", "newUnit": "geo.perim", "components": ["geo.perim"]}]}))
        self.assertFails("not an atom produced by P")

    def test_decision_needs_options(self):
        self.edit("bank/p3.json", lambda d: d["traces"][0]["steps"][1].update(kind="decision"))
        self.assertFails("decision without")


    # ---- translation into hands-on items (note 15 §7.18)
    def test_translation_fixture_passes(self):
        self.assertEqual(self.errs("translate"), [])

    def test_no_translation_record(self):
        (self.p / "translation.json").unlink()
        self.assertEqual(self.errs(), [])  # steps 1-4 do not need it
        self.assertFails("translation.json is missing", "translate")

    def test_type_without_mode(self):
        self.edit("translation.json", lambda d: d["types"].pop("u.carry"))
        self.assertFails("has no mode and template", "translate")

    def test_typed_entry(self):
        self.edit("translation.json", lambda d: d["types"]["u.carry"].update(mode="entry"))
        self.assertFails("every commit is a drag", "translate")

    def test_nonpositive_evidence(self):
        self.edit("translation.json", lambda d: d["types"]["u.carry"].update(min_evidence=0))
        self.assertFails("e = 1 - s - g > 0", "translate")

    def test_typed_set_declared_as_convention(self):
        self.edit("translation.json", lambda d: d["conventions"].update(typed=["u.carry"]))
        self.assertFails("output of the build", "translate")

    def test_uncertified_support(self):
        self.edit("translation.json", lambda d: d["families"][O("add2")].update(support={"status": "sampled"}))
        self.assertFails("outstanding obligation", "translate")

    def test_support_method_must_be_known(self):
        self.edit("translation.json", lambda d: d["families"][O("add2")].update(support={"status": "certified", "method": "seeds"}))
        self.assertFails("must be its stored pool", "translate")

    def test_choice_as_medium(self):
        self.edit("translation.json", lambda d: d.update(media=["u.carry"]))
        # u.carry is an execution, allowed as a declared transport only if not a choice/test/inference
        self.assertEqual(self.errs("translate"), [])
        prod = self.p / "productions.py"
        prod.write_text(prod.read_text().replace('"u.carry": dict(role="execute"', '"u.carry": dict(role="choose"'))
        self.assertFails("cannot discharge a choice", "translate")

    def test_family_without_record(self):
        self.edit("translation.json", lambda d: d["families"].pop(O("add1")))
        self.assertFails("has no translation record", "translate")


    # ---- joint selection (§7.18 rule 11)
    def test_selection_not_recorded(self):
        self.edit("translation.json", lambda d: d.pop("candidates"))
        self.assertFails("no recorded candidates", "translate")

    def test_selection_not_optimal_mode(self):
        # a field is never selected (§7.18 rule 8: no text input)
        self.edit("translation.json", lambda d: d["types"]["u.carry"].update(mode="entry", template="digit-field"))
        self.assertFails("the joint selection gives drag/tile-to-slot", "translate")

    def test_selection_not_optimal_layout(self):
        self.edit("translation.json", lambda d: d["families"][O("add2")].update(layout_id="stack"))
        self.assertFails("the joint selection gives 'row'", "translate")

    def test_selection_respects_shared_template(self):
        # a layout that needs u.carry as a field leaves no feasible build: fields are never selected
        def f(d):
            for l in d["candidates"]["layouts"][O("add2")]:
                l["requires"] = {"u.carry": "digit-field"}
        self.edit("translation.json", f)
        self.assertFails("no recorded joint candidate is feasible", "translate")

    # ---- parameter certificates (§7.18 rule 12)






    # note 91: e over the required commits; free commits are listed and never refuse a type
    def _type(self, **kw):
        def f(d):
            rule = sorted(d["types"])[0]
            d["types"][rule].update(kw)
            for k in [k for k, v in kw.items() if v is None and k != "min_evidence"]:
                d["types"][rule].pop(k)
        self.edit("translation.json", f)

    def evidence_findings(self):
        return [x for x in self.errs("translate") if "evidence" in x or "free_commits" in x]

    def test_a_type_whose_commits_are_all_free_passes(self):
        self._type(min_evidence=None, free_commits=["p1:0:s1"])
        self.assertEqual(self.evidence_findings(), [])

    def test_a_null_evidence_needs_its_free_commits(self):
        self._type(min_evidence=None)
        self.assertFails("no evidence and no free commits", "translate")

    # rule 7(d): a type with no feasible candidate is refused with its families, reported and not built
    def _refuse(self, lost=(3.0, 4.0, 0.75), fams=("add2",)):
        (self.p / "domain" / "items.csv").write_text(
            "source,item,tag,type,in_scope,key,family,weight\n"
            "toy,1,T.1,constructed,yes,42,add2,3.0\ntoy,2,T.1,constructed,yes,7,add1,1.0\n")
        (self.tmp / "s" / "skills.json").write_text(json.dumps(definitions.build(self.tmp / "s")))   # the dag stage reruns
        def f(d):
            for c in d["candidates"]["types"]["u.compose"]:
                c["e"] = 0
            d["types"]["u.compose"]["min_evidence"] = 0
            d["refused"] = {"types": {"u.compose": "rule 7(d): no template separates (planted)"},
                            "families": {O(k): {"reason": "rule 7(d): uses u.compose", "types": ["u.compose"]} for k in fams},
                            "lost_mass": dict(zip(("weight", "of", "share"), lost))}
        self.edit("translation.json", f)

    def test_a_refused_family_is_reported_not_failed(self):
        self._refuse()
        self.assertEqual(self.errs("translate"), [])
        c = Checker(self.tmp / "s", "translate")
        c.run()
        self.assertTrue(any(f"family {O('add2')} refused" in o for o in c.outstanding), c.outstanding)
        self.assertTrue(any("lost in-scope weight 3.0000 of 4.0000" in o for o in c.outstanding), c.outstanding)

    def test_a_type_only_refused_families_use_needs_no_template(self):
        self._refuse()
        self.edit("translation.json", lambda d: d["types"].pop("u.carry"))
        self.assertEqual(self.errs("translate"), [])

    def test_a_refused_type_without_candidates_fails(self):
        self._refuse()
        self.edit("translation.json", lambda d: d["candidates"]["types"].pop("u.compose"))
        self.assertFails("has no recorded candidates", "translate")

    def test_types_left_with_refused_families_are_named(self):
        self._refuse()
        c = Checker(self.tmp / "s", "translate")
        c.run()
        self.assertTrue(any("type u.carry left out" in o for o in c.outstanding), c.outstanding)

    def test_a_refused_type_with_a_feasible_candidate_fails(self):
        self._refuse()
        self.edit("translation.json", lambda d: d["candidates"]["types"]["u.compose"][0].update(e=0.9))
        self.assertFails("is refused but has a feasible candidate", "translate")

    def test_a_family_using_a_refused_type_must_be_refused(self):
        self._refuse(fams=())
        self.assertFails("but is not refused with them", "translate")

    def test_a_refusal_must_name_its_obstruction(self):
        self._refuse()
        self.edit("translation.json", lambda d: d["refused"]["types"].update({"u.compose": "no reason"}))
        self.assertFails("must name its obstruction", "translate")

    def test_a_refused_family_must_use_a_refused_type(self):
        self._refuse(fams=("add2", "add1"))
        self.assertFails(f"family {O('add1')} is refused but its traces use no refused type", "translate")

    def test_the_lost_mass_is_recomputed(self):
        self._refuse(lost=(1.0, 4.0, 0.25))
        self.assertFails("refused.lost_mass is", "translate")

    def test_free_commits_beside_a_positive_evidence_pass(self):
        self._type(min_evidence=0.5, free_commits=["p1:0:s2"])
        self.assertEqual(self.evidence_findings(), [])

    def test_free_commits_do_not_excuse_zero_evidence(self):
        self._type(min_evidence=0, free_commits=["p1:0:s2"])
        self.assertFails("has evidence 0", "translate")

    def test_free_commits_must_be_sites(self):
        self._type(min_evidence=0.5, free_commits="p1:0:s2")
        self.assertFails("free_commits must be a list", "translate")


    def translate_findings(self):
        return [x for x in self.errs("translate") if O("add2") in x]






if __name__ == "__main__":
    unittest.main()


class JointSelection(unittest.TestCase):
    """The decomposed selection (no layout requires a template) equals brute force (§7.18 rule 11)."""
    def test_carrier_components_equal_brute_force(self):
        """The carrier search by components (C and the code split over components joined by a shared
        carrier) equals brute force on menus with several components and many shared carriers."""
        import random
        rng = random.Random(11)
        for trial in range(300):
            rules = [f"r{i}" for i in range(rng.randint(4, 8))]
            pool = [f"k{j}" for j in range(rng.randint(2, 6))]
            ct = {r: [{"mode": "drag", "template": rng.choice("abcde"), "e": rng.choice([0.25, 0.5]),
                       "carrier": rng.choice(pool + [f"own:{r}", None])}
                      for _ in range(rng.randint(1, 3))] for r in rules}
            cl = {"f": [{"id": "L"}]}
            fast, slow = joint_best(ct, cl, rules, ["f"]), brute_best(ct, cl, rules, ["f"])
            self.assertEqual(fast[0], slow[0], trial)

    def test_decomposed_equals_brute_force(self):
        import random
        rng = random.Random(7)
        for trial in range(400):
            rules = [f"r{i}" for i in range(rng.randint(1, 4))]
            fams = [f"f{i}" for i in range(rng.randint(1, 3))]
            # notes 78 and 81: feasibility on e_declared where recorded, and C over shared and own carriers
            ct = {r: [{"mode": rng.choice(["drag", "entry"]), "template": rng.choice("abcd"),
                       "e": rng.choice([0, 0.25, 0.5, 0.5, 0.75, None]), "free_commits": ["p:0:s1"],
                       "carrier": rng.choice(["tray", "field", "options", f"board:{r}", f"board:{r}", None]),
                       **({"e_declared": rng.choice([0, 0.5])} if rng.random() < 0.3 else {})}
                      for _ in range(rng.randint(1, 3))] for r in rules}
            cl = {f: [{"id": rng.choice(["row", "col", "grid", "pile"]), "auxiliary_families": rng.randint(0, 1),
                       "medium_commits": rng.randint(0, 3), "sentences": rng.randint(1, 2), "cert_cost": rng.randint(0, 2),
                       "feasible": rng.random() > 0.1} for _ in range(rng.randint(1, 3))] for f in fams}
            fast, slow = joint_best(ct, cl, rules, fams), brute_best(ct, cl, rules, fams)
            if slow is None:
                self.assertIsNone(fast, trial)
            else:
                self.assertEqual(fast[0], slow[0], trial)
