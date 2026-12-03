"""Book I's pool selection (tools/pool.py): farthest first from the sampled problem by construct.far, the
refusals of invalid candidates, and that checking ahead (main) chooses exactly what checking each
candidate as it is reached would."""
import math
import pathlib
import random
import sys
import unittest

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pool as PL  # noqa: E402


def sequential(bank, cands, why, seeds):
    """The definition: each next problem is the valid candidate farthest from every problem chosen so far,
    a candidate checked when it is reached."""
    chosen, rest, out = list(bank), list(range(len(cands))), []
    while rest and len(out) < seeds:
        i = max(rest, key=lambda i: (min(PL.far(cands[i], c) for c in chosen), -i))
        rest.remove(i)
        if why(i) is None:
            out.append(i)
            chosen.append(cands[i])
    return out


def ahead(bank, cands, why, seeds):
    """main's loop: check every candidate the choice reaches, then choose again."""
    known, checks = {}, 0
    while True:
        out, passed, need = PL.choose(bank, cands, known, seeds)
        if not need:
            return out, passed, checks
        for i in need:
            known[i] = why(i)
            checks += 1


def pt(x, y):
    return {"A": {"pt": "A", "at": [x, y]}}


class Choose(unittest.TestCase):
    def test_farthest_first(self):
        bank = [pt(0.0, 0.0)]
        cands = [pt(0.1, 0.0), pt(0.9, 0.9), pt(0.5, 0.5), pt(0.9, 0.0)]
        out, passed, need = PL.choose(bank, cands, {0: None, 1: None, 2: None, 3: None}, seeds=3)
        self.assertEqual(need, [])
        self.assertEqual(out[0], 1)                     # the farthest from the bank problem
        self.assertEqual(out, sequential(bank, cands, lambda i: None, 3))
        self.assertFalse(passed)

    def test_invalid_is_passed_over(self):
        bank = [pt(0.0, 0.0)]
        cands = [pt(0.1, 0.0), pt(0.9, 0.9), pt(0.5, 0.5)]
        why = {0: None, 1: "a step type no sampled problem shows: X", 2: None}.get
        out, passed, _ = ahead(bank, cands, why, 2)
        self.assertNotIn(1, out)
        self.assertEqual(out, [2, 0])
        self.assertEqual(dict(passed), {"a step type no sampled problem shows: X": 1})

    def test_unknown_is_taken_as_valid(self):
        out, _, need = PL.choose([pt(0, 0)], [pt(0.2, 0), pt(0.8, 0)], {}, seeds=1)
        self.assertEqual((out, need), ([1], [1]))

    def test_fewer_valid_than_seeds(self):
        cands = [pt(0.1 * k, 0) for k in range(1, 5)]
        out, passed, _ = ahead([pt(0, 0)], cands, lambda i: "solver" if i % 2 else None, 10)
        self.assertEqual(sorted(out), [0, 2])
        self.assertEqual(passed["solver"], 2)

    def test_ahead_is_sequential(self):
        r = random.Random("test_pool")
        for _ in range(30):
            cands = [pt(r.random(), r.random()) for _ in range(40)]
            bad = {i for i in range(40) if r.random() < 0.3}
            why = lambda i: "bad" if i in bad else None  # noqa: E731
            out, _, _ = ahead([pt(0.5, 0.5)], cands, why, 12)
            self.assertEqual(out, sequential([pt(0.5, 0.5)], cands, why, 12))

    def test_far_is_construct_far(self):
        import construct
        self.assertIs(PL.far, construct.far)
        self.assertEqual(PL.far(pt(0, 0), pt(0, 0)), 0.0)
        self.assertAlmostEqual(PL.far(pt(0, 0), pt(1, 0)), math.log(2))

    def test_pool_size_is_derived(self):
        self.assertEqual(PL.SEEDS, PL.POOL_PROBLEMS - 1)


class Valid(unittest.TestCase):
    """A candidate is valid only by the bank's checks and step types (tools/pool.py valid)."""
    FID = "supplemental_angles_two_right"

    def draw(self):
        r = random.Random("test_pool")
        while True:
            s = PL.solved(self.FID, PL.sweep.draw(self.FID, r))
            if s and not isinstance(s, str):
                return s

    def test_valid_candidate(self):
        why, stored = PL.valid(self.FID, *self.draw())
        self.assertIsNone(why)
        self.assertTrue(stored and all(t["steps"] for t in stored))

    def test_unsampled_step_type_refused(self):
        old = PL._BANK_TYPES
        PL._BANK_TYPES = set()
        try:
            why, stored = PL.valid(self.FID, *self.draw())
        finally:
            PL._BANK_TYPES = old
        self.assertTrue(why.startswith("a step type no sampled problem shows"))
        self.assertIsNone(stored)

    def test_failed_check_refused(self):
        # a worked solution whose last step states something its inputs do not give: the replay refuses it
        params, g, traces = self.draw()
        for _, t in traces:
            t.steps[-1]["result"] = ["=", ["R"], ["R", "R"]]
        why, stored = PL.valid(self.FID, params, g, traces)
        self.assertIsNotNone(why)
        self.assertIsNone(stored)


if __name__ == "__main__":
    unittest.main()
