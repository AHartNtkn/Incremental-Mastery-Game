"""Standard durations (note 44; note 67 §4; review 2 of durations): items priced as the engine runs them
in each mode (lesson, test, guided walk), refusals at offered sites under the per-site bound only, per-method
dependencies, refusal of unbounded or uncompletable items, and the protocols composed over a node's pool."""
import pathlib, sys, unittest

HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE.parent))
from durations import DurationsError, _enabled, _methods, item_row, node_minutes, table  # noqa: E402

BOX = {"commit:entry": [0.1, 0.5], "commit:drag": [0.2, 0.4], "extra_options": [0.02, 0.1], "sentences": [0.05, 0.2],
       "undo": [0.01, 0.03], "done": [0.0, 0.0]}


def st(sig, mode="entry", deps=(), after=(), key=None, responses=3):
    return {"sig": sig, "kind": "op", "mode": mode, "deps": list(deps), "after": list(after), "key": key or f"k{sig}",
            "responses": responses}


def it(*methods, per=1, undo=(0, 0, 0), script=(), fb="No.", prompt=1, budget=2, at_commit=True):
    return {"methods": [{"method": f"m{i}", "steps": m} for i, m in enumerate(methods)], "budget": budget,
            "cap": {"kept": budget, "refused_per_site": per, "undo": dict(zip(("lesson", "guide", "test"), undo)),
                    "kept_at_commit": {"lesson": True, "guide": True, "test": at_commit}, "done_after_act": True},
            "prompt_sentences": prompt, "script": list(script), "feedback": {"lesson": fb, "test": None}}


S = [st("s1"), st("s2", deps=["s1"])]
SCRIPT = [{"key": "ks1", "goal": "G.", "direction": "D."}, {"key": "ks2", "goal": "", "direction": ""}]


class Durations(unittest.TestCase):
    def test_lesson_exact(self):
        r = item_row("q", it(S), BOX)
        self.assertAlmostEqual(r["lesson"][0], 0.1 + 0.1 + 0.05)
        # s1 kept (0.5), one refusal at s1 and one at s2 (0.5 + 0.2 feedback each), and the ending one at s2
        # and the prompt's line; one practice instance has one Done (theory/127)
        self.assertAlmostEqual(r["lesson"][1], 0.5 + 3 * 0.7 + 0.2)

    def test_no_item_total_and_other_methods_sites(self):
        b = [st("s1"), st("s3", mode="drag", deps=["s1"])]
        r = item_row("q", it(S, b), BOX)
        # after s1 both methods are alive: s2 and s3 are offered; one refusal at each of s1, s2, s3, one more ends
        self.assertAlmostEqual(r["lesson"][1], 0.5 + 0.7 + 0.7 + 0.6 + 0.7 + 0.2)

    def test_dependencies_per_method(self):
        ms = _methods("q", it([st("a1"), st("a2", deps=["a1"])], [st("a2"), st("b1", deps=["a2"])]))
        self.assertEqual(_enabled(ms, frozenset()), {"a1", "a2"})        # B offers a2 at once; A's deps don't hide it

    def test_test_mode(self):
        r = item_row("q", it(S), BOX)
        self.assertAlmostEqual(r["test"][1], 1.0 + 0.5 + 0.2)               # budget + 1 kept (110 §4a open)
        self.assertAlmostEqual(r["test_any"][0], 0.05)
        # review 3 R3-1: a wrong commit is kept and leaves its step on offer, so the budget can be spent there
        r = item_row("q", it([st("s1", mode="drag"), st("s2", deps=["s1"])], budget=5), BOX)
        self.assertAlmostEqual(r["test"][1], 0.4 + 5 * 0.5 + 0.2)            # s1 right, then five kept at s2

    def test_guided_walk(self):
        r = item_row("q", it(S, script=SCRIPT), BOX)
        self.assertAlmostEqual(r["walk"][0], 0.2 + 0.05 * 3)
        # ended at step 1 after its one allowed refusal: 1.6 + 2 x 0.7; plus prompt, goal and direction lines
        self.assertAlmostEqual(r["walk"][1], 3.0 + 0.2 * 3)

    def test_refusals(self):
        no_undo = it(S); no_undo["cap"]["undo"] = None
        no_undo_box = {k: v for k, v in BOX.items() if k != "undo"}
        one_flag = it(S); one_flag["cap"]["kept_at_commit"] = True    # 110 r16: published per mode, not one flag
        for bad, box in ((it(S, at_commit=False), BOX), (one_flag, BOX),
                         (it([st("s1", after=["s2"]), st("s2", after=["s1"])]), BOX),     # D5: never completes
                         (it(S, script=[{"goal": "G."}]), BOX),                            # script names no step
                         (it(S, undo=(1, 0, 0)), no_undo_box)):                            # undo with no box range
            with self.assertRaises(DurationsError):
                item_row("q", bad, box)

    def test_unbounded_tries_and_undo(self):
        # no bound on refused tries or undo (decision 2026-12-01): the worst case is None, the rest stands
        no_undo = it(S, script=SCRIPT); no_undo["cap"].pop("undo")
        for x in (no_undo, it(S, per=None, script=SCRIPT)):
            r = item_row("q", x, BOX)
            self.assertIsNone(r["lesson"][1])
            self.assertIsNone(r["walk"][1])
            self.assertAlmostEqual(r["lesson"][0], 0.1 + 0.1 + 0.05)
            self.assertGreater(r["typical"]["lesson"], 0)
        self.assertIsNone(item_row("q", no_undo, BOX)["test"][1])
        self.assertIsNotNone(item_row("q", it(S, per=None), BOX)["test"][1])

    def test_undo_bound(self):
        r = item_row("q", it(S, undo=(1, 0, 0)), BOX)
        # two commits (1.0), a refusal at each site (1.4) and one more (0.7), an undo and a redo (0.03 + 0.5), the prompt
        self.assertAlmostEqual(r["lesson"][1], 1.0 + 1.4 + 0.7 + (0.03 + 0.5) + 0.2)

    def test_done(self):
        # every run ends with a Done, and a practice instance has only that one (theory/127); a test's Done
        # covers 110 §4a's F1, budget + 1 commits its F2
        box = dict(BOX, done=[0.1, 0.3])
        a, b = item_row("q", it(S), BOX), item_row("q", it(S), box)
        self.assertAlmostEqual(b["lesson"][1] - a["lesson"][1], 0.3)
        self.assertAlmostEqual(b["test"][1] - a["test"][1], 0.3)
        self.assertAlmostEqual(b["test_any"][0] - a["test_any"][0], 0.1)
        with self.assertRaises(DurationsError):
            item_row("q", it(S), {k: v for k, v in BOX.items() if k != "done"})

    def test_lesson_and_review(self):
        tab = table({"items": {"p": it(S, script=SCRIPT)}}, {"box": BOX, "speed": [1, 2]})
        m = node_minutes(["p"], tab)
        self.assertAlmostEqual(m["lesson"]["L"], 0.35 + 0.25 + 2 * 0.25)
        # decision 2026-12-01 "Lessons are priced at a careful correct run": the typical run (walk 1.6,
        # lesson 1.2, test 1.2 here), at the slow speed 2
        t = item_row("p", it(S, script=SCRIPT), BOX)["typical"]
        self.assertAlmostEqual(m["lesson"]["tau"], 2 * (t["walk"] + t["lesson"] + 2 * t["test"]))
        self.assertAlmostEqual(m["lesson"]["H"], m["lesson"]["tau"] + 2 * t["walk"])   # a miss adds "Show me how"
        self.assertAlmostEqual(m["review"]["L"], 0.05)
        self.assertAlmostEqual(m["review"]["tau"], 2 * (t["test"] + t["walk"]))
        self.assertIsNone(node_minutes(["p", "missing"], tab))

    def test_zero_time_rejected(self):
        tab = table({"items": {"p": it([st("e")], prompt=0)}}, {"box": {"commit:entry": [0, 1], "sentences": [0, 1], "done": [0, 1]}, "speed": [1, 1]})
        with self.assertRaises(DurationsError):
            node_minutes(["p"], tab)


if __name__ == "__main__":
    unittest.main()
