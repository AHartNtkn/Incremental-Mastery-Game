"""procedure/ask.py: the construction refuses out-of-order and unsourced steps, builds the not-determined
row itself, and renders a note that check_ask accepts (a reproduction; note 66 §5)."""
import json, pathlib, sys, tempfile, unittest

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import ask, check_ask  # noqa: E402

DEC = "docs/decisions.md"
STEPS = {
    "A1": {"decided": "the toy constant", "lands": ["procedure/README.md"], "options": ["keep", "raise"], "status_quo": "keep"},
    "A2": {"inputs": [{"name": "objective", "kind": "objective", "value": "gain", "source": "docs/theory/46-the-learning-objective.md"},
                      {"name": "memory", "kind": "model", "value": "the game's memory law", "source": DEC},
                      {"name": "budget", "kind": "operating point", "value": "15 min", "source": DEC}],
           "search": {"components": ["procedure/README.md"], "terms": ["constant"]}},
    "A3": {"start_states": "the empty course", "instances": [
        {"name": "one node", "description": "one unit", "source": DEC, "simplest": True},
        {"name": "course", "description": "200 nodes", "source": DEC, "operating_point": True}]},
    "A4": {"evaluations": {"keep": {"value": "g0", "finite": True}, "raise": {"value": "g1", "finite": True}},
           "free_guarantee": "loss at most one node", "derivation": "A short argument.", "verdict": "unseparated",
           "unseparated": [["keep", "raise"]]},
    "A5": {"unknowns": [{"id": "U1", "comparison": ["keep", "raise"], "definition": "the gain difference of raise over keep",
                         "cut": "0", "cut_from": "status_quo", "cut_derivation": "raise wins exactly when it gains",
                         "below": "at most 0", "above": "above 0"}]},
    "A6": {"rows": {"U1": {"below": "keep", "above": "raise"}}},
    "A7": {"questions": {"U1": {"form": "bound", "fallbacks": [{"instance": "one node", "decides": "above"}]}}},
}


class AskTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        ask.DRAFTS = pathlib.Path(self.tmp.name)
        self.d = {"slug": "toy", "steps": {}}

    def tearDown(self):
        self.tmp.cleanup()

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

    def test_one_unknown_per_comparison_and_a_derived_cut(self):
        self.build("A4")
        two = {"unknowns": STEPS["A5"]["unknowns"] * 2}
        with self.assertRaises(SystemExit):
            ask.parse("A5", two, self.d)
        free = {"unknowns": [dict(STEPS["A5"]["unknowns"][0], cut_from="1% because it is small")]}
        with self.assertRaises(SystemExit):
            ask.parse("A5", free, self.d)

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
        for f in ("docs/research-asks.md", "docs/decisions.md", "procedure/README.md", "docs/theory/46-the-learning-objective.md"):
            (root / f).parent.mkdir(parents=True, exist_ok=True)
            (root / f).write_text((ask.ROOT / f).read_text())   # what the toy ask's links point at
        saved = ask.THEORY, note.THEORY, note.INDEX
        ask.THEORY = th
        try:
            self.build()
            ask.save("toy", self.d)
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
        self.d["steps"] = {}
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
        r = run("set", "cli2", "A3", str(d / "A3.json"))
        self.assertNotEqual(r.returncode, 0)


if __name__ == "__main__":
    unittest.main()
