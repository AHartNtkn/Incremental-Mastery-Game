"""procedure/note.py, the one allocator of theory-note numbers (T5), and verify's re-derivation of the
index (theory_findings, an independent reproduction): a number is taken once, the index row and the
counter move with it, and only an open problem and its resolution share a number."""
import pathlib, sys, tempfile, unittest

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import note, verify  # noqa: E402

INDEX = """# Theory

Next free number: **3**

## Research

| Note | Kind | Status | Governs |
|---|---|---|---|
| [1](1-a.md) | Reference | Done | a |
| [2](2-open-problem-b.md) | Question | Open | b |

## Reviews

| Note | Kind | Status | Governs |
|---|---|---|---|
"""


class NoteTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = pathlib.Path(self.tmp.name)
        th = self.th = self.root / "docs" / "theory"
        th.mkdir(parents=True)
        (th / "README.md").write_text(INDEX)
        (th / "1-a.md").write_text("# 1\n")
        (th / "2-open-problem-b.md").write_text("# 2\n")
        self.saved = note.THEORY, note.INDEX, note.ROOT
        note.THEORY, note.INDEX, note.ROOT = th, th / "README.md", self.root

    def tearDown(self):
        note.THEORY, note.INDEX, note.ROOT = self.saved
        self.tmp.cleanup()

    def test_new_takes_the_counter_and_writes_row_and_skeleton(self):
        n, path = note.new("c-rule", "C", "research", "Research", "the c rule")
        self.assertEqual(n, 3)
        self.assertTrue(path.name.startswith("3-c-rule"))
        idx = (self.th / "README.md").read_text()
        self.assertIn("Next free number: **4**", idx)
        self.assertIn(f"| [3]({path.name}) | Claude's research | In progress | the c rule |", idx)
        self.assertLess(idx.index(path.name), idx.index("## Reviews"))   # in the section named
        self.assertEqual(verify.theory_findings(self.root), [])

    def test_resolution_keeps_the_problems_number_once(self):
        n, path = note.new("b", "B answered", "research", "Research", "b", resolves=2)
        self.assertEqual((n, path.name), (2, "2-b-resolution.md"))
        self.assertIn("Next free number: **3**", (self.th / "README.md").read_text())
        self.assertEqual(verify.theory_findings(self.root), [])
        with self.assertRaises(note.NoteError):
            note.new("b2", "again", "research", "Research", "b", resolves=2)
        with self.assertRaises(note.NoteError):
            note.new("x", "not a problem", "research", "Research", "x", resolves=1)

    def test_refusals(self):
        with self.assertRaises(note.NoteError):
            note.new("Bad Slug", "t", "research", "Research", "g")
        with self.assertRaises(note.NoteError):
            note.new("ok", "t", "research", "No such section", "g")
        (self.th / "3-squatter.md").write_text("# 3\n")       # written around the allocator
        with self.assertRaises(note.NoteError):
            note.new("ok", "t", "research", "Research", "g")

    def test_verify_finds_disagreements(self):
        (self.th / "5-stray.md").write_text("# 5\n")
        (self.th / "1-dup.md").write_text("# 1\n")
        errs = " ".join(verify.theory_findings(self.root))
        self.assertIn("5-stray.md has no row", errs)
        self.assertIn("number 1 is used by", errs)
        self.assertIn("not above the highest note, 5", errs)

    def test_verify_finds_a_note_with_two_rows(self):
        idx = self.th / "README.md"
        idx.write_text(idx.read_text().replace("| [1](1-a.md) | Reference | Done | a |\n",
                                               "| [1](1-a.md) | Reference | Done | a |\n| [1](1-a.md) | Reference | Superseded | a |\n"))
        self.assertIn("notes: 1-a.md has 2 rows in docs/theory/README.md", " ".join(verify.theory_findings(self.root)))


if __name__ == "__main__":
    unittest.main()
