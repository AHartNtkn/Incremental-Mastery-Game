"""procedure/hooks/protect.py on this repository's own declarations (note 66 §3): planted edits of a
derived file, the kernel record, a ledger, an ask draft and a new ask are refused; a chosen input passes."""
import json, pathlib, subprocess, sys, unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
HOOK = ROOT / "procedure" / "hooks" / "protect.py"


def decide(tool, path, **inp):
    r = subprocess.run([sys.executable, str(HOOK)], input=json.dumps({"tool_name": tool, "tool_input": {"file_path": path, **inp}}),
                       capture_output=True, text=True, cwd=ROOT)
    return json.loads(r.stdout)["hookSpecificOutput"]["permissionDecision"] if r.stdout.strip() else "allow"


class ProtectTest(unittest.TestCase):
    def test_derived_and_records_are_refused(self):
        for p in ("content/grade4/procedure/split.json", "content/euclid-book1/procedure/bank/cop1889_8.json",
                  "procedure/kernel.json", "content/grade4/procedure/ledger.json", "docs/ask-drafts/x.json",
                  "docs/theory/999-open-problem-x.md", "content/grade4/dag.json"):
            self.assertEqual(decide("Edit" if "999" not in p else "Write", p), "deny", p)

    def test_chosen_inputs_pass(self):
        for p in ("content/grade4/procedure/domain/items.csv", "content/euclid-book1/procedure/tools/solve.py",
                  "content/grade4/procedure/productions.py", "docs/decisions.md"):
            self.assertEqual(decide("Edit", p), "allow", p)


    def test_numbered_notes_come_from_the_allocator(self):
        self.assertEqual(decide("Write", "docs/theory/999-some-note.md", content="# x"), "deny")
        self.assertEqual(decide("Edit", "docs/theory/README.md", old_string="Next free number: **", new_string="Next free number: **9"), "deny")
        self.assertEqual(decide("Edit", "docs/theory/README.md", old_string="# ", new_string="# "), "allow")
        self.assertEqual(decide("Edit", "docs/theory/66-tools-as-the-only-write-path-resolution.md", old_string="a", new_string="a"), "allow")

    def test_generated_parts_and_records(self):
        self.assertEqual(decide("Edit", "docs/status.md", old_string="<!-- status:end -->", new_string="- hand line\n<!-- status:end -->"), "deny")
        self.assertEqual(decide("Edit", "CLAUDE.md", old_string="## Repo conventions", new_string="## Repo conventions"), "allow")
        self.assertEqual(decide("Edit", "docs/reviews/research-question-quality.md", old_string="| A | Well-posed, and the answer set a decision | ",
                                new_string="| A | Well-posed, and the answer set a decision | 99, "), "deny")
        for p in ("procedure/tool-reviews.json", "docs/theory/certificates/ledger.json", "game/ledger.json"):
            self.assertEqual(decide("Write", p, content="{}"), "deny", p)

    def test_decision_headings_come_from_decide(self):
        self.assertEqual(decide("Edit", "docs/decisions.md", old_string="# Decisions\n", new_string="# Decisions\n\n## 2099-01-01. Hand entry\n"), "deny")
        self.assertEqual(decide("Edit", "docs/decisions.md", old_string="Things agreed on", new_string="Things agreed on"), "allow")


if __name__ == "__main__":
    unittest.main()
