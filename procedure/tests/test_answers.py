"""procedure/answers.py: the storehouse case of 2026-12-01 is refused, and a named replacement passes."""
import pathlib, subprocess, sys, tempfile, unittest

HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE.parent))
import answers  # noqa: E402

REG = """# Q
## Registry
| ID | Question | Asked | Current answer | Implemented by | Status |
|---|---|---|---|---|---|
| Q-PACING | money that matters? | The project lead | a store cap | `game/economy.ts::export const capacity` | Answered |
## Answers removed
| ID | Answer removed | Removed in | Replaced by | Approved by | Proposed path |
|---|---|---|---|---|---|
{removed}
## Questions withdrawn
| ID | Question | Withdrawn by |
|---|---|---|
"""


class Storehouse(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = pathlib.Path(self.tmp.name)
        (self.root / "docs/theory").mkdir(parents=True)
        (self.root / "docs/theory/README.md").write_text("")
        (self.root / "game").mkdir()
        self.code = self.root / "game/economy.ts"
        self.code.write_text("export const capacity = (p) => 1.92 * p;\n")
        self.reg = self.root / "docs/questions.md"
        self.reg.write_text(REG.format(removed=""))
        git = lambda *a: subprocess.run(["git", "-C", str(self.root), *a], check=True, capture_output=True)
        git("init", "-q"); git("add", "-A")
        git("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "base")
        self.old, answers.ROOT = answers.ROOT, self.root

    def tearDown(self):
        answers.ROOT = self.old
        self.tmp.cleanup()

    def test_deleting_the_code_is_refused(self):
        self.code.write_text("// the store has no capacity\n")
        self.assertTrue(any("capacity" in e for e in answers.check()))

    def test_dropping_the_anchor_without_replacement_is_refused(self):
        self.code.write_text("// gone\n")
        self.reg.write_text(REG.format(removed="| Q-PACING | `game/economy.ts::export const capacity` | x | nothing yet | Claude | y |")
                            .replace("`game/economy.ts::export const capacity`", "—", 1))
        self.assertTrue(any("no replacement" in e for e in answers.check()))

    def test_a_named_replacement_passes(self):
        self.code.write_text("export const reserve = 1;\n")
        reg = REG.format(removed="| Q-PACING | `game/economy.ts::export const capacity` | x | a reserve rule | The project lead | - |")
        self.reg.write_text(reg.replace("| `game/economy.ts::export const capacity` | Answered", "| `game/economy.ts::export const reserve` | Answered"))
        self.assertEqual(answers.check(), [])

    def test_a_moved_file_is_followed(self):
        (self.root / "game/core").mkdir()
        self.code.rename(self.root / "game/core/economy.ts")
        self.reg.write_text(REG.format(removed="").replace("`game/economy.ts::", "`game/core/economy.ts::"))
        self.assertEqual(answers.check(), [])

    def test_a_question_leaves_only_by_the_project_lead(self):
        self.reg.write_text(REG.format(removed="").split("| Q-PACING")[0] + "## Questions withdrawn\n| Q-PACING | x | Claude |\n")
        self.assertTrue(any("left the registry" in e for e in answers.check()))


if __name__ == "__main__":
    unittest.main()
