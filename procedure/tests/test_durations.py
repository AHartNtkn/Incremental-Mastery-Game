"""Standard durations (note 44; note 67 §4): features counted from the compiled items, per-item
envelopes, the lesson and review protocols of note 42 composed over a node's pool."""
import pathlib, sys, unittest

HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE.parent))
from durations import DurationsError, item_row, node_minutes, table  # noqa: E402

BOX = {"commit:entry": [0.1, 0.5], "commit:drag": [0.2, 0.4], "extra_options": [0.02, 0.1], "sentences": [0.05, 0.2]}


def it(steps, refused, script=(), feedback="Not the step's result.", prompt=1):
    return {"methods": [{"method": "m", "steps": steps}], "cap": {"kept": len(steps), "refused_in_lesson": refused},
            "prompt_sentences": prompt, "script": list(script), "feedback": {"lesson": feedback, "test": None}}


S1 = [{"kind": "op", "mode": "entry"}, {"kind": "decision", "mode": "drag", "options": 4}]


class Durations(unittest.TestCase):
    def test_item_row(self):
        r = item_row("q", it(S1, 1, [{"goal": "Why.", "direction": "Do."}]), BOX)
        self.assertAlmostEqual(r["item"][0], 0.1 + 0.2 + 3 * 0.02 + 0.05)
        dearest = 0.4 + 3 * 0.1
        self.assertAlmostEqual(r["item"][1], 0.5 + dearest + 1 * dearest + 0.2)
        self.assertEqual(r["example"], [0.05 * 3, 0.2 * 3])          # prompt + goal + direction
        self.assertAlmostEqual(r["feedback"][1], 0.2 * 1 * 1)         # one refused commit, one line

    def test_kinds_need_a_box(self):
        with self.assertRaises(DurationsError):
            item_row("q", it([{"kind": "op", "mode": "voice"}], 1), BOX)
        box = dict(BOX, **{"commit:entry:keypad": [1, 1]})
        r = item_row("q", it([{"kind": "op", "mode": "entry", "template": "keypad"}], 0, prompt=0), box)
        self.assertEqual(r["item"], [1, 1])                           # the template box takes precedence

    def test_no_cap_refused(self):
        with self.assertRaises(DurationsError):
            item_row("q", it(S1, None), BOX)

    def test_lesson_and_review(self):
        tab = table({"items": {"p": it(S1, 0, prompt=0, feedback=""), "q": it(S1[:1], 0, prompt=0, feedback="")}},
                    {"box": BOX, "speed": [1, 2]})
        m = node_minutes(["p", "q"], tab)
        lo, hi = 0.1, 0.5 + 0.4 + 3 * 0.1             # q shortest; p longest (cap = its two commits)
        self.assertAlmostEqual(m["lesson"]["L"], 3 * lo)
        self.assertAlmostEqual(m["lesson"]["tau"], 2 * 4 * hi)
        self.assertEqual(m["lesson"]["H"], m["lesson"]["tau"])
        self.assertAlmostEqual(m["review"]["tau"], 2 * hi)
        self.assertIsNone(node_minutes(["p", "missing"], tab))

    def test_zero_time_rejected(self):
        tab = table({"items": {"p": it([{"kind": "op", "mode": "entry"}], 0, prompt=0)}},
                    {"box": {"commit:entry": [0, 1], "sentences": [0, 1]}, "speed": [1, 1]})
        with self.assertRaises(DurationsError):
            node_minutes(["p"], tab)


if __name__ == "__main__":
    unittest.main()
