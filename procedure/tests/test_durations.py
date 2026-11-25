"""Standard durations (note 44): award = upper envelope of payable executions; H covers every charged execution."""
import json, pathlib, shutil, sys, tempfile, unittest

HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE.parent))
from durations import run, task_durations  # noqa: E402


class Durations(unittest.TestCase):
    def test_fixture(self):
        out = run(HERE / "fixture")
        les, rev = out["lesson:compose"], out["review:compose"]
        # items: p1 has 5 commits, p2 has 4; one sentence each
        self.assertAlmostEqual(rev["tau"], 1.5 * (5 * 0.5 + 0.2))
        self.assertAlmostEqual(rev["L"], 0.8 * (4 * 0.1 + 0.05))
        self.assertAlmostEqual(les["tau"], 1.5 * (6 * 0.2 + 4 * (5 * 0.5 + 0.2)))
        self.assertAlmostEqual(les["L"], 0.8 * (6 * 0.05 + 3 * (4 * 0.1 + 0.05)))
        self.assertEqual(les["H"], les["tau"])
        self.assertAlmostEqual(out["_menu_spread_all_tasks"], max(les["spread"], rev["spread"]))

    def test_call_forms(self):
        bank = {"q": {"traces": [{"steps": [{"id": "s1", "kind": "call", "expansion": [{"id": "a"}, {"id": "b", "kind": "decision", "options": [1, 2, 3]}]}]}]}}
        box = {"commit": [1, 1], "extra_options": [1, 1], "sentences": [0, 0]}
        d = task_durations({"kind": "review", "items": ["q"]}, bank, box, [1, 1])
        self.assertEqual((d["L"], d["tau"]), (1, 4))  # compact: 1 commit; expanded: 2 commits + 2 extra options
        d = task_durations({"kind": "review", "items": ["q"], "form": "compact"}, bank, box, [1, 1])
        self.assertEqual(d["tau"], 1)

    def test_zero_time_rejected(self):
        bank = {"q": {"traces": [{"steps": [{"id": "s1"}]}]}}
        box = {"commit": [0, 1], "extra_options": [0, 1], "sentences": [0, 1]}
        with self.assertRaises(ValueError):
            task_durations({"kind": "review", "items": ["q"]}, bank, box, [1, 1])


if __name__ == "__main__":
    unittest.main()
