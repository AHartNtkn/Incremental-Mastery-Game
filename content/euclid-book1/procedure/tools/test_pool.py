"""Book I's pool checks (tools/pool.py): a written problem passes only by the bank's checks and the step
types a sampled problem shows."""
import pathlib
import sys
import unittest

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pool as PL  # noqa: E402


class Valid(unittest.TestCase):
    """A written problem is valid only by the bank's checks and step types (tools/pool.py valid)."""
    FID = "supplemental_angles_two_right"

    def draw(self):
        """The family's first written problem, solved."""
        return PL.solved(self.FID, PL.written(self.FID)[0]["params"])

    def test_valid_problem(self):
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
