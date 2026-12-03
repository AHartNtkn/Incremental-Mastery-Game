"""Standard durations (note 44; note 67 §4; review 2 of durations): each item's shortest and typical correct
runs in each mode (lesson, test, guided walk), per-method dependencies, refusal of uncompletable items, and the
protocols composed over a node's pool."""
import pathlib, sys, unittest

HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE.parent))
from durations import DurationsError, _enabled, _methods, item_row, node_minutes, table  # noqa: E402

BOX = {"commit:drag": [0.2, 0.4], "commit:drag:number-field": [0.1, 0.5], "extra_options": [0.02, 0.1],
       "sentences": [0.05, 0.2], "done": [0.0, 0.0]}


def st(sig, template="number-field", deps=(), after=(), key=None):
    return {"sig": sig, "kind": "op", "mode": "drag", "template": template, "deps": list(deps), "after": list(after),
            "key": key or f"k{sig}"}


def it(*methods, script=(), prompt=1):
    return {"methods": [{"method": f"m{i}", "steps": m} for i, m in enumerate(methods)],
            "prompt_sentences": prompt, "script": list(script)}


S = [st("s1"), st("s2", deps=["s1"])]
SCRIPT = [{"key": "ks1", "goal": "G.", "direction": "D."}, {"key": "ks2", "goal": "", "direction": ""}]


class Durations(unittest.TestCase):
    def test_shortest_and_typical(self):
        r = item_row("q", it(S), BOX)
        self.assertAlmostEqual(r["shortest"]["lesson"], 0.1 + 0.1 + 0.05)
        self.assertAlmostEqual(r["typical"]["lesson"], 0.5 + 0.5 + 0.2)
        self.assertAlmostEqual(r["shortest"]["test_any"], 0.05)
        # the cheapest method sets both runs; a template with no box key of its own takes its mode's
        r = item_row("q", it(S, [st("t1", template="option-drop")]), BOX)
        self.assertAlmostEqual(r["shortest"]["test"], 0.2 + 0.05)
        self.assertAlmostEqual(r["typical"]["test"], 0.4 + 0.2)

    def test_dependencies_per_method(self):
        ms = _methods("q", it([st("a1"), st("a2", deps=["a1"])], [st("a2"), st("b1", deps=["a2"])]))
        self.assertEqual(_enabled(ms, frozenset()), {"a1", "a2"})        # B offers a2 at once; A's deps don't hide it

    def test_guided_walk(self):
        r = item_row("q", it(S, script=SCRIPT), BOX)
        self.assertAlmostEqual(r["shortest"]["walk"], 0.2 + 0.05 * 3)
        self.assertAlmostEqual(r["typical"]["walk"], 1.0 + 0.2 * 3)

    def test_refusals(self):
        for bad, box in ((it([st("s1", after=["s2"]), st("s2", after=["s1"])]), BOX),     # D5: never completes
                         (it(S, script=[{"goal": "G."}]), BOX),                            # script names no step
                         (it(S), {k: v for k, v in BOX.items() if k != "done"})):          # no Done range
            with self.assertRaises(DurationsError):
                item_row("q", bad, box)

    def test_done(self):
        box = dict(BOX, done=[0.1, 0.3])
        a, b = item_row("q", it(S), BOX), item_row("q", it(S), box)
        self.assertAlmostEqual(b["typical"]["lesson"] - a["typical"]["lesson"], 0.3)
        self.assertAlmostEqual(b["shortest"]["test_any"] - a["shortest"]["test_any"], 0.1)

    def test_lesson_and_review(self):
        tab = table({"items": {"p": it(S, script=SCRIPT)}}, {"box": BOX, "speed": [1, 2]})
        m = node_minutes(["p"], tab)
        self.assertAlmostEqual(m["lesson"]["L"], 0.35 + 0.25 + 2 * 0.25)
        # decision 2026-12-01 "Lessons are priced at a careful correct run": the typical run at the slow speed 2
        t = item_row("p", it(S, script=SCRIPT), BOX)["typical"]
        self.assertAlmostEqual(m["lesson"]["tau"], 2 * (t["walk"] + t["lesson"] + 2 * t["test"]))
        self.assertAlmostEqual(m["lesson"]["H"], m["lesson"]["tau"] + 2 * t["walk"])   # a miss adds "Show me how"
        self.assertAlmostEqual(m["review"]["L"], 0.05)
        self.assertAlmostEqual(m["review"]["tau"], 2 * (t["test"] + t["walk"]))
        self.assertIsNone(node_minutes(["p", "missing"], tab))

    def test_zero_time_rejected(self):
        tab = table({"items": {"p": it([st("e")], prompt=0)}}, {"box": {"commit:drag": [0, 1], "sentences": [0, 1], "done": [0, 1]}, "speed": [1, 1]})
        with self.assertRaises(DurationsError):
            node_minutes(["p"], tab)


if __name__ == "__main__":
    unittest.main()
