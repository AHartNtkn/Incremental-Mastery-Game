"""Research-ask construction trail (docs/research-asks.md): artefacts present and linked, A8 freeze."""
import pathlib, subprocess, sys, tempfile, unittest

HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE.parent))
from check_ask import check_text, frozen_errors  # noqa: E402

GOOD = """# Open problem 99: an example ask

2026-11-26. Procedure only (decision 2026-11-24). Built by `docs/research-asks.md`.

## 1. Decision record

Whether the planner uses a certified leaf value or keeps the provisional discount (status quo).

## 2. Inputs

| Input | Value | Source |
|---|---|---|
| Objective | gain, then bias | note 46 |
| Daily budget at the operating point | 15 minutes | game/src/core/game.ts |

Search terms: planner, discount, day log.

## 3. Domain

States reachable from empty on the stub course and on one root, the simplest instance.

## 4. What Claude derived

Every option has gain loss at most N nodes, the free guarantee; the options are finite and differ at the operating point.

## 5. Unknowns and cuts

| Unknown | Definition | Cut | Derivation of the cut |
|---|---|---|---|
| U1 | ratio of upper to lower leaf value at empty | 10 | note 46 §4 separates a one-year from a ten-year policy |

## 6. Outcomes

| Cell | Action |
|---|---|
| U1 at most 10 | use the leaf value |
| U1 above 10 | keep the discount |
| U1 not determined | keep the discount (no-decision) |

## 7. Questions

**Q1.** (U1) Give computable bounds on the reachable domain and their ratio on each instance.
"""


class Trail(unittest.TestCase):
    def test_good(self):
        self.assertEqual(check_text(GOOD), [])

    def test_missing_section(self):
        errs = check_text(GOOD.replace("## 4. What Claude derived", "## 4. Notes"))
        self.assertTrue(any("What Claude derived" in e for e in errs))

    def test_order(self):
        a = "## 3. Domain\n\nStates reachable from empty on the stub course and on one root, the simplest instance.\n\n"
        text = GOOD.replace(a, "") + "\n" + a
        self.assertTrue(any("order" in e for e in check_text(text)))

    def test_unsourced_input(self):
        text = GOOD.replace("| Objective | gain, then bias | note 46 |", "| Tolerance | 1% | — |")
        self.assertTrue(any("Tolerance" in e and "no source" in e for e in check_text(text)))

    def test_cut_needs_derivation(self):
        text = GOOD.replace("| 10 | note 46 §4 separates a one-year from a ten-year policy |", "| 1% | — |")
        self.assertTrue(any("U1 needs" in e for e in check_text(text)))

    def test_indicator_needs_a_proposition(self):
        ok = GOOD.replace("| 10 | note 46 §4 separates a one-year from a ten-year policy |", "| indicator: the leaf value is certified | — |")
        self.assertEqual(check_text(ok), [])
        bad = GOOD.replace("| 10 | note 46 §4 separates a one-year from a ten-year policy |", "| indicator: | — |")
        self.assertTrue(any("proposition" in e for e in check_text(bad)))

    def test_not_determined_row(self):
        text = GOOD.replace("| U1 not determined | keep the discount (no-decision) |", "| other | keep the discount (no-decision) |")
        self.assertTrue(any("U1 needs a row" in e for e in check_text(text)))

    def test_question_one_unknown(self):
        text = GOOD.replace("**Q1.** (U1)", "**Q1.** (U1, U2)")
        self.assertTrue(any("exactly one unknown" in e for e in check_text(text)))

    def test_question_without_unknown_row(self):
        text = GOOD + "\n**Q2.** (U2) Also say whether it is attained.\n"
        self.assertTrue(any("U2, which is not in the unknown table" in e for e in check_text(text)))


class Frozen(unittest.TestCase):
    def setUp(self):
        self.dir = pathlib.Path(tempfile.mkdtemp())
        self.note = self.dir / "99-open-problem-example.md"
        self.note.write_text(GOOD)
        git = lambda *a: subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *a],
                                        cwd=self.dir, check=True, capture_output=True)
        git("init", "-q")
        git("add", ".")
        git("commit", "-qm", "send")

    def test_unchanged_and_banner(self):
        self.assertEqual(frozen_errors(self.note), [])
        self.note.write_text(GOOD.replace("an example ask\n", "an example ask\n\n**Answered.** See the resolution.\n", 1))
        self.assertEqual(frozen_errors(self.note), [])

    def test_edit_below_banner(self):
        self.note.write_text(GOOD.replace("Give computable bounds", "Give tight computable bounds"))
        self.assertTrue(frozen_errors(self.note))

    def test_addendum_only(self):
        self.note.write_text(GOOD + "\n## Addendum 2026-11-27\n\nInvalidates no answer.\n")
        self.assertEqual(frozen_errors(self.note), [])
        self.note.write_text(GOOD + "\n## 8. More questions\n\nAsk more.\n")
        self.assertTrue(frozen_errors(self.note))

    def test_draft_not_frozen(self):
        draft = self.dir / "draft.md"
        draft.write_text(GOOD)
        self.assertEqual(frozen_errors(draft), [])


if __name__ == "__main__":
    unittest.main()
