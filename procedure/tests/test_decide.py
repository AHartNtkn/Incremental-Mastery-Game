"""procedure/decide.py (T6): one heading format, the banner written in each superseded text in the same
run, refusals before anything is written; verify's decision_findings (a reproduction) finds a
Supersedes target without its banner."""
import pathlib, sys, tempfile, unittest

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import decide, verify  # noqa: E402


class DecideTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        r = self.root = pathlib.Path(self.tmp.name)
        (r / "docs").mkdir()
        self.dec = r / "docs" / "decisions.md"
        self.dec.write_text("# Decisions\n\n## 2026-01-01. Old rule\n\nBody.\n")
        (r / "docs" / "plan.md").write_text("# Plan\n\nIntro.\n\n## Step two\n\nDo it.\n")
        self.saved = decide.ROOT, decide.DECISIONS
        decide.ROOT, decide.DECISIONS = r, self.dec

    def tearDown(self):
        decide.ROOT, decide.DECISIONS = self.saved
        self.tmp.cleanup()

    def test_add_writes_entry_and_banner(self):
        h = decide.add("New rule", "Claude", "Do X.", "Because Y.", "the plan", ["docs/plan.md#Step two"], date="2026-02-02")
        self.assertEqual(h, "2026-02-02. New rule")
        text = self.dec.read_text()
        self.assertIn("## 2026-02-02. New rule\n\n**Who:** Claude\n\n**What.** Do X.\n\n**Why.** Because Y.", text)
        self.assertIn("**Supersedes:** `docs/plan.md#Step two`", text)
        plan = (self.root / "docs" / "plan.md").read_text()
        self.assertIn('## Step two\n\n> **Superseded** by [decisions.md, "2026-02-02. New rule"](decisions.md#2026-02-02-new-rule)', plan)
        self.assertEqual(verify.decision_findings(self.root), [])

    def test_whole_file_banner_goes_under_the_title(self):
        decide.add("Replace plan", "Claude", "w", "y", supersedes=["docs/plan.md"], date="2026-02-03")
        self.assertTrue((self.root / "docs" / "plan.md").read_text().startswith("# Plan\n\n> **Superseded**"))

    def test_refusals_write_nothing(self):
        import os
        before = os.stat(self.dec).st_mtime_ns     # a refusal writes nothing (note 115 R6: by mtime)
        for kw in ({"supersedes": ["docs/none.md"]}, {"supersedes": ["docs/plan.md#No such"]}):
            with self.assertRaises(decide.DecideError):
                decide.add("T", "Claude", "w", "y", date="2026-02-02", **kw)
        with self.assertRaises(decide.DecideError):
            decide.add("Old rule", "Claude", "w", "y", date="2026-01-01")
        with self.assertRaises(decide.DecideError):
            decide.add("T", "Claude", "", "y")
        self.assertEqual(os.stat(self.dec).st_mtime_ns, before)

    def test_verify_finds_a_missing_banner(self):
        with open(self.dec, "a") as f:
            f.write("\n## 2026-03-03. Hand entry\n\n**Supersedes:** `docs/plan.md#Step two`\n")
        self.assertIn("no banner pointing back", " ".join(verify.decision_findings(self.root)))


    def test_licenses_line_and_banner_placement(self):
        decide.add("L", "Claude", "w", "y", licenses=["procedure/x.py"], supersedes=["docs/plan.md#Step two"], date="2026-02-04")
        text = self.dec.read_text()
        self.assertIn("**Licenses:** `procedure/x.py`", text)
        self.assertTrue(verify.licenses("2026-02-04. L", "procedure/x.py", text))
        self.assertFalse(verify.licenses("2026-02-04. L", "procedure/y.py", text))
        for g in ("**", "procedure/**", "*.py", "procedure/*", "procedure/**/x.py"):
            with self.assertRaises(decide.DecideError):
                decide.add("V" + g, "Claude", "w", "y", licenses=[g], date="2026-02-05")
        self.assertTrue(verify.names_files("procedure/*.py") and verify.names_files("game/pipeline.json"))
        plan = self.root / "docs" / "plan.md"           # move the banner under another heading
        t = plan.read_text()
        b = next(l for l in t.split("\n") if l.startswith("> **Superseded**"))
        plan.write_text(t.replace(b + "\n", "").replace("Intro.", "Intro.\n\n" + b))
        self.assertIn("under that heading", " ".join(verify.decision_findings(self.root)))


if __name__ == "__main__":
    unittest.main()
