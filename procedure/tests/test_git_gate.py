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
        (t / "docs" / "decisions.md").write_text("# Decisions\n\n## 2026-01-01. Old rule\n\n**Licenses:** `procedure/*.py`\n")
        (t / "procedure" / "kernel.json").write_text(json.dumps({"classes": {"procedure": ["procedure/*.py"]}, "files": {}}))
        sh(t, "git", "init", "-q", "-b", "main")
        sh(t, "git", *ID, "commit", "-q", "--allow-empty", "--no-verify", "-m", "0")
        for f in ("procedure/verify.py", "procedure/pipeline.py"):
            sh(t, sys.executable, "procedure/pipeline.py", "bless", f, "--because", "2026-01-01. Old rule")
        sh(t, "git", "add", "-A")
        sh(t, "git", *ID, "commit", "-q", "-m", "1")
        self.assertEqual(sh(t, "git", "config", "core.hooksPath").stdout.strip(), "procedure/githooks")

    def tearDown(self):
        self.tmp.cleanup()

    def weaken(self):
        p = self.t / "procedure" / "pipeline.py"
        p.write_text(p.read_text() + "\n# weakened\n")

    def test_the_staged_tree_is_judged_not_the_working_tree(self):
        self.weaken()
        sh(self.t, "git", "add", "procedure/pipeline.py")
        sh(self.t, "git", "checkout", "--", "procedure/pipeline.py")      # working tree clean again
        r = sh(self.t, "git", *ID, "commit", "-q", "-m", "sneak", ok=False)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("changed since it was blessed", r.stderr)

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
