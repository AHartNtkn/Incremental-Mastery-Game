"""procedure/push.py retries only a push that git rejected because main moved, never a gate refusal
(decision 2026-11-30 "A refused push is never retried: the gate does not rerun suites that failed")."""
import pathlib, shutil, subprocess, sys, tempfile, unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
import push  # noqa: E402

URL = "To https://example.invalid/repo\n"


class RaceTest(unittest.TestCase):
    def test_a_moved_main_is_retried(self):
        for why in ("cannot lock ref 'refs/heads/main': is at 1 but expected 2", "fetch first", "non-fast-forward"):
            self.assertTrue(push.race(URL + f" ! [rejected]        HEAD -> main ({why})\n"
                                      "error: failed to push some refs\n".replace("[rejected]", "[remote rejected]" if "lock" in why else "[rejected]")))

    def test_a_gate_refusal_is_not_retried(self):
        for out in ("Push of refs/heads/main (abcd1234) refused: a test suite fails on the pushed tree.\n"
                    "FAIL test timed out in 5000ms; non-fast-forward appears in a log\n"
                    "error: failed to push some refs\n",
                    "Push of refs/heads/main (abcd1234) refused by procedure/verify.py (the verifier before this change):\n"
                    "error: failed to push some refs\n",
                    "error: failed to push some refs\n"):
            self.assertFalse(push.race(out))



def sh(cwd, *cmd):
    r = subprocess.run(list(cmd), cwd=cwd, capture_output=True, text=True)
    if r.returncode != 0:
        raise AssertionError(f"{cmd}: {r.stdout}{r.stderr}")
    return r


ID = ["-c", "user.email=a@b", "-c", "user.name=t"]
FAKE_STATUS = "import pathlib\npathlib.Path('docs/status.md').write_text('regenerated\\n')\n"


class StatusConflictTest(unittest.TestCase):
    def test_status_and_appended_decisions_conflicts_resolve_and_the_push_goes_through(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = pathlib.Path(tmp)
            remote, a, b = tmp / "remote.git", tmp / "a", tmp / "b"
            sh(tmp, "git", "init", "-q", "--bare", "-b", "main", str(remote))
            sh(tmp, "git", "init", "-q", "-b", "main", str(a))
            (a / "procedure").mkdir(); (a / "docs").mkdir()
            shutil.copy(push.__file__, a / "procedure" / "push.py")
            (a / "procedure" / "pipeline.py").write_text(FAKE_STATUS)      # stands in for status --write
            (a / "docs" / "status.md").write_text("one\n")
            (a / "docs" / "decisions.md").write_text("# D\n\n## A\n")
            sh(a, "git", "add", "-A"); sh(a, "git", *ID, "commit", "-q", "-m", "0")
            sh(a, "git", "remote", "add", "origin", str(remote)); sh(a, "git", "push", "-q", "origin", "main")
            sh(tmp, "git", "clone", "-q", str(remote), str(b))
            (b / "docs" / "status.md").write_text("theirs\n")
            (b / "docs" / "decisions.md").write_text("# D\n\n## A\n\n## B\n")
            sh(b, "git", *ID, "commit", "-q", "-am", "theirs"); sh(b, "git", "push", "-q", "origin", "main")
            (a / "docs" / "status.md").write_text("mine\n"); (a / "x.txt").write_text("x\n")
            (a / "docs" / "decisions.md").write_text("# D\n\n## A\n\n## C\n")
            sh(a, "git", "add", "-A"); sh(a, "git", *ID, "commit", "-q", "-m", "mine")
            r = subprocess.run([sys.executable, "procedure/push.py"], cwd=a, capture_output=True, text=True,
                               env={**__import__("os").environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "a@b",
                                    "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "a@b"})
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            self.assertEqual(sh(a, "git", "show", "origin/main:docs/status.md").stdout, "regenerated\n")
            self.assertEqual(sh(a, "git", "show", "origin/main:x.txt").stdout, "x\n")
            self.assertEqual(sh(a, "git", "show", "origin/main:docs/decisions.md").stdout, "# D\n\n## A\n\n## B\n\n## C\n")



class AppendedTest(unittest.TestCase):
    BASE = "# Decisions\n\n## A\n\nold\n"

    def test_both_appended_keeps_both(self):
        up, mine = self.BASE + "\n## B\n\ntheirs\n", self.BASE + "\n## C\n\nmine\n"
        self.assertEqual(push.appended(self.BASE, up, mine), self.BASE + "\n## B\n\ntheirs\n\n## C\n\nmine\n")

    def test_an_edit_above_stops(self):
        up = self.BASE + "\n## B\n\ntheirs\n"
        self.assertIsNone(push.appended(self.BASE, up, self.BASE.replace("old", "edited") + "\n## C\n"))
        self.assertIsNone(push.appended(self.BASE, self.BASE.replace("old", "edited"), self.BASE + "\n## C\n"))


if __name__ == "__main__":
    unittest.main()
