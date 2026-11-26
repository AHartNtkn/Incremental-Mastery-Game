"""procedure/pipeline.py and procedure/verify.py on a toy subject in a scratch repository (note 66 §§3-4):
the pipeline is the only path that leaves outputs with provenance; a hand edit, a stale input, a stray
write and an unblessed kernel change are each found."""
import json, pathlib, shutil, subprocess, sys, tempfile, unittest

PROC = pathlib.Path(__file__).resolve().parent.parent


def sh(cwd, *cmd, ok=True):
    r = subprocess.run(list(cmd), cwd=cwd, capture_output=True, text=True)
    if ok and r.returncode != 0:
        raise AssertionError(f"{cmd}: {r.stdout}\n{r.stderr}")
    return r


class PipelineTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        t = self.t = pathlib.Path(self.tmp.name)
        (t / "procedure").mkdir()
        for f in ("verify.py", "pipeline.py"):
            shutil.copy(PROC / f, t / "procedure" / f)
        base = self.base = t / "content" / "toy" / "procedure"
        (base / "tools").mkdir(parents=True)
        (base / "src.txt").write_text("3\n")
        (base / "tools" / "make.py").write_text(
            "import pathlib\nn=int(pathlib.Path('src.txt').read_text())\n"
            "pathlib.Path('out').mkdir(exist_ok=True)\n"
            "for i in range(n): pathlib.Path(f'out/{i}.txt').write_text(str(i*i))\n")
        (base / "pipeline.json").write_text(json.dumps({"stages": [
            {"id": "make", "run": [["python3", "tools/make.py"]], "inputs": ["src.txt", "tools/make.py"], "outputs": ["out/*.txt"]},
            {"id": "dag", "note": "no tool", "outputs": ["dag.json"]}],
            "reviews": [{"id": "rev", "of": ["make"]}]}))
        (t / "docs").mkdir()
        (t / "docs" / "decisions.md").write_text("# Decisions\n\n## 2026-01-01. Old rule\n")
        (t / "procedure" / "kernel.json").write_text(json.dumps(
            {"classes": {"procedure": ["procedure/*.py"], "subject": ["content/*/procedure/pipeline.json"]}, "files": {}}))
        sh(t, "git", "init", "-q"); sh(t, "git", "-c", "user.email=a@b", "-c", "user.name=t", "commit", "-q", "--allow-empty", "-m", "0")
        for f in ("procedure/verify.py", "procedure/pipeline.py", "content/toy/procedure/pipeline.json"):
            sh(t, sys.executable, "procedure/pipeline.py", "bless", f, "--because", "2026-01-01. Old rule")
        sh(t, "git", "add", "-A"); sh(t, "git", "-c", "user.email=a@b", "-c", "user.name=t", "commit", "-q", "-m", "1")

    def tearDown(self):
        self.tmp.cleanup()

    def verify(self, *a):
        return sh(self.t, sys.executable, "procedure/verify.py", *a, ok=False)

    def test_run_records_and_verify_passes(self):
        sh(self.t, sys.executable, "procedure/pipeline.py", "run", "toy", "make")
        r = self.verify()
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertIn("rev: none recorded", r.stdout)

    def test_hand_edit_is_an_error_and_rerun_repairs_it(self):
        sh(self.t, sys.executable, "procedure/pipeline.py", "run", "toy", "make")
        (self.base / "out" / "2.txt").write_text("5")
        r = self.verify()
        self.assertEqual(r.returncode, 1)
        self.assertIn("differ from what the stage's last run wrote", r.stdout)
        sh(self.t, sys.executable, "procedure/pipeline.py", "run", "toy", "make")
        self.assertEqual(self.verify().returncode, 0)

    def test_changed_input_is_stale(self):
        sh(self.t, sys.executable, "procedure/pipeline.py", "run", "toy", "make")
        (self.base / "src.txt").write_text("4\n")
        r = self.verify()
        self.assertEqual(r.returncode, 0)
        self.assertIn("stale", r.stdout)

    def test_stray_write_is_refused(self):
        (self.base / "tools" / "make.py").write_text("import pathlib\npathlib.Path('src.txt').write_text('9')\n"
                                                    "pathlib.Path('out').mkdir(exist_ok=True)\npathlib.Path('out/0.txt').write_text('0')\n")
        r = sh(self.t, sys.executable, "procedure/pipeline.py", "run", "toy", "make", ok=False)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("does not own", r.stderr)
        self.assertFalse((self.base / "ledger.json").exists())

    def test_kernel_edit_needs_a_new_decision(self):
        p = self.t / "procedure" / "pipeline.py"
        p.write_text(p.read_text() + "\n# weakened\n")
        self.assertEqual(self.verify().returncode, 1)
        r = sh(self.t, sys.executable, "procedure/pipeline.py", "bless", "procedure/pipeline.py",
               "--because", "2026-01-01. Old rule", ok=False)
        self.assertIn("needs a decisions.md entry added in this commit", r.stderr)
        with open(self.t / "docs" / "decisions.md", "a") as f:
            f.write("\n## 2026-02-02. Why the pipeline changed\n")
        sh(self.t, sys.executable, "procedure/pipeline.py", "bless", "procedure/pipeline.py", "--because", "2026-02-02. Why the pipeline changed")
        self.assertEqual(self.verify("--commit").returncode, 0)

    def test_review_binds_to_outputs(self):
        sh(self.t, sys.executable, "procedure/pipeline.py", "run", "toy", "make")
        (self.t / "docs" / "rev.md").write_text("pass")
        sh(self.t, sys.executable, "procedure/pipeline.py", "review", "toy", "rev", "--verdict", "pass", "--file", "docs/rev.md")
        self.assertNotIn("rev:", self.verify().stdout)
        (self.base / "src.txt").write_text("5\n")
        sh(self.t, sys.executable, "procedure/pipeline.py", "run", "toy", "make")
        self.assertIn("outputs changed since the pass", self.verify().stdout)


if __name__ == "__main__":
    unittest.main()
