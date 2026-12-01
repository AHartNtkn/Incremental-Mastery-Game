"""procedure/note.py, the one allocator of theory-note numbers (T5), and verify's re-derivation of the
index (theory_findings, an independent reproduction): a number is taken once, the index row and the
counter move with it, only an ask and its answer share a number, and an answered ask moves to the
archive with its links."""
import pathlib, sys, tempfile, unittest

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import note  # noqa: E402

INDEX = """# Theory

Next free number: **3**

## Research

| Note | Kind | Status | Governs |
|---|---|---|---|
| [1](1-a.md) | Reference | Done | a |
| [2](2-b-ask.md) | Open ask | Open | b |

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
        (th / "2-b-ask.md").write_text("# 2\n")
        (th / "1-a.md").write_text("# 1\n\nSee [2](2-b-ask.md).\n")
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

    def test_answer_keeps_the_asks_number_and_archives_the_ask(self):
        n, path = note.new("b", "B answered", "research", "Research", "b", resolves=2)
        self.assertEqual((n, path.name, path.parent.name), (2, "2-b-answer.md", "archive"))
        self.assertTrue((self.th / "archive" / "2-b-ask.md").exists())
        self.assertFalse((self.th / "2-b-ask.md").exists())
        self.assertIn("(archive/2-b-ask.md)", (self.th / "1-a.md").read_text())
        self.assertIn("Next free number: **3**", (self.th / "README.md").read_text())
        with self.assertRaises(note.NoteError):
            note.new("b2", "again", "research", "Research", "b", resolves=2)
        with self.assertRaises(note.NoteError):
            note.new("x", "not an ask", "research", "Research", "x", resolves=1)

    def test_names_say_what_a_note_is(self):
        _, research = note.new("c", "C", "research", "Research", "c")
        _, ask = note.new("d", "D", "ask", "Research", "d")
        self.assertEqual((research.name, ask.name), ("3-c.md", "4-d-ask.md"))

    def test_refusals(self):
        with self.assertRaises(note.NoteError):
            note.new("Bad Slug", "t", "research", "Research", "g")
        with self.assertRaises(note.NoteError):
            note.new("ok", "t", "research", "No such section", "g")
        (self.th / "3-squatter.md").write_text("# 3\n")       # written around the allocator
        with self.assertRaises(note.NoteError):
            note.new("ok", "t", "research", "Research", "g")


if __name__ == "__main__":
    unittest.main()
