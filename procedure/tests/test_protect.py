"""procedure/hooks/protect.py on this repository's own declarations (note 66 §3): planted edits of a
derived file, the kernel record, a ledger, an ask draft and a new ask are refused; a chosen input passes."""
import json, pathlib, subprocess, sys, unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
HOOK = ROOT / "procedure" / "hooks" / "protect.py"


def decide(tool, path):
    r = subprocess.run([sys.executable, str(HOOK)], input=json.dumps({"tool_name": tool, "tool_input": {"file_path": path}}),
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


if __name__ == "__main__":
    unittest.main()
