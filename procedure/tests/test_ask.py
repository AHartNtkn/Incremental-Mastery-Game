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


    def test_send_numbers_through_the_allocator_and_snapshots(self):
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
            snaps = pathlib.Path(self.tmp.name) / "snaps"
            ask.cmd_send("toy", "Toy", "Asks", snapshot_dir=snaps)
        finally:
            ask.THEORY, note.THEORY, note.INDEX = saved
        self.assertTrue((th / "47-open-problem-toy.md").is_file())
        self.assertEqual((snaps / "47-open-problem-toy.md").read_text(), (th / "47-open-problem-toy.md").read_text())
        self.assertIn("Next free number: **48**", (th / "README.md").read_text())
        self.assertEqual(verify.theory_findings(root), [])

    def test_grade_moves_the_note_and_c_needs_an_amended_step(self):
        q = pathlib.Path(self.tmp.name) / "q.md"
        q.write_text("| Grade | Meaning | Notes |\n|---|---|---|\n| A | good | 02, 04 |\n| B | open param | 41 |\n"
                     "| C | under-determined | 11 |\n| D | mis-aimed | 16 |\n")
        ask.cmd_grade("45", "B", quality=q)
        self.assertIn("| B | open param | 41, 45 |", q.read_text())
        ask.cmd_grade("45", "A", quality=q)
        self.assertIn("| A | good | 02, 04, 45 |", q.read_text())
        self.assertIn("| B | open param | 41 |", q.read_text())
        with self.assertRaises(SystemExit):
            ask.cmd_grade("48", "C", quality=q, diff="")
        with self.assertRaises(SystemExit):
            ask.cmd_grade("48", "C", amends="A5", quality=q, diff="+ an unrelated line\n")
        ask.cmd_grade("48", "C", amends="A5", quality=q, diff="-old A5 text\n+A5. new text\n")
        self.assertIn("| C | under-determined | 11, 48 |", q.read_text())


if __name__ == "__main__":
    unittest.main()
