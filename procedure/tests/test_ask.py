"""procedure/ask.py: the construction refuses out-of-order and unsourced steps, builds the not-determined
row itself, and renders a note that check_ask accepts (a reproduction; note 66 §5)."""
import json, pathlib, sys, tempfile, unittest

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import ask, check_ask  # noqa: E402

DEC = "docs/decisions.md"
PROC = "2026-11-24: Research asks are about procedure only"
ROW = "Write worked solutions (traces)"
UNITS = ask.units([ROW])
STEPS = {
    "A1": {"decided": "the toy constant", "lands": ["procedure/README.md"], "rows": [ROW],
           "components": [{"name": "constant", "values": ["low", "high"], "scope": ["one node", "course"]}],
           "options": [{"label": "keep", "setting": {"constant": "low"}}, {"label": "raise", "setting": {"constant": "high"}}],
           "status_quo": "keep"},
    "A2": {"inputs": [{"name": "objective", "kind": "objective", "quote": "a **gain-optimal** policy maximizes the long-run average reward g",
                       "source": "docs/theory/46-the-learning-objective.md"},
                      {"name": "memory", "kind": "model", "value": "the game's memory law", "source": "game/src/core/memory.ts"},
                      {"name": "budget", "kind": "operating point", "value": "15 min", "source": "game/src/core/game.ts"},
                      {"name": "procedure only", "kind": "constraint", "quote": "ask for no learner data or experiments", "source": PROC},
                      {"name": "step format", "kind": "constraint", "quote": "Any of these may end in `#<k>`",
                       "source": "procedure/README.md#what-every-subject-must-store"}],
           "disposal": [{"unit": UNITS[1], "input": "step format"}]
                       + [{"unit": u, "does_not_bear": "a toy reason"} for u in UNITS if u != UNITS[1]],
           "search": {"components": ["procedure/README.md"], "terms": ["constant"]}},
    "A3": {"start_states": "the empty course", "instances": [
        {"name": "one node", "description": "one unit", "source": DEC, "simplest": True},
        {"name": "course", "description": "200 nodes", "source": DEC, "operating_point": True}]},
    "A4": {"evaluations": {"keep": {"value": "g0", "finite": True}, "raise": {"value": "g1", "finite": True}},
           "free_guarantee": "loss at most one node", "derivation": "A short argument.", "verdict": "unseparated",
           "unseparated": [["keep", "raise"]]},
    "A5": {"unknowns": [{"id": "U1", "comparison": ["keep", "raise"], "decides": ["constant"], "on": ["one node", "course"],
                         "definition": "the gain difference of raise over keep", "kind": "quantity",
                         "terms": [{"term": "gain", "input": "objective", "quote": "maximizes the long-run average reward g"}],
                         "cut": "0", "at_cut": "below", "cut_from": "status_quo", "cut_derivation": "raise wins exactly when it gains"}]},
    "A6": {"rows": {"U1": {"below": "keep", "above": "raise"}}},
    "A7": {"questions": {"U1": {"form": "bound", "fallbacks": [{"instance": "one node", "decides": "above"}]}}},
}
copy = lambda x: json.loads(json.dumps(x))


class AskTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        ask.DRAFTS = pathlib.Path(self.tmp.name)
        self.d = {"slug": "toy", "steps": {}}

    def tearDown(self):
        self.tmp.cleanup()

    def given(self, slug):
        """The rendered draft as handed to a reader (the file `review --rendered` takes)."""
        f = pathlib.Path(self.tmp.name) / f"{slug}-rendered.md"
        f.write_text(ask.render(ask.load(slug)))
        return str(f)

    def build(self, upto="A7"):
        for k in ask.STEPS:
            ask.parse(k, STEPS[k], self.d)
            self.d["steps"][k] = STEPS[k]
            if k == upto:
                break

    def test_renders_a_note_check_ask_accepts(self):
        self.build()
        text = ask.render(self.d, 999, "toy")
        self.assertEqual(check_ask.check_text(text, ask.THEORY / "999-open-problem-toy.md"), [])
        self.assertIn("| U1 | not determined", text)
        self.assertIn("keep (no-decision)", text)

    def test_unsourced_input_stops_the_ask(self):
        self.build("A1")
        bad = json.loads(json.dumps(STEPS["A2"]))
        bad["inputs"][1]["source"] = "to be declared"
        with self.assertRaises(SystemExit):
            ask.parse("A2", bad, self.d)

    def test_separated_options_stop_the_ask(self):
        self.build("A3")
        sep = dict(STEPS["A4"], verdict="separated")
        with self.assertRaises(SystemExit):
            ask.parse("A4", sep, self.d)

    def test_one_unknown_and_a_derived_cut(self):
        self.build("A4")
        two = {"unknowns": STEPS["A5"]["unknowns"] * 2}
        with self.assertRaises(SystemExit):
            ask.parse("A5", two, self.d)
        free = {"unknowns": [dict(STEPS["A5"]["unknowns"][0], cut_from="1% because it is small")]}
        with self.assertRaises(SystemExit):
            ask.parse("A5", free, self.d)
        self.assertEqual(self.d["exit"]["step"], "A5")          # an exit saves the draft (R7)
        self.assertTrue((ask.DRAFTS / "toy.json").is_file())

    def test_nothing_else_enters_a_question(self):
        self.build("A6")
        with self.assertRaises(SystemExit):
            ask.parse("A7", {"questions": {"U1": {"form": "bound", "text": "also tell us anything interesting"}}}, self.d)


    def test_send_numbers_through_the_allocator(self):
        import note, verify
        root = pathlib.Path(self.tmp.name) / "repo"
        th = root / "docs" / "theory"
        th.mkdir(parents=True)
        (th / "README.md").write_text("Next free number: **47**\n\n## Asks\n\n| Note | Kind | Status | Governs |\n|---|---|---|---|\n"
                                      "| [6](6-x.md) | Reference | Done | x |\n| [46](46-the-learning-objective.md) | Reference | Done | o |\n")
        (th / "6-x.md").write_text("# 6\n")
        for f in ("docs/research-asks.md", "docs/decisions.md", "procedure/README.md", "docs/theory/46-the-learning-objective.md",
                  "game/src/core/memory.ts", "game/src/core/game.ts"):
            (root / f).parent.mkdir(parents=True, exist_ok=True)
            (root / f).write_text((ask.ROOT / f).read_text())   # what the toy ask's links point at
        saved = ask.THEORY, note.THEORY, note.INDEX
        ask.THEORY = th
        try:
            self.build()
            ask.save("toy", self.d)
            with self.assertRaises(SystemExit):                 # unread (R8)
                ask.cmd_send("toy", "Toy", "Asks")
            rep = pathlib.Path(self.tmp.name) / "r.md"
            rep.write_text("nothing found\n")
            for r in "AB":
                ask.cmd_review("toy", r, str(rep), "pass", self.given("toy"))
            ask.cmd_send("toy", "Toy", "Asks")
        finally:
            ask.THEORY, note.THEORY, note.INDEX = saved
        self.assertTrue((th / "47-open-problem-toy.md").is_file())
        self.assertIn("Next free number: **48**", (th / "README.md").read_text())
        self.assertEqual(verify.theory_findings(root), [])

    def test_grade(self):
        q = pathlib.Path(self.tmp.name) / "q.md"
        q.write_text("| Grade | Meaning | Notes |\n|---|---|---|\n| A | good | 02, 04 |\n| B | open param | 41 |\n"
                     "| C | under-determined | 11 |\n| D | mis-aimed | 16 |\n")
        g = lambda *a, **k: ask.cmd_grade(*a, quality=q, **k)
        with self.assertRaises(SystemExit):
            g("9999", "A")                       # not a question in the index
        with self.assertRaises(SystemExit):
            g("66", "A")                         # a note, not a question
        g("45", "B")
        self.assertIn("| B | open param | 41, 45 |", q.read_text())
        with self.assertRaises(SystemExit):
            g("45", "A")                         # a regrade needs a reason
        g("45", "A", reason="the parameter was fixed by a later decision")
        self.assertIn("| A | good | 02, 04, 45 |", q.read_text())
        self.assertIn("note 45, B to A. the parameter", q.read_text())
        ra = (ask.ROOT / "docs" / "research-asks.md").read_text()
        a5 = ask.step_range("docs/research-asks.md", ra, "A5")
        a1 = ask.step_range("docs/research-asks.md", ra, "A1")
        with self.assertRaises(SystemExit):
            g("48", "C", diffs={})               # no --amends
        with self.assertRaises(SystemExit):     # a change elsewhere in the file, mentioning A5
            g("48", "C", amends="A5", diffs={"docs/research-asks.md": (f"@@ -{a1[0]} +{a1[0]} @@\n+<!-- A5 -->\n", ra)})
        g("48", "C", amends="A5", diffs={"docs/research-asks.md": (f"@@ -{a5[0] + 2} +{a5[0] + 2} @@\n-old\n+new\n", ra)})
        self.assertIn("| C | under-determined | 11, 48 |", q.read_text())
        src = (ask.ROOT / "procedure" / "ask.py").read_text()
        r = ask.step_range("procedure/ask.py", src, "A6")
        self.assertIn('step == "A6"', src.split("\n")[r[0] - 1])

    def test_degenerate_a6_and_in_flight_sources_are_refused(self):
        self.build("A5")
        with self.assertRaises(SystemExit):
            ask.parse("A6", {"rows": {"U1": {"below": "keep", "above": "keep"}}}, self.d)
        self.d = {"slug": "toy", "steps": {}}
        self.build("A1")
        a2 = json.loads(json.dumps(STEPS["A2"]))
        a2["inputs"] = [i for i in a2["inputs"] if i["kind"] != "model"]
        with self.assertRaises(SystemExit):
            ask.parse("A2", a2, self.d)          # no model input
        idx = (ask.THEORY / "README.md").read_text()
        import re
        flight = re.search(r"^\| \[\d+\]\(([^)]+)\) \| [^|]* \| (Being applied|In progress)", idx, re.M)
        if flight:
            a2 = json.loads(json.dumps(STEPS["A2"]))
            a2["inputs"][1]["source"] = "docs/theory/" + flight.group(1)
            with self.assertRaises(SystemExit):
                ask.parse("A2", a2, self.d)

    def test_the_commands_run(self):
        """The command line, not the functions (ask-builder review 1, F1: set A1 crashed)."""
        import subprocess
        d = pathlib.Path(self.tmp.name)
        env = dict(__import__("os").environ)
        run = lambda *a: subprocess.run([sys.executable, "-c", "import sys, pathlib; sys.path.insert(0, %r); import ask; "
                                         "ask.DRAFTS = pathlib.Path(%r); ask.main(sys.argv[1:])" % (str(HERE.parent), str(d)), *a],
                                        capture_output=True, text=True, env=env)
        self.assertEqual(run("new", "cli").returncode, 0)
        for k in ask.STEPS:
            f = d / f"{k}.json"
            f.write_text(json.dumps(STEPS[k]))
            r = run("set", "cli", k, str(f))
            self.assertEqual(r.returncode, 0, r.stderr)
        r = run("render", "cli")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("not determined", r.stdout)
        (d / "rep.md").write_text("nothing found\n")
        (d / "given.md").write_text(run("render", "cli").stdout)
        r = run("review", "cli", "--reader", "A", "--file", str(d / "rep.md"), "--verdict", "pass", "--rendered", str(d / "given.md"))
        self.assertEqual(r.returncode, 0, r.stderr)
        r = run("send", "cli", "--title", "t", "--section", "Asks")
        self.assertNotEqual(r.returncode, 0)                     # one reading is not two (R8)
        r = run("set", "cli2", "A3", str(d / "A3.json"))
        self.assertNotEqual(r.returncode, 0)

    def test_r1_every_unit_is_accounted_for(self):
        self.build("A1")
        a2 = copy(STEPS["A2"]); a2["disposal"] = a2["disposal"][:-1]
        with self.assertRaises(SystemExit):
            ask.parse("A2", a2, self.d)                     # a unit left undisposed
        a2 = copy(STEPS["A2"]); a2["disposal"][1]["does_not_bear"] = " "
        with self.assertRaises(SystemExit):
            ask.parse("A2", a2, self.d)                     # no reason
        a2 = copy(STEPS["A2"]); a2["disposal"][0] = {"unit": UNITS[1], "input": "objective"}
        with self.assertRaises(SystemExit):
            ask.parse("A2", a2, self.d)                     # cited by a row sourced elsewhere
        a1 = dict(STEPS["A1"], rows=["Not a row of the table"])
        with self.assertRaises(SystemExit):
            ask.parse("A1", a1, {"slug": "toy", "steps": {}})
        self.assertEqual(len(ask.units(["Turn sampled problems into game tasks"])), 11)     # note 105 §4
        self.assertEqual(len(ask.units(["Build a teaching interface or skill module"])), 34)

    def test_r2_rows_are_the_sources_own_text(self):
        self.build("A1")
        for k, change in ((3, {"quote": None}), (3, {"quote": "ask for learner data"}), (2, {"source": "content/grade4/procedure/bank"}),
                          (1, {"source": "docs/theory/46-the-learning-objective.md"})):
            a2 = copy(STEPS["A2"]); a2["inputs"][k].update(change)
            with self.assertRaises(SystemExit, msg=str(change)):
                ask.parse("A2", a2, self.d)
        self.build()
        text = ask.render(self.d, 999, "toy")
        self.assertIn("phrased so the answer is a rule Claude can apply alone", text.replace("\n", " "))   # the whole list item

    def test_r4_cells_are_generated_and_one_unknown_per_comparison(self):
        self.build()
        text = ask.render(self.d, 999, "toy")
        self.assertIn("| U1 | U1 ≤ 0 | keep |", text)
        self.assertIn("| U1 | U1 > 0 | raise |", text)
        self.build("A4")
        with self.assertRaises(SystemExit):
            ask.parse("A5", {"unknowns": [dict(STEPS["A5"]["unknowns"][0], below="at most 0")]}, self.d)
        ind = {k: v for k, v in STEPS["A5"]["unknowns"][0].items() if k not in ("cut", "at_cut", "cut_from", "cut_derivation")}
        ind.update(kind="indicator", proposition="raise attains at least keep's gain on every instance")
        ask.parse("A5", {"unknowns": [ind]}, self.d)
        self.d["steps"]["A5"] = {"unknowns": [ind]}
        ask.parse("A6", {"rows": {"U1": {"holds": "raise", "fails": "keep"}}}, self.d)
        with self.assertRaises(SystemExit):
            ask.parse("A6", {"rows": {"U1": {"below": "keep", "above": "raise"}}}, self.d)
        self.d["steps"]["A6"] = {"rows": {"U1": {"holds": "raise", "fails": "keep"}}}
        self.d["steps"]["A7"] = {"questions": {"U1": {"form": "side"}}}
        self.assertEqual(check_ask.check_text(ask.render(self.d, 999, "toy")), [])
        # two unseparated comparisons: one unknown for each, U1 and U2 in A4's order, each with its own
        # cells, outcome rows and question (decision 2026-12-01 "Research asks: any place where optimal
        # is unclear, and one unknown per comparison")
        d = {"slug": "toy3", "steps": {}}
        a1 = copy(STEPS["A1"]); a1["components"][0]["values"].append("mid"); a1["options"].append({"label": "mid", "setting": {"constant": "mid"}})
        for k, art in (("A1", a1), ("A2", STEPS["A2"]), ("A3", STEPS["A3"])):
            ask.parse(k, art, d); d["steps"][k] = art
        a4 = copy(STEPS["A4"]); a4["evaluations"]["mid"] = {"value": "g2", "finite": True}; a4["unseparated"] = [["keep", "raise"], ["keep", "mid"]]
        ask.parse("A4", a4, d); d["steps"]["A4"] = a4
        with self.assertRaises(SystemExit):          # one unknown for two comparisons is refused, not an exit
            ask.parse("A5", STEPS["A5"], d)
        self.assertFalse((ask.DRAFTS / "toy3.json").exists())
        u2 = dict(copy(STEPS["A5"]["unknowns"][0]), id="U2", comparison=["keep", "mid"])
        with self.assertRaises(SystemExit):          # the ids follow A4's order
            ask.parse("A5", {"unknowns": [dict(u2, id="U1"), STEPS["A5"]["unknowns"][0]]}, d)
        a5 = {"unknowns": [copy(STEPS["A5"]["unknowns"][0]), u2]}
        ask.parse("A5", a5, d); d["steps"]["A5"] = a5
        with self.assertRaises(SystemExit):
            ask.parse("A6", {"rows": {"U1": {"below": "keep", "above": "raise"}}}, d)
        a6 = {"rows": {"U1": {"below": "keep", "above": "raise"}, "U2": {"below": "keep", "above": "mid"}}}
        ask.parse("A6", a6, d); d["steps"]["A6"] = a6
        a7 = {"questions": {"U1": {"form": "side"}, "U2": {"form": "value"}}}
        ask.parse("A7", a7, d); d["steps"]["A7"] = a7
        text = ask.render(d, 999, "toy3")
        self.assertIn("| U2 | U2 > 0 | mid |", text)
        self.assertIn("**Q2.** (U2)", text)
        self.assertEqual(check_ask.check_text(text), [])

    def test_r5_options_are_settings_and_the_unknown_answers_for_its_scope(self):
        for change in (lambda a: a["options"][0]["setting"].pop("constant"),
                       lambda a: a["options"][0]["setting"].update(constant="other"),
                       lambda a: a["options"][1]["setting"].update(constant="low"),
                       lambda a: a["components"][0]["values"].append("unset")):
            a1 = copy(STEPS["A1"]); change(a1)
            with self.assertRaises(SystemExit):
                ask.parse("A1", a1, {"slug": "toy", "steps": {}})
        a1 = copy(STEPS["A1"]); a1["components"][0]["values"].append("unset")
        a1["components"][0]["excluded"] = [{"value": "unset", "source": DEC}]
        ask.parse("A1", a1, {"slug": "toy", "steps": {}})
        self.build("A4")
        for change in ({"decides": []}, {"on": ["one node"]}, {"terms": []},
                       {"terms": [{"term": "gain", "input": "objective", "quote": "not in the note"}]}):
            u = dict(STEPS["A5"]["unknowns"][0], **change)
            with self.assertRaises(SystemExit, msg=str(change)):
                ask.parse("A5", {"unknowns": [u]}, self.d)
        self.build("A6")
        self.d["steps"]["A5"] = {"unknowns": [dict(STEPS["A5"]["unknowns"][0], on=["one node", "course"])]}
        with self.assertRaises(SystemExit):
            ask.parse("A7", {"questions": {"U1": {"form": "bound", "fallbacks": [{"instance": "elsewhere", "decides": "above"}]}}}, self.d)

    def test_r8_set_voids_the_readings(self):
        self.build()
        ask.save("toy", self.d)
        rep = pathlib.Path(self.tmp.name) / "r.md"; rep.write_text("nothing found\n")
        for r in "AB":
            ask.cmd_review("toy", r, str(rep), "pass", self.given("toy"))
        self.assertTrue(ask.readings_pass(ask.load("toy")))
        f = pathlib.Path(self.tmp.name) / "a7.json"
        f.write_text(json.dumps({"questions": {"U1": {"form": "value"}}}))
        ask.cmd_set("toy", "A7", str(f))
        self.assertFalse(ask.readings_pass(ask.load("toy")))
        ask.cmd_review("toy", "A", str(rep), "pass", self.given("toy")); ask.cmd_review("toy", "A", str(rep), "pass", self.given("toy"))
        self.assertFalse(ask.readings_pass(ask.load("toy")))        # two readings by one reader
        ask.cmd_review("toy", "B", str(rep), "fail", self.given("toy"))
        self.assertFalse(ask.readings_pass(ask.load("toy")))

    def test_r8_an_edited_source_voids_the_readings(self):
        """Ask-builder review 3 F1: a quoted paragraph edited after the readings changes what send writes."""
        self.build()
        ask.save("toy", self.d)
        rep = pathlib.Path(self.tmp.name) / "r.md"; rep.write_text("nothing found\n")
        for r in "AB":
            ask.cmd_review("toy", r, str(rep), "pass", self.given("toy"))
        self.assertTrue(ask.readings_pass(ask.load("toy")))
        real = ask.source_text
        ask.source_text = lambda src: (real(src) or "").replace("phrased so the answer", "worded so the answer")
        try:
            self.assertFalse(ask.readings_pass(ask.load("toy")))
            with self.assertRaises(SystemExit):
                ask.cmd_send("toy", "Toy", "Asks")
        finally:
            ask.source_text = real
        self.assertTrue(ask.readings_pass(ask.load("toy")))

    def test_r8_a_reading_is_of_the_text_its_reader_was_given(self):
        """Ask-builder review 4: a source edited between handing the render to the reader and `review`."""
        self.build()
        ask.save("toy", self.d)
        rep = pathlib.Path(self.tmp.name) / "r.md"; rep.write_text("nothing found\n")
        given = self.given("toy")
        real = ask.source_text
        ask.source_text = lambda src: (real(src) or "").replace("phrased so the answer", "worded so the answer")
        try:
            with self.assertRaises(SystemExit):
                ask.cmd_review("toy", "A", str(rep), "pass", given)
        finally:
            ask.source_text = real
        self.assertEqual(ask.load("toy").get("reviews", []), [])
        ask.cmd_review("toy", "A", str(rep), "pass", given)       # the source as the reader read it
        self.assertEqual(len(ask.load("toy")["reviews"]), 1)


if __name__ == "__main__":
    unittest.main()
