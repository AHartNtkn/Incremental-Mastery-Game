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


if __name__ == "__main__":
    unittest.main()
