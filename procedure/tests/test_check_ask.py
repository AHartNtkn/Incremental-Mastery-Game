"""Research-ask shape check (docs/research-asks.md): sections, outcome rows, checklist, latitude, Q12 freeze."""
import pathlib, subprocess, sys, tempfile, unittest

HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE.parent))
from check_ask import check_text, frozen_errors  # noqa: E402

CHECKLIST = "\n".join(f"- Q{i}: met as described in the section that carries it." for i in range(1, 21))

GOOD = f"""# Open problem 99: an example ask

2026-11-26. Procedure only (decision 2026-11-24). Written to `docs/research-asks.md`.

## 1. Decision this sets

| Outcome | What the project does |
|---|---|
| Q1 positive: a bound below the threshold of ten | the planner uses it |
| Q1 negative: no bound below ten (no-decision outcome) | nothing changes; the log keeps the trivial bound |

## 2. What is settled here

The trivial bound holds for every policy, by the argument given here in full.

## 3. Hard constraints

- C1. The objective of note 46, gain then bias, with its source.

## 4. Definitions

- The operating point is a course of 200 nodes at 15 minutes, from note 11.

## 5. Questions

**Q1. A bound.** Give a computable bound and its value on the benchmarks.

## 6. What the answer must be

A formula with its cost per evaluation and its error.

## 7. Domain and operating point

The bound is finite on the simplest instance, one node, and at the operating
point; the domain is the states reachable from empty, and the objective
separates the options there.

## 8. Latitude check

Two compliant answers differ only in their numbers against the threshold.

## 9. Pre-send review

A fresh reviewer tried a useless compliant answer, looked for an infinite
quantity at the operating point, and found no premise or parameter without
a source.

## 10. Standard checklist

{CHECKLIST}
"""


class Shape(unittest.TestCase):
    def test_good(self):
        self.assertEqual(check_text(GOOD), [])

    def test_missing_section(self):
        errs = check_text(GOOD.replace("## 9. Pre-send review", "## 9. Notes"))
        self.assertTrue(any("Pre-send review" in e for e in errs))

    def test_question_without_outcome_rows(self):
        text = GOOD.replace("**Q1. A bound.**", "**Q1. A bound.** More.\n\n**Q2. Another.** Ask it")
        self.assertTrue(any("Q2 has 0 outcome" in e for e in check_text(text)))

    def test_latitude_phrase(self):
        text = GOOD.replace("Give a computable bound", "For an objective you state, give a bound")
        self.assertTrue(any("objective you state" in e for e in check_text(text)))

    def test_unsourced_convention(self):
        text = GOOD.replace("- C1. The objective", "- C0. The hazard range is a declared convention.\n\n- C1. The objective")
        self.assertTrue(any("declared convention" in e for e in check_text(text)))

    def test_review_must_try_operating_point(self):
        text = GOOD.replace("one node, and at the operating\npoint; the domain", "one node; the domain")
        text = text.replace("separates the options there", "separates the options")
        text = text.replace("quantity at the operating point", "quantity")
        errs = check_text(text)
        self.assertTrue(any("Pre-send review" in e and "operating point" in e for e in errs))
        self.assertTrue(any("Q15" in e for e in errs))

    def test_checklist_line_per_item(self):
        text = GOOD.replace("- Q17: met as described in the section that carries it.\n", "")
        self.assertTrue(any("no line for Q17" in e for e in check_text(text)))


class Frozen(unittest.TestCase):
    def setUp(self):
        self.dir = pathlib.Path(tempfile.mkdtemp())
        self.note = self.dir / "99-open-problem-example.md"
        self.note.write_text(GOOD)
        git = lambda *a: subprocess.run(["git", *a], cwd=self.dir, check=True, capture_output=True)
        git("init", "-q")
        git("-c", "user.name=t", "-c", "user.email=t@t", "add", ".")
        git("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "send")

    def test_unchanged_and_banner(self):
        self.assertEqual(frozen_errors(self.note), [])
        self.note.write_text(GOOD.replace("# Open problem 99: an example ask\n", "# Open problem 99: an example ask\n\n**Answered.** See the resolution.\n"))
        self.assertEqual(frozen_errors(self.note), [])

    def test_edit_below_banner(self):
        self.note.write_text(GOOD.replace("Give a computable bound", "Give a tight computable bound"))
        self.assertTrue(frozen_errors(self.note))

    def test_addendum_allowed(self):
        self.note.write_text(GOOD + "\n## Addendum 2026-11-27\n\nInvalidates no answer.\n")
        self.assertEqual(frozen_errors(self.note), [])
        self.note.write_text(GOOD + "\n## Q3. A new question\n\nAsk more.\n")
        self.assertTrue(frozen_errors(self.note))

    def test_draft_not_frozen(self):
        draft = self.dir / "draft.md"
        draft.write_text(GOOD)
        self.assertEqual(frozen_errors(draft), [])


if __name__ == "__main__":
    unittest.main()
