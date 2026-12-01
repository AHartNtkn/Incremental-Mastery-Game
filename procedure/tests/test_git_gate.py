"""procedure/hooks/git_gate.py through git itself, in a scratch repository (pipeline review 1, F1-F2):
the commit gate judges what is staged, not the working tree; merges are gated; a cherry-pick that no
commit hook sees is refused at push; a sent ask is snapshotted after the commit on main."""
import json, os, pathlib, shutil, subprocess, sys, tempfile, unittest

PROC = pathlib.Path(__file__).resolve().parent.parent
ID = ["-c", "user.email=a@b", "-c", "user.name=t"]


def sh(cwd, *cmd, ok=True, env=None):
    r = subprocess.run(list(cmd), cwd=cwd, capture_output=True, text=True, env=env)
    if ok and r.returncode != 0:
        raise AssertionError(f"{cmd}: {r.stdout}\n{r.stderr}")
    return r


class GitGateTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        t = self.t = pathlib.Path(self.tmp.name) / "repo"
        (t / "procedure" / "hooks").mkdir(parents=True)
        for f in ("verify.py", "pipeline.py"):
            shutil.copy(PROC / f, t / "procedure" / f)
        shutil.copy(PROC / "hooks" / "git_gate.py", t / "procedure" / "hooks" / "git_gate.py")
        shutil.copytree(PROC / "githooks", t / "procedure" / "githooks")
        (t / "docs" / "theory").mkdir(parents=True)
        (t / "docs" / "decisions.md").write_text("# Decisions\n\n## 2026-01-01. Old rule\n\n**Licenses:** `procedure/*.py`, `procedure/kernel.json`\n")
        (t / "procedure" / "kernel.json").write_text(json.dumps({"classes": {"procedure": ["procedure/*.py"]}}))
        sh(t, "git", "init", "-q", "-b", "main")
        sh(t, "git", *ID, "commit", "-q", "--allow-empty", "--no-verify", "-m", "0")
        sh(t, sys.executable, "procedure/verify.py")                  # any procedure tool installs the hooks
        sh(t, "git", "add", "-A")
        sh(t, "git", *ID, "commit", "-q", "-m", "1")
        self.assertEqual(sh(t, "git", "config", "core.hooksPath").stdout.strip(), "procedure/githooks")

    def tearDown(self):
        self.tmp.cleanup()

    def weaken(self):
        p = self.t / "procedure" / "pipeline.py"
        p.write_text(p.read_text() + "\nWEAKENED = True\n")      # a comment would be no change (note 115 R5)

    def test_the_staged_tree_is_judged_not_the_working_tree(self):
        self.weaken()
        sh(self.t, "git", "add", "procedure/pipeline.py")
        sh(self.t, "git", "checkout", "--", "procedure/pipeline.py")      # working tree clean again
        r = sh(self.t, "git", *ID, "commit", "-q", "-m", "sneak", ok=False)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("changed with no licence", r.stderr)

    def test_a_licensed_kernel_change_passes(self):
        self.weaken()
        sh(self.t, "git", "add", "-A")
        sh(self.t, "git", *ID, "commit", "-q", "-m", "strengthen", "-m", "Licensed-by: 2026-01-01. Old rule")

    def test_a_clean_commit_passes(self):
        (self.t / "docs" / "note.md").write_text("x")
        sh(self.t, "git", "add", "-A")
        sh(self.t, "git", *ID, "commit", "-q", "-m", "ok")

    def test_a_merge_is_gated(self):
        sh(self.t, "git", "checkout", "-q", "-b", "side")
        self.weaken()
        sh(self.t, "git", "add", "-A")
        sh(self.t, "git", *ID, "commit", "-q", "--no-verify", "-m", "bad")
        sh(self.t, "git", "checkout", "-q", "main")
        (self.t / "docs" / "other.md").write_text("y")
        sh(self.t, "git", "add", "-A")
        sh(self.t, "git", *ID, "commit", "-q", "-m", "other")
        r = sh(self.t, "git", *ID, "merge", "--no-edit", "side", ok=False)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("refused", r.stderr)

    def test_a_cherry_pick_is_refused_at_push(self):
        remote = pathlib.Path(self.tmp.name) / "remote.git"
        sh(self.t, "git", "init", "-q", "--bare", str(remote))
        sh(self.t, "git", "remote", "add", "origin", str(remote))
        sh(self.t, "git", "push", "-q", "origin", "main")
        sh(self.t, "git", "checkout", "-q", "-b", "side")
        self.weaken()
        sh(self.t, "git", "add", "-A")
        sh(self.t, "git", *ID, "commit", "-q", "--no-verify", "-m", "bad")
        sh(self.t, "git", "checkout", "-q", "main")
        sh(self.t, "git", *ID, "cherry-pick", "side")                     # no commit hook runs here
        r = sh(self.t, "git", "push", "-q", "origin", "main", ok=False)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("Push of", r.stderr)

    def test_a_push_runs_the_test_suites_unless_it_is_prose(self):
        t, remote = self.t, pathlib.Path(self.tmp.name) / "remote.git"
        sh(t, "git", "init", "-q", "--bare", str(remote))
        sh(t, "git", "remote", "add", "origin", str(remote))
        sh(t, "git", "push", "-q", "origin", "main")
        (t / "procedure" / "tests").mkdir()
        test = t / "procedure" / "tests" / "test_x.py"
        test.write_text("import unittest\nclass T(unittest.TestCase):\n    def test(self):\n        self.fail('broken')\n")
        sh(t, "git", "add", "-A")
        sh(t, "git", *ID, "commit", "-q", "--no-verify", "-m", "failing test")
        r = sh(t, "git", "push", "-q", "origin", "main", ok=False)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("python tests failed", r.stderr)
        r = sh(t, "git", "push", "-q", "origin", "main", ok=False)              # the same code is not rerun
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("failed on this exact code", r.stderr)
        test.write_text(test.read_text().replace("self.fail('broken')", "pass"))
        (t / "notes.md").write_text("prose\n")
        sh(t, "git", "add", "-A")
        sh(t, "git", *ID, "commit", "-q", "--no-verify", "-m", "fixed")
        sh(t, "git", "push", "-q", "origin", "main")
        test.write_text(test.read_text().replace("pass", "self.fail('broken')"))
        sh(t, "git", *ID, "commit", "-q", "--no-verify", "-am", "break")
        self.assertNotEqual(sh(t, "git", "push", "-q", "origin", "main", ok=False).returncode, 0)   # code: refused
        sh(t, "git", "reset", "-q", "--hard", "origin/main")
        (t / "notes.md").write_text("more prose\n")
        sh(t, "git", *ID, "commit", "-q", "--no-verify", "-am", "prose")
        sh(t, "git", "push", "-q", "origin", "main")                            # prose only: no suites
        # prose the suites read (docs/decisions.md) runs them: the broken test is caught
        test.write_text(test.read_text().replace("pass", "self.fail('broken')"))
        sh(t, "git", *ID, "commit", "-q", "--no-verify", "-am", "break quietly")
        sh(t, "git", "update-ref", "refs/remotes/origin/main", "HEAD")           # as if pushed unchecked
        sh(t, "git", "push", "-q", "--no-verify", "origin", "main")
        dec = t / "docs" / "decisions.md"
        dec.write_text(dec.read_text() + "\nmore\n")
        sh(t, "git", *ID, "commit", "-q", "--no-verify", "-am", "decision prose")
        r = sh(t, "git", "push", "-q", "origin", "main", ok=False)
        self.assertIn("python tests failed", r.stderr)

    def test_suites_that_passed_on_the_same_code_are_not_rerun(self):
        t, remote = self.t, pathlib.Path(self.tmp.name) / "remote.git"
        sh(t, "git", "init", "-q", "--bare", str(remote))
        sh(t, "git", "remote", "add", "origin", str(remote))
        (t / "procedure" / "tests").mkdir()
        (t / "procedure" / "tests" / "test_x.py").write_text("import unittest\nclass T(unittest.TestCase):\n    def test(self):\n        pass\n")
        sh(t, "git", "add", "-A")
        sh(t, "git", *ID, "commit", "-q", "--no-verify", "-m", "base")
        sh(t, "git", "push", "-q", "origin", "main")
        sh(t, "git", "checkout", "-q", "-b", "mine")
        (t / "x.py").write_text("x = 1\n")
        sh(t, "git", "add", "-A"); sh(t, "git", *ID, "commit", "-q", "--no-verify", "-m", "code")
        r = sh(t, "git", "push", "origin", "mine:main", ok=False)               # tested, then raced
        self.assertNotIn("already passed", r.stdout + r.stderr)
        sh(t, "git", "push", "-q", "origin", "HEAD~1:main", "-f")              # undo, then another thread's prose lands
        sh(t, "git", "checkout", "-q", "main")
        (t / "notes.md").write_text("prose\n")
        sh(t, "git", "add", "-A"); sh(t, "git", *ID, "commit", "-q", "--no-verify", "-m", "prose")
        sh(t, "git", "push", "-q", "-f", "origin", "main")
        sh(t, "git", "checkout", "-q", "mine")
        sh(t, "git", *ID, "rebase", "-q", "main")                               # the retry after the race
        r = sh(t, "git", "push", "origin", "mine:main")
        self.assertIn("already passed", r.stdout + r.stderr)

    def test_prose_a_test_opens_runs_the_suites(self):
        t, remote = self.t, pathlib.Path(self.tmp.name) / "remote.git"
        sh(t, "git", "init", "-q", "--bare", str(remote))
        sh(t, "git", "remote", "add", "origin", str(remote))
        (t / "procedure" / "tests").mkdir()
        guide = t / "docs" / "guide.md"
        guide.write_text("### A5.\n")
        (t / "procedure" / "tests" / "test_x.py").write_text(
            "import pathlib, unittest\nclass T(unittest.TestCase):\n    def test(self):\n"
            "        root = pathlib.Path(__file__).resolve().parents[2]\n"
            "        self.assertIn('### A5.', (root / 'docs' / 'guide.md').read_text())\n")
        sh(t, "git", "add", "-A")
        sh(t, "git", *ID, "commit", "-q", "--no-verify", "-m", "code")
        sh(t, "git", "push", "-q", "origin", "main")                            # traced: the test opened guide.md
        guide.write_text("### A5:\n")
        sh(t, "git", *ID, "commit", "-q", "--no-verify", "-am", "prose the test reads")
        r = sh(t, "git", "push", "-q", "origin", "main", ok=False)
        self.assertIn("python tests failed", r.stderr)

    def test_an_environment_failure_is_not_held_against_the_code(self):
        sys.path.insert(0, str(PROC / "hooks"))
        import git_gate
        saved = git_gate.SUITES
        tree = self.t.parent / "export"
        (tree / "procedure" / "tests").mkdir(parents=True)
        try:
            for cmd, blamed in ((["sh", "-c", "exit 1"], True), (["sh", "-c", "exit 127"], False),
                                (["sh", "-c", "echo 'No space left on device'; exit 1"], False)):
                git_gate.SUITES = [("python tests", ".", cmd, [])]
                self.assertEqual(git_gate.suites(tree, self.t)[::2], (1, blamed), cmd)
            (tree / "interfaces").mkdir()
            (tree / "interfaces" / "package.json").write_text("{}")
            git_gate.SUITES = [("interfaces", "interfaces", ["true"], ["interfaces"])]   # no node_modules in the clone
            code, out, blamed = git_gate.suites(tree, self.t)
            self.assertEqual((code, blamed), (1, False))
            self.assertIn("env-setup.sh", out)
        finally:
            git_gate.SUITES = saved

    def test_trace_records_the_read_set_of_head(self):
        t = self.t
        (t / "procedure" / "tests").mkdir()
        (t / "docs" / "guide.md").write_text("x\n")
        (t / "procedure" / "tests" / "test_x.py").write_text(
            "import pathlib, unittest\nclass T(unittest.TestCase):\n    def test(self):\n"
            "        (pathlib.Path(__file__).resolve().parents[2] / 'docs' / 'guide.md').read_text()\n")
        sh(t, "git", "add", "-A")
        sh(t, "git", *ID, "commit", "-q", "--no-verify", "-m", "code")
        sh(t, sys.executable, "procedure/hooks/git_gate.py", "trace")
        self.assertIn("docs/guide.md", (t / ".git" / "push-gate-reads").read_text().split())

    def test_a_long_subject_is_refused_and_the_body_is_free(self):
        t = self.t
        (t / "a.txt").write_text("a\n"); sh(t, "git", "add", "a.txt")
        r = sh(t, "git", *ID, "commit", "-q", "-m", "x" * 73, ok=False)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("subject line is 73 characters", r.stderr)
        sh(t, "git", *ID, "commit", "-q", "-m", "x" * 72, "-m", "y" * 500)
        (t / "b.txt").write_text("b\n"); sh(t, "git", "add", "b.txt")
        r = sh(t, "git", *ID, "commit", "-q", "-m", "x" * 60 + "\n" + "x" * 60, ok=False)   # hard-wrapped: %s is 121
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("subject line is 121 characters", r.stderr)
        sh(t, "git", *ID, "commit", "-q", "-m", "x" * 60 + "\n\n" + "x" * 60)
        self.assertEqual(sh(t, "git", "log", "-1", "--format=%s").stdout.strip(), "x" * 60)

    def test_a_sent_ask_is_snapshotted_after_the_commit(self):
        snaps = pathlib.Path(self.tmp.name) / "snaps" / "theory"
        snaps.parent.mkdir()
        (self.t / "docs" / "theory" / "README.md").write_text("Next free number: **8**\n\n| [7](7-open-problem-x.md) | Question | Open | x |\n")
        (self.t / "docs" / "theory" / "7-open-problem-x.md").write_text("# 7. x\n")
        sh(self.t, "git", "add", "-A")
        sh(self.t, "git", *ID, "commit", "-q", "-m", "send", env=dict(os.environ, ASK_SNAPSHOT_DIR=str(snaps)))
        self.assertEqual((snaps / "7-open-problem-x.md").read_text(), "# 7. x\n")


if __name__ == "__main__":
    unittest.main()
