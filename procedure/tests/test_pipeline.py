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


# the tool's main loop logs each unit it computes, outside the unit: a unit that appended to a shared log
# would read the log's size through its descriptor (note 114 reviews 21 B1, 22 N1), so it is never kept
LOGGED = "open('computed.log', 'a').write(f'{i}\\n'); resume.compute(out, unit, i)\n"


class PipelineTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        t = self.t = pathlib.Path(self.tmp.name)
        (t / "procedure").mkdir()
        for f in ("verify.py", "pipeline.py", "resume.py"):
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
            "reviews": [{"id": "rev", "of": ["make"], "question": "Would a careful teacher accept this?"}]}))
        (t / "docs").mkdir()
        (t / "docs" / "decisions.md").write_text("# Decisions\n\n## 2026-01-01. Old rule\n\n"
                                                 "**Licenses:** `procedure/*.py`, `content/*/procedure/pipeline.json`\n")
        (t / "procedure" / "kernel.json").write_text(json.dumps(
            {"classes": {"procedure": ["procedure/*.py"], "subject": ["content/*/procedure/pipeline.json"]}}))
        sh(t, "git", "init", "-q"); sh(t, "git", "-c", "user.email=a@b", "-c", "user.name=t", "commit", "-q", "--allow-empty", "-m", "0")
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

    def test_outputs_are_compared_with_nothing_but_a_removed_one_is_stale(self):
        """note 115 R4, R6: an output is not compared with what the run wrote (the guard and rule 13 bind
        the writers); one the run wrote that is gone leaves the stage stale, and a rerun repairs it."""
        sh(self.t, sys.executable, "procedure/pipeline.py", "run", "toy", "make")
        (self.base / "out" / "2.txt").write_text("5")
        r = self.verify()
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertNotIn("toy/make", r.stdout)
        (self.base / "out" / "2.txt").unlink()
        self.assertIn("toy/make: stale", self.verify().stdout)
        sh(self.t, sys.executable, "procedure/pipeline.py", "run", "toy", "make")
        self.assertNotIn("toy/make", self.verify().stdout)

    def test_a_stage_is_stale_by_what_affects_results_since_its_commit(self):
        """note 115 R2, R4: an input committed when the stage ran is judged by git since that commit, then by
        its form (a .json file's value, a .py file's syntax tree); one not committed then, by its stat."""
        spec = json.loads((self.base / "pipeline.json").read_text())
        spec["stages"][0]["inputs"] = ["src.txt", "tools/make.py", "conf.json"]
        (self.base / "pipeline.json").write_text(json.dumps(spec))
        (self.base / "conf.json").write_text('{"a": 1, "b": [1, 2]}')
        self.git_commit()
        r = sh(self.t, sys.executable, "procedure/pipeline.py", "run", "toy", "make")
        self.assertNotIn("not committed", r.stdout)
        led = json.loads((self.base / "ledger.json").read_text())["stages"]["make"]
        self.assertEqual(set(led["inputs"].values()), {None})
        self.assertFalse(any(len(str(v)) == 64 for v in json.dumps(led).split('"')))   # no digest anywhere
        (self.base / "conf.json").write_text('{\n  "a": 1,\n  "b": [\n    1,\n    2\n  ]\n}\n')  # layout only
        self.edit("tools/make.py", "import pathlib\n", "import pathlib  # the toy tool\n")      # a comment only
        self.assertNotIn("toy/make", self.verify().stdout)
        (self.base / "conf.json").write_text('{"b": [1, 2], "a": 1}')                     # key order is read
        self.assertIn("toy/make: stale", self.verify().stdout)
        (self.base / "conf.json").write_text('{"a": 1.0, "b": [1, 2]}')                   # a float is not an int
        self.assertIn("toy/make: stale", self.verify().stdout)
        (self.base / "conf.json").write_text('{"a": 1, "b": [1, 2]}')
        self.assertNotIn("toy/make", self.verify().stdout)
        # an input not committed when the stage ran: its stat, so a touch with the same content is a change
        (self.base / "src.txt").write_text("2\n")
        r = sh(self.t, sys.executable, "procedure/pipeline.py", "run", "toy", "make")
        self.assertIn("input(s) are not committed", r.stdout)
        self.assertNotIn("toy/make", self.verify().stdout)
        (self.base / "src.txt").write_text("2\n")
        self.assertIn("toy/make: stale", self.verify().stdout)
        # once committed, a current stage is anchored at the commit by its next run
        sh(self.t, sys.executable, "procedure/pipeline.py", "run", "toy", "make")
        self.git_commit()
        r = sh(self.t, sys.executable, "procedure/pipeline.py", "run", "toy", "make")
        self.assertIn("anchored at", r.stdout)
        self.assertEqual(set(json.loads((self.base / "ledger.json").read_text())["stages"]["make"]["inputs"].values()), {None})
        self.assertNotIn("toy/make", self.verify().stdout)
        # a commit the run was made on that this clone does not have: every input is changed
        led = json.loads((self.base / "ledger.json").read_text())
        led["stages"]["make"]["base"] = "0" * 40
        (self.base / "ledger.json").write_text(json.dumps(led))
        self.assertIn("toy/make: stale", self.verify().stdout)

    def test_changed_input_is_stale(self):
        sh(self.t, sys.executable, "procedure/pipeline.py", "run", "toy", "make")
        (self.base / "src.txt").write_text("4\n")
        r = self.verify()
        self.assertEqual(r.returncode, 0)
        self.assertIn("stale", r.stdout)

    def licence(self, message=""):
        m = self.t / "msg"
        m.write_text(message)
        return sh(self.t, sys.executable, "procedure/verify.py", "--license", str(m), ok=False)

    def test_flagged_and_filtered_paths_count_as_changed(self):
        """note 115 H3 (theory review 2, F2): git answers from the index for a flagged path, and compares a
        filtered path's cleaned form, so such a path counts as changed."""
        code = ("import sys; sys.path.insert(0, 'procedure'); import verify as V; "
                "print(sorted(V.differs(V.head(), ['content/toy/procedure/src.txt'])))")
        self.assertEqual(sh(self.t, sys.executable, "-c", code).stdout.strip(), "[]")
        for flag in ("--skip-worktree", "--assume-unchanged"):
            sh(self.t, "git", "update-index", flag, "content/toy/procedure/src.txt")
            self.assertIn("src.txt", sh(self.t, sys.executable, "-c", code).stdout)
            sh(self.t, "git", "update-index", flag.replace("--", "--no-"), "content/toy/procedure/src.txt")
        (self.t / ".gitattributes").write_text("*.txt filter=x\n")
        self.assertIn("src.txt", sh(self.t, sys.executable, "-c", code).stdout)

    def test_outside_files_are_held_by_their_owner(self):
        """note 115 R2 (theory review 2, F1): installed files carry clamped times, so they are held by
        the distribution that owns them or the interpreter's build, and anything else by its full stat."""
        import importlib.metadata as md, json as j, pytest as pt
        sys.path.insert(0, str(self.t / "procedure"))
        import resume
        self.assertEqual(resume.outside(pt.__file__), ["dist", "pytest", md.version("pytest")])
        self.assertEqual(resume.outside(j.__file__), ["python", sys.version])
        f = self.t / "outside.txt"
        f.write_text("a")
        self.assertEqual(resume.outside(str(f))[0], "stat")
        self.assertIsNone(resume.outside(str(self.t / "missing")))

    def test_kernel_edit_needs_a_licence(self):
        """note 115 R7: the commit that changes a kernel file licenses it; nothing is stamped."""
        p = self.t / "procedure" / "pipeline.py"
        p.write_text(p.read_text() + "\n# a comment is no change (note 115 R2: by syntax tree)\n")
        self.assertEqual(self.licence().returncode, 0)
        p.write_text(p.read_text() + "\nWEAKENED = True\n")
        r = self.licence()
        self.assertEqual(r.returncode, 1)
        self.assertIn("procedure/pipeline.py (procedure) changed with no licence", r.stdout)
        self.assertIn("Licensed-by:", r.stdout)                 # the refusal names the way to the right step
        self.assertEqual(self.verify().returncode, 0)           # an uncommitted edit is not an error by itself
        with open(self.t / "docs" / "decisions.md", "a") as f:
            f.write("\n## 2026-01-02. Unrelated rule\n\n**Licenses:** `procedure/verify.py`\n")
        self.git_commit()
        p.write_text(p.read_text() + "\nWEAKENED_AGAIN = True\n")
        self.assertEqual(self.licence("x\n\nLicensed-by: 2026-01-02. Unrelated rule\n").returncode, 1)
        # a Licenses line added to an existing entry in this change does not license it
        d = self.t / "docs" / "decisions.md"
        d.write_text(d.read_text().replace("`procedure/verify.py`", "`procedure/verify.py`, `procedure/pipeline.py`"))
        self.assertEqual(self.licence("x\n\nLicensed-by: 2026-01-02. Unrelated rule\n").returncode, 1)
        d.write_text(d.read_text().replace("`procedure/verify.py`, `procedure/pipeline.py`", "`procedure/verify.py`"))
        # note 87 R3: an existing entry that already licenses the file may be cited
        self.assertEqual(self.licence("x\n\nLicensed-by: 2026-01-01. Old rule\n").returncode, 0)
        self.assertEqual(self.licence("x\n\nLicensed-by: '2026-01-01. Old rule'\n").returncode, 0)
        # an entry added in this change that names the file licenses it without a citation
        with open(d, "a") as f:
            f.write("\n## 2026-02-02. Why the pipeline changed\n\n**Licenses:** `procedure/pipeline.py`\n")
        self.assertEqual(self.licence().returncode, 0)

    def test_kernel_list_change_needs_a_licence(self):
        k = self.t / "procedure" / "kernel.json"
        spec = json.loads(k.read_text())
        spec["classes"]["subject"].append("game/pipeline.json")
        k.write_text(json.dumps(spec))
        self.assertIn("procedure/kernel.json", self.licence().stdout)
        with open(self.t / "docs" / "decisions.md", "a") as f:
            f.write("\n## 2026-02-02. Game pipeline is kernel\n\n**Licenses:** `procedure/kernel.json`\n")
        self.assertEqual(self.licence().returncode, 0)

    def test_review_binds_to_outputs(self):
        """note 115 R5: a review records the commit it was made at; it covers the outputs while git reports
        no change to them since, or, for one not committed then, while its stat holds."""
        sh(self.t, sys.executable, "procedure/pipeline.py", "run", "toy", "make")
        self.git_commit()
        (self.t / "docs" / "rev.md").write_text(self.form("Accepted."))
        sh(self.t, sys.executable, "procedure/pipeline.py", "review", "toy", "rev", "--verdict", "pass", "--file", "docs/rev.md", "--by", "R")
        rec = json.loads((self.base / "ledger.json").read_text())["reviews"]["rev"]
        self.assertEqual(set(rec["files"].values()), {None})
        self.assertNotIn("rev:", self.verify().stdout)
        (self.base / "src.txt").write_text("5\n")
        sh(self.t, sys.executable, "procedure/pipeline.py", "run", "toy", "make")
        self.assertIn("changed since, for the next review to read", self.verify().stdout)

    @staticmethod
    def form(verdict, findings="", handed=""):
        return (f"# R\n\n## Question\n\nWould a careful teacher accept this?\n\n## Verdict\n\n{verdict}\n\n"
                f"## Findings on the question\n\n{findings}\n\n## Handed on\n\n{handed}\n")

    def record(self, text, verdict):
        (self.t / "docs" / "rev.md").write_text(text)
        return sh(self.t, sys.executable, "procedure/pipeline.py", "review", "toy", "rev", "--verdict", verdict,
                  "--file", "docs/rev.md", "--by", "R", ok=False)

    def test_review_answers_its_declared_question(self):
        # a review fails only on findings that answer its question; others are handed on to a stage
        sh(self.t, sys.executable, "procedure/pipeline.py", "run", "toy", "make")
        r = self.record(self.form("Not accepted.", handed="- `make`: a margin the rendered figure should hold"), "fail")
        self.assertIn("a fail needs at least one finding", r.stderr)
        r = self.record(self.form("Not accepted.", "- F1. step 3 skips a step", "- `translate`: margins"), "fail")
        self.assertIn("is an item naming a stage of toy", r.stderr)
        r = self.record(self.form("Accepted."), "fail")
        self.assertIn("the file's verdict is Accepted", r.stderr)
        r = self.record(self.form("Accepted.").replace("Would a careful teacher accept this?", "Is it good?"), "pass")
        self.assertIn("does not state the declared question", r.stderr)
        r = self.record(self.form("Not accepted.", "- F1. step 3 skips a step", "- `dag`: margins"), "fail")
        self.assertEqual(r.returncode, 0, r.stderr)
        r = self.record(self.form("Accepted.", handed="- `dag`: margins"), "pass")
        self.assertEqual(r.returncode, 0, r.stderr)
        # pipeline review 8 F1, F2: prose under Handed on is refused; an indented sub-bullet belongs to its item
        r = self.record(self.form("Accepted.", handed="Margins are off in the figure."), "pass")
        self.assertIn("is an item naming a stage", r.stderr)
        r = self.record(self.form("Accepted.", handed="- `dag`: margins\n  - at the third corner"), "pass")
        self.assertEqual(r.returncode, 0, r.stderr)

    def test_review_of_what_a_player_handles_looks_at_it(self):
        # Anthony's advice: render it, look at it, and say whether you would be proud of it
        spec = json.loads((self.base / "pipeline.json").read_text())
        spec["reviews"][0]["look"] = True
        (self.base / "pipeline.json").write_text(json.dumps(spec))
        sh(self.t, sys.executable, "procedure/pipeline.py", "run", "toy", "make")
        seen = "\n\nThe board shows two cards and a row of 435 detents for a two-digit sum; far too many to read.\n"
        proud = "## Would I be proud of it?\n\nNo. A child would scroll past the answer, and the row has no columns at all.\n"
        r = self.record(self.form("Accepted.") + "## What I saw\n\nIt looks fine.\n\n" + proud.replace("No.", "Yes."), "pass")
        self.assertIn("holds no rendered image", r.stderr)
        (self.t / "docs" / "img").mkdir()
        (self.t / "docs" / "img" / "a.png").write_bytes(b"")
        (self.t / "game").mkdir(exist_ok=True)
        (self.t / "game" / "x.png").write_bytes(b"\x89PNG\r\n\x1a\nfar")
        # note 87 R5: an empty file and a file outside the review's folder are recorded with a warning, not refused
        for p, why in (("img/a.png", "not a PNG, JPEG or WebP"), ("../game/x.png", "not under the review's folder")):
            r = self.record(self.form("Not accepted.", "- F1. the board") + "## What I saw\n\n![x](" + p + ")" + seen + "\n" + proud, "fail")
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertIn(why, r.stderr, p)
            self.assertIn(why, json.dumps(json.loads((self.base / "ledger.json").read_text())["reviews"]["rev"]["look_warnings"]))
        r = self.record(self.form("Accepted.") + "## What I saw\n\n![x](img/none.png)" + seen + "\n" + proud.replace("No.", "Yes."), "pass")
        self.assertIn("no such file", r.stderr)                    # the look itself still needs a screenshot
        (self.t / "docs" / "img" / "a.png").write_bytes(b"\x89PNG\r\n\x1a\nimage a")
        look = "## What I saw\n\n![item a, lesson](img/a.png)" + seen + "\n" + proud
        r = self.record(self.form("Accepted.") + look, "pass")
        self.assertIn("a 'No' here is a fail", r.stderr)
        r = self.record(self.form("Accepted.") + look.replace(seen, "\n\nok\n"), "fail")
        self.assertIn("say what you saw", r.stderr)
        r = self.record(self.form("Not accepted.", "- F1. the board has 435 detents for a two-digit sum") + look, "fail")
        self.assertEqual(r.returncode, 0, r.stderr)
        led = json.loads((self.base / "ledger.json").read_text())
        self.assertIn("docs/img/a.png", led["reviews"]["rev"]["looked"])
        self.assertIn("## What I saw", sh(self.t, sys.executable, "procedure/pipeline.py", "review-form", "toy", "rev").stdout)

    def test_preview_renders_in_a_copy_and_writes_nothing(self):
        # a family's items are looked at from the current inputs, without a pipeline run or a ledger write
        r = sh(self.t, sys.executable, "procedure/pipeline.py", "preview", "toy", "fam", ok=False)
        self.assertIn("declares no preview", r.stderr)
        spec = json.loads((self.base / "pipeline.json").read_text())
        (self.base / "tools" / "shot.py").write_text(
            "import pathlib, sys\nfam, out = sys.argv[1:]\npathlib.Path('src.txt').write_text('9')\n"
            "pathlib.Path(out, fam + '.png').write_bytes(b'\\x89PNG\\r\\n\\x1a\\n' + fam.encode())\n")
        spec["preview"] = {"run": [["python3", "tools/shot.py", "{family}", "{out}"]]}
        (self.base / "pipeline.json").write_text(json.dumps(spec))
        before = sh(self.t, "git", "status", "--porcelain").stdout
        out = self.t / "docs" / "look"
        r = sh(self.t, sys.executable, "procedure/pipeline.py", "preview", "toy", "fam", "--out", str(out))
        self.assertTrue((out / "fam.png").read_bytes().endswith(b"fam"))
        self.assertEqual(json.loads((out / "preview.json").read_text())["family"], "fam")
        self.assertEqual((self.base / "src.txt").read_text(), "3\n")      # the tool's write stayed in the copy
        self.assertFalse((self.base / "ledger.json").exists())
        self.assertEqual(sh(self.t, "git", "status", "--porcelain").stdout.replace("?? docs/look/\n", ""), before)
        # pipeline review 12: a write that escapes the copy (a linked folder's '..', an absolute path) is refused and undone
        (self.base / "tools" / "shot.py").write_text(f"import pathlib\npathlib.Path({str(self.base / 'src.txt')!r}).write_text('7')\n")
        (self.base / "tools" / "shot.py").write_text((self.base / "tools" / "shot.py").read_text()
                                                    + "import sys\npathlib.Path(sys.argv[2], 'x.png').write_bytes(b'\\x89PNG\\r\\n\\x1a\\nx')\n")
        spec["preview"]["run"][0] = ["python3", "tools/shot.py", "{family}", "{out}"]
        (self.base / "pipeline.json").write_text(json.dumps(spec))
        r = sh(self.t, sys.executable, "procedure/pipeline.py", "preview", "toy", "fam", ok=False)
        self.assertEqual(r.returncode, 0, r.stderr)                   # note 87 R4: printed, not refused
        self.assertIn("the repository changed while", r.stderr)
        self.assertEqual((self.base / "src.txt").read_text(), "7")      # pipeline review 13: never undone
        (self.base / "src.txt").write_text("3\n")
        (self.base / "tools" / "shot.py").write_text("print('nothing')\n")
        r = sh(self.t, sys.executable, "procedure/pipeline.py", "preview", "toy", "fam", ok=False)
        self.assertIn("rendered no image", r.stderr)

    def test_tool_review_looks_when_owners_asks(self):
        (self.t / "procedure" / "owners.json").write_text(json.dumps({"tools": [
            {"id": "ui", "files": ["content/toy/procedure/tools/make.py"], "status": "partial", "builder": "B",
             "reviewer": "R", "look": True}]}))
        (self.t / "docs" / "tr.md").write_text("# review\n\nAll checks pass.\n")
        r = sh(self.t, sys.executable, "procedure/pipeline.py", "review-tool", "ui", "--verdict", "pass",
               "--file", "docs/tr.md", "--by", "R", ok=False)
        self.assertIn("holds no rendered image", r.stderr)
        self.assertIn("## Would I be proud of it?", r.stderr)

    def test_review_without_a_question_is_refused(self):
        spec = json.loads((self.base / "pipeline.json").read_text())
        spec["reviews"][0].pop("question")
        (self.base / "pipeline.json").write_text(json.dumps(spec))
        sh(self.t, sys.executable, "procedure/pipeline.py", "run", "toy", "make")
        r = self.record(self.form("Accepted."), "pass")
        self.assertIn("declares no question", r.stderr)
        self.assertIn("none declared", sh(self.t, sys.executable, "procedure/pipeline.py", "status", "toy").stdout)

    def git_commit(self):
        sh(self.t, "git", "add", "-A"); sh(self.t, "git", "-c", "user.email=a@b", "-c", "user.name=t", "commit", "-q", "-m", "x")

    def test_registry_pipeline_with_stdout_and_requires(self):
        t = self.t
        (t / "procedure" / "pipelines.json").write_text(json.dumps({"pipelines": {"res": "docs/certs"}}))
        d = t / "docs" / "certs"
        d.mkdir()
        (d / "cert.py").write_text("print('verified 42')\n")
        (d / "pipeline.json").write_text(json.dumps({"stages": [
            {"id": "cert", "run": [["python3", "cert.py"]], "stdout": "cert.out", "inputs": ["cert.py"], "outputs": ["cert.out"]},
            {"id": "jl", "run": [["no-such-program-xyz", "a.jl"]], "requires": ["no-such-program-xyz"], "inputs": [], "outputs": ["a.out"]}]}))
        st = sh(t, sys.executable, "procedure/pipeline.py", "status", "res").stdout
        self.assertIn("next: python3 procedure/pipeline.py run res cert", st)
        self.assertIn("needs no-such-program-xyz", st)
        sh(t, sys.executable, "procedure/pipeline.py", "run", "res", "cert")
        self.assertEqual((d / "cert.out").read_text(), "verified 42\n")
        self.assertTrue((d / "ledger.json").exists())
        r = sh(t, sys.executable, "procedure/pipeline.py", "run", "res", "jl", ok=False)
        self.assertIn("needs no-such-program-xyz", r.stderr)
        self.assertEqual(self.verify().returncode, 0)
        (d / "cert.py").write_text("print('verified 41')\n")
        self.assertIn("res/cert: stale", self.verify().stdout)

    def test_stdout_must_be_a_declared_output(self):
        (self.base / "pipeline.json").write_text(json.dumps({"stages": [
            {"id": "make", "run": [["python3", "-c", "print(1)"]], "stdout": "elsewhere.txt", "inputs": [], "outputs": ["out/*.txt"]}]}))
        r = sh(self.t, sys.executable, "procedure/pipeline.py", "run", "toy", "make", ok=False)
        self.assertIn("not one of the stage's outputs", r.stderr)

    def test_tool_review_binds_to_tool_files(self):
        t = self.t
        (t / "procedure" / "owners.json").write_text(json.dumps({"tools": [
            {"id": "maker", "files": ["content/toy/procedure/tools/make.py"], "status": "built", "builder": "B", "reviewer": "R"}]}))
        (t / "docs" / "toolrev.md").write_text("pass")
        self.assertIn("tool maker: built, no review recorded", self.verify().stdout)
        r = sh(t, sys.executable, "procedure/pipeline.py", "review-tool", "maker", "--verdict", "pass", "--file", "docs/toolrev.md", "--by", "B", ok=False)
        self.assertIn("--by must be", r.stderr)
        sh(t, sys.executable, "procedure/pipeline.py", "review-tool", "maker", "--verdict", "pass", "--file", "docs/toolrev.md", "--by", "R")
        self.assertNotIn("tool maker", self.verify().stdout)
        p = self.base / "tools" / "make.py"
        p.write_text(p.read_text() + "# a comment changes nothing a reader of the tool runs\n")
        self.assertNotIn("tool maker", self.verify().stdout)      # note 115 R2, R5: by syntax tree
        rec = json.loads((t / "procedure" / "tool-reviews.json").read_text())["maker"]
        self.assertEqual(rec["files"], {"content/toy/procedure/tools/make.py": None})
        p.write_text(p.read_text() + "n += 1\n")
        self.assertIn("changed since, for the next review to read", self.verify().stdout)

    def test_status_block_is_generated(self):
        # note 87 R6: the generated status lives in docs/status.md, not in CLAUDE.md
        (self.t / "CLAUDE.md").write_text("# X\n\n## Status of the work\n\nSee docs/status.md.\n")
        sh(self.t, sys.executable, "procedure/pipeline.py", "status", "--write")
        text = (self.t / "docs" / "status.md").read_text()
        self.assertIn("<!-- status:begin", text)
        self.assertIn("○ make", text)
        self.assertNotIn("status:begin", (self.t / "CLAUDE.md").read_text())
        sh(self.t, sys.executable, "procedure/pipeline.py", "run", "toy", "make")     # run refreshes it
        self.assertIn("✓ make", (self.t / "docs" / "status.md").read_text())
        # note 115 R6: nothing compares the stored block with a fresh one
        self.assertNotIn("docs/status.md", self.verify().stdout)
    def test_coverage_warns_about_unclaimed_files(self):
        (self.t / "procedure" / "coverage.json").write_text(json.dumps({"roots": ["content/"], "documents": ["content/*/*.md"],
                                                                     "code": ["content/*/procedure/tools/*.py"], "chosen": ["content/*/procedure/*.txt"]}))
        (self.base.parent / "LOG.md").write_text("log")
        (self.base / "loose.json").write_text("{}")
        self.git_commit()
        out = self.verify().stdout
        self.assertIn("coverage: 1 file(s) under content/", out)
        self.assertIn("loose.json", out)


    def test_owners_stages_may_be_globs_and_a_missing_tool_may_name_a_future_stage(self):
        (self.t / "procedure" / "owners.json").write_text(json.dumps({"tools": [
            {"id": "a", "stages": ["toy/*"], "status": "partial", "builder": "B"},
            {"id": "b", "stages": ["toy/later"], "status": "missing", "builder": "C"},
            {"id": "c", "stages": ["toy/nowhere"], "status": "built", "builder": "D"}]}))
        out = self.verify().stdout
        self.assertIn("c names stage toy/nowhere", out)
        self.assertNotIn("b names stage", out)
        (self.t / "procedure" / "owners.json").write_text(json.dumps({"tools": [
            {"id": "a", "stages": ["toy/*"], "status": "partial"}, {"id": "b", "stages": ["toy/make"], "status": "partial"}]}))
        self.assertIn("belongs to both a and b", self.verify().stdout)
        self.assertIn("tool a (partial)", sh(self.t, sys.executable, "procedure/pipeline.py", "status", "toy").stdout)


    def test_review_refuses_the_builder(self):
        (self.t / "procedure" / "owners.json").write_text(json.dumps({"tools": [
            {"id": "maker", "stages": ["toy/make"], "files": [], "status": "partial", "builder": "B", "reviewer": "R"}]}))
        sh(self.t, sys.executable, "procedure/pipeline.py", "run", "toy", "make")
        (self.t / "docs" / "rev.md").write_text(self.form("Accepted."))
        r = sh(self.t, sys.executable, "procedure/pipeline.py", "review", "toy", "rev", "--verdict", "pass",
               "--file", "docs/rev.md", "--by", "B", ok=False)
        self.assertIn("builds the reviewed stages' tool", r.stderr)

    def test_licence_reasons(self):
        p = self.t / "content" / "toy" / "procedure" / "pipeline.json"
        p.write_text(json.dumps({**json.loads(p.read_text()), "about": "x"}))
        self.assertEqual(self.licence("x\n\nLicensed-by: content/toy/procedure/pipeline.json\n").returncode, 1)
        (self.t / "docs" / "reviews").mkdir()
        (self.t / "docs" / "reviews" / "r.md").write_text("ok")
        self.assertEqual(self.licence("x\n\nLicensed-by: docs/reviews/r.md\n").returncode, 0)   # subject: a governing file
        q = self.t / "procedure" / "pipeline.py"
        q.write_text(q.read_text() + "\nX = 1\n")
        self.assertEqual(self.licence("x\n\nLicensed-by: docs/reviews/r.md\n").returncode, 1)  # procedure: an entry only
        with open(self.t / "docs" / "decisions.md", "a") as f:
            f.write("\n## 2026-03-03. x\n\n**Who:** x\n")
        self.assertIn("procedure/pipeline.py", self.licence("x\n\nLicensed-by: docs/reviews/r.md\n").stdout)

    def test_a_stale_gate_refuses_the_commit(self):
        spec = json.loads((self.base / "pipeline.json").read_text())
        spec["stages"].insert(1, {"id": "gate", "gate": True, "run": [["python3", "-c", "pass"]], "inputs": ["src.txt"], "outputs": []})
        (self.base / "pipeline.json").write_text(json.dumps(spec))
        with open(self.t / "docs" / "decisions.md", "a") as f:
            f.write("\n## 2026-02-02. A gate\n\n**Licenses:** `content/*/procedure/pipeline.json`\n")
        sh(self.t, sys.executable, "procedure/pipeline.py", "run", "toy", "gate")
        self.assertEqual(self.verify("--commit").returncode, 0)
        (self.base / "src.txt").write_text("7\n")
        r = self.verify("--commit")
        self.assertEqual(r.returncode, 1)
        self.assertIn("a gate whose inputs this change touches", r.stdout)
        self.assertEqual(self.verify().returncode, 0)     # without --commit it is the stale warning
        # note 115 R4: a gate stale for a reason the change does not touch (its run's commit is not in this
        # clone) is a warning; the change that touches its inputs is refused until it runs
        sh(self.t, sys.executable, "procedure/pipeline.py", "run", "toy", "gate")
        self.git_commit()
        led = json.loads((self.base / "ledger.json").read_text())
        led["stages"]["gate"]["base"] = "0" * 40
        (self.base / "ledger.json").write_text(json.dumps(led))
        self.git_commit()
        r = self.verify("--commit")
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertIn("toy/gate: stale", r.stdout)
        (self.base / "src.txt").write_text("8\n")
        self.assertEqual(self.verify("--commit").returncode, 1)

    def test_a_tools_own_records_are_not_what_its_review_binds(self):
        t = self.t
        (t / "procedure" / "owners.json").write_text(json.dumps({"tools": [
            {"id": "pipeline", "files": ["procedure/pipeline.py", "procedure/kernel.json", "procedure/tool-reviews.json"],
             "status": "built", "builder": "B", "reviewer": "R"}]}))
        (t / "docs" / "toolrev.md").write_text("pass")
        sh(t, sys.executable, "procedure/pipeline.py", "review-tool", "pipeline", "--verdict", "pass", "--file", "docs/toolrev.md", "--by", "R")
        self.assertIn("covers the current files", sh(t, sys.executable, "procedure/pipeline.py", "tools").stdout)


    def test_a_stage_sees_its_own_id(self):
        """pipeline.py run tells the commands which stage runs (PIPELINE_STAGE), so procedure/guard.py
        requires only the stages before it (dag-builder: the dag stage refused its own run)."""
        (self.base / "tools" / "make.py").write_text(self.base.joinpath("tools", "make.py").read_text()
                                                    + "import os\npathlib.Path('out/stage.txt').write_text(os.environ['PIPELINE_STAGE'])\n")
        sh(self.t, sys.executable, "procedure/pipeline.py", "run", "toy", "make")
        self.assertEqual((self.base / "out" / "stage.txt").read_text(), "make")

    def test_other_changes_during_a_run_are_listed_not_refused(self):
        """note 93 R1: other work goes on while a stage runs. A write outside the stage's outputs, inside or
        outside the pipeline folder, is listed and left alone, and the run is recorded."""
        (self.t / "docs" / "principles.md").write_text("p\n")
        self.git_commit()
        (self.base / "tools" / "make.py").write_text(self.base.joinpath("tools", "make.py").read_text()
                                                    + "open('../../../docs/principles.md','a').write('x')\n"
                                                      "open('../../../docs/new.md','w').write('n')\nopen('stray.txt','w').write('s')\n")
        r = sh(self.t, sys.executable, "procedure/pipeline.py", "run", "toy", "make")
        self.assertIn("also changed during the run", r.stdout)
        for f in ("docs/principles.md", "docs/new.md", "content/toy/procedure/stray.txt"):
            self.assertIn(f, r.stdout)
        self.assertEqual((self.t / "docs" / "principles.md").read_text(), "p\nx")
        self.assertTrue((self.t / "docs" / "new.md").exists())
        self.assertTrue((self.base / "ledger.json").exists())

    def test_an_input_changed_during_the_run_leaves_the_stage_stale(self):
        """note 93 R1: the ledger records the inputs as they were when the run started."""
        (self.base / "tools" / "make.py").write_text(self.base.joinpath("tools", "make.py").read_text()
                                                    + "pathlib.Path('src.txt').write_text('2\\n')\n")
        r = sh(self.t, sys.executable, "procedure/pipeline.py", "run", "toy", "make")
        self.assertIn("so it is stale", r.stdout)
        self.assertIn("stale", self.verify().stdout)

    RESUMABLE = ("import os, pathlib, sys, time\nsys.path.insert(0, '../../../procedure')\nimport resume\n"
                 "def unit(i):\n"
                 "    src = pathlib.Path('src.txt')\n"
                 "    if i == 1 and os.path.exists('flip'):\n"
                 "        old = src.read_text(); src.write_text('9\\n'); v = int(src.read_text()); time.sleep(0.01); src.write_text(old)\n"
                 "    else:\n        v = int(src.read_text())\n"
                 "    if i == 2 and os.path.exists('crash'):\n        sys.exit(9)\n"
                 "    return {'i': i, 'v': v}\n"
                 "if __name__ == '__main__':\n"
                 "    for i in range(int(pathlib.Path('src.txt').read_text())):\n"
                 "        out = pathlib.Path(f'out/{i}.json')\n"
                 "        if not resume.kept(out, unit, i):\n            " + LOGGED)

    def resumable(self):
        (self.base / "tools" / "make.py").write_text(self.RESUMABLE)
        spec = json.loads((self.base / "pipeline.json").read_text())
        spec["stages"][0]["outputs"] = ["out/*.json"]
        (self.base / "pipeline.json").write_text(json.dumps(spec))

    def values(self):
        return [json.loads((self.base / "out" / f"{i}.json").read_text())["v"] for i in range(3)]

    def test_an_input_changed_and_restored_during_the_run_leaves_the_stage_stale(self):
        """pipeline review 18 F1: the input's hash is the same at the end, its stat is not. The stage is stale,
        and no unit computed after the change began is stamped, so the next run recomputes exactly those."""
        self.resumable()
        (self.base / "flip").write_text("")
        r = sh(self.t, sys.executable, "procedure/pipeline.py", "run", "toy", "make")
        self.assertIn("so it is stale", r.stdout)
        self.assertIn("src.txt", r.stdout)
        self.assertIn("stale", self.verify().stdout)
        (self.base / "flip").unlink()
        r = sh(self.t, sys.executable, "procedure/pipeline.py", "run", "toy", "make")
        self.assertNotIn("so it is stale", r.stdout)
        self.assertNotIn("toy/make: stale", self.verify().stdout)
        self.assertEqual(self.log(), ["0", "1", "2", "1", "2"])
        self.assertEqual(self.values(), [3, 3, 3])

    def test_a_cut_off_run_keeps_no_unit_that_read_a_changed_input(self):
        """pipeline review 19 F1: unit 1 reads src changed to 9 and put back, and the run is cut off at unit 2.
        Unit 1 was written unstamped, so the rerun recomputes units 1 and 2 and every unit holds 3."""
        self.resumable()
        (self.base / "flip").write_text(""); (self.base / "crash").write_text("")
        self.assertNotEqual(sh(self.t, sys.executable, "procedure/pipeline.py", "run", "toy", "make", ok=False).returncode, 0)
        (self.base / "flip").unlink(); (self.base / "crash").unlink()
        sh(self.t, sys.executable, "procedure/pipeline.py", "run", "toy", "make")
        self.assertEqual(self.log(), ["0", "1", "2", "1", "2"])
        self.assertEqual(self.values(), [3, 3, 3])
        self.assertNotIn("toy/make: stale", self.verify().stdout)

    def test_repeated_cut_offs_keep_their_progress(self):
        """pipeline review 19 F2: the digest is a function of the inputs, so a second cut-off run after a change
        recomputes only what is missing, and a stage longer than one run can still finish."""
        self.resumable()
        (self.base / "flip").write_text(""); (self.base / "crash").write_text("")
        sh(self.t, sys.executable, "procedure/pipeline.py", "run", "toy", "make", ok=False)
        (self.base / "flip").unlink()
        sh(self.t, sys.executable, "procedure/pipeline.py", "run", "toy", "make", ok=False)
        sh(self.t, sys.executable, "procedure/pipeline.py", "run", "toy", "make", ok=False)
        self.assertEqual(self.log(), ["0", "1", "2", "1", "2", "2"])
        (self.base / "crash").unlink()
        sh(self.t, sys.executable, "procedure/pipeline.py", "run", "toy", "make")
        self.assertEqual(self.log()[6:], ["2"])
        self.assertEqual(self.values(), [3, 3, 3])

    GLOBBED = ("import os, pathlib, sys, time\nsys.path.insert(0, '../../../procedure')\nimport resume\n"
               "def unit(i):\n"
               "    if i == 1 and os.path.exists('flip'):\n"
               "        pathlib.Path('in/b.txt').write_text('b'); seen = len(list(pathlib.Path('in').glob('*.txt')))\n"
               "        time.sleep(0.01); pathlib.Path('in/b.txt').unlink()\n"
               "    else:\n        seen = len(list(pathlib.Path('in').glob('*.txt')))\n"
               "    if i == 2 and os.path.exists('crash'):\n        sys.exit(9)\n"
               "    return {'i': i, 'seen': seen}\n"
               "if __name__ == '__main__':\n"
               "    for i in range(3):\n"
               "        out = pathlib.Path(f'out/{i}.json')\n"
               "        if not resume.kept(out, unit, i):\n            " + LOGGED)

    def globbed(self):
        (self.base / "in").mkdir()
        (self.base / "in" / "a.txt").write_text("a")
        (self.base / "tools" / "make.py").write_text(self.GLOBBED)
        spec = json.loads((self.base / "pipeline.json").read_text())
        spec["stages"][0]["inputs"] = ["in/*.txt", "tools/make.py"]
        spec["stages"][0]["outputs"] = ["out/*.json"]
        (self.base / "pipeline.json").write_text(json.dumps(spec))

    def seen(self):
        return [json.loads((self.base / "out" / f"{i}.json").read_text())["seen"] for i in range(3)]

    def test_a_file_added_and_removed_under_a_glob_is_seen(self):
        """pipeline review 20 F1: unit 1 sees in/b.txt, made and removed during the run. The directory's stat
        moved, so unit 1 is not stamped: a cut-off run's rerun recomputes it, and a finished run is stale."""
        self.globbed()
        (self.base / "flip").write_text(""); (self.base / "crash").write_text("")
        sh(self.t, sys.executable, "procedure/pipeline.py", "run", "toy", "make", ok=False)
        (self.base / "flip").unlink(); (self.base / "crash").unlink()
        sh(self.t, sys.executable, "procedure/pipeline.py", "run", "toy", "make")
        self.assertEqual(self.log(), ["0", "1", "2", "1", "2"])
        self.assertEqual(self.seen(), [1, 1, 1])
        for p in (self.base / "out").glob("*.json"):
            p.unlink()
        (self.base / "flip").write_text("")
        r = sh(self.t, sys.executable, "procedure/pipeline.py", "run", "toy", "make")
        self.assertIn("so it is stale", r.stdout)
        self.assertIn("content/toy/procedure/in/", r.stdout)
        self.assertIn("stale", self.verify().stdout)

    def test_a_glob_directory_that_holds_outputs_is_not_watched(self):
        """A stage that writes its outputs where a glob input scans (Book I's split-anchor) is not made stale by
        its own writes."""
        (self.base / "in").mkdir()
        (self.base / "in" / "a.txt").write_text("a")
        (self.base / "tools" / "make.py").write_text("import pathlib\npathlib.Path('in/a.out').write_text('x')\n")
        spec = json.loads((self.base / "pipeline.json").read_text())
        spec["stages"][0]["inputs"] = ["in/*.txt", "tools/make.py"]
        spec["stages"][0]["outputs"] = ["in/*.out"]
        (self.base / "pipeline.json").write_text(json.dumps(spec))
        r = sh(self.t, sys.executable, "procedure/pipeline.py", "run", "toy", "make")
        self.assertNotIn("so it is stale", r.stdout)

    def test_a_cut_off_stage_resumes_where_it_stopped(self):
        """note 114 R2: a unit-by-unit tool runs each unit through procedure/resume.py; a rerun after a crash
        computes only the units that are missing, and a changed input recomputes every unit that read it."""
        (self.base / "tools" / "make.py").write_text(
            "import os, pathlib, sys\nsys.path.insert(0, '../../../procedure')\nimport resume\n"
            "def unit(i):\n"
            "    if i == 2 and os.path.exists('crash'):\n        sys.exit(9)\n"
            "    return {'i': i, 'sq': i * i, 'n': int(pathlib.Path('src.txt').read_text())}\n"
            "if __name__ == '__main__':\n"
            "    for i in range(int(pathlib.Path('src.txt').read_text())):\n"
            "        out = pathlib.Path(f'out/{i}.json')\n"
            "        if not resume.kept(out, unit, i):\n            " + LOGGED)
        spec = json.loads((self.base / "pipeline.json").read_text())
        spec["stages"][0]["outputs"] = ["out/*.json"]
        (self.base / "pipeline.json").write_text(json.dumps(spec))
        (self.base / "crash").write_text("")
        r = sh(self.t, sys.executable, "procedure/pipeline.py", "run", "toy", "make", ok=False)
        self.assertNotEqual(r.returncode, 0)
        self.assertEqual(sorted(p.name for p in (self.base / "out").glob("*.json")), ["0.json", "1.json"])
        (self.base / "crash").unlink()
        sh(self.t, sys.executable, "procedure/pipeline.py", "run", "toy", "make")
        self.assertEqual(self.log(), ["0", "1", "2", "2"])   # 0 and 1 kept
        (self.base / "src.txt").write_text("4\n")
        sh(self.t, sys.executable, "procedure/pipeline.py", "run", "toy", "make")
        self.assertEqual(self.log()[4:], ["0", "1", "2", "3"])
        # outside the pipeline nothing is kept and nothing traced
        env_free = sh(self.t, sys.executable, "-c", "import sys; sys.path.insert(0, 'procedure'); import resume; "
                      "print(resume.kept('content/toy/procedure/out/0.json', print, 0))")
        self.assertEqual(env_free.stdout.strip(), "False")

    # note 114: a unit is kept exactly while what its computation used is unchanged
    LIB = ("import os, pathlib\n"
           "K = 1\n"
           "def even(i):\n    return i + K\n"
           "def odd(i):\n    return -i - K\n"
           "def spare(i):\n    return 0\n")
    TRACED = ("import os, pathlib, sys, multiprocessing as mp\nsys.path.insert(0, '../../../procedure')\nimport resume, lib\n"
              "def work(i):\n    return lib.even(i) if i % 2 == 0 else lib.odd(i)\n"
              "def unit(i):\n"
              "    with mp.Pool(2) as pool:\n        v = pool.map(work, [i])[0]\n"
              "    return {'i': i, 'v': v, 'k': os.environ.get('TOY_K')}\n"
              "if __name__ == '__main__':\n"
              "    for i in range(3):\n"
              "        out = pathlib.Path(f'out/{i}.json')\n"
              "        if resume.kept(out, unit, i):\n            print(i, 'kept')\n"
              "        else:\n            " + LOGGED)

    def traced(self):
        (self.base / "tools" / "lib.py").write_text(self.LIB)
        (self.base / "tools" / "make.py").write_text(self.TRACED)
        spec = json.loads((self.base / "pipeline.json").read_text())
        spec["stages"][0]["inputs"] = ["src.txt", "tools/*.py"]
        spec["stages"][0]["outputs"] = ["out/*.json"]
        (self.base / "pipeline.json").write_text(json.dumps(spec))
        self.git_commit()       # note 115 R1: a run anchored at a commit holds across a change git reports
        self.run_traced()
        self.assertEqual(self.computed(), ["0", "1", "2"])

    def run_traced(self, **env):
        """--force: these test the units; the stage's own staleness reads only its declared inputs."""
        import os
        r = subprocess.run([sys.executable, "procedure/pipeline.py", "run", "toy", "make", "--force"], cwd=self.t,
                           capture_output=True, text=True, env={**os.environ, **env})
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        return r

    def log(self, where="computed.log"):
        """The units computed, in the order they were."""
        p = self.base / where
        return p.read_text().split() if p.exists() else []

    def computed(self):
        out = self.log()
        (self.base / "computed.log").unlink(missing_ok=True)
        return out

    def edit(self, rel, old, new):
        p = self.base / rel
        text = p.read_text()
        self.assertIn(old, text)
        p.write_text(text.replace(old, new))

    def test_a_change_no_unit_used_recomputes_nothing(self):
        """A comment, a docstring, a print in the main loop and the body of a function no unit ran change no
        unit. (A new top-level function does: it binds a name every unit's module holds.)"""
        self.traced()
        self.edit("tools/lib.py", "K = 1\n", "# the offset\nK = 1\n")
        self.edit("tools/lib.py", "def even(i):\n", "def even(i):\n    \"\"\"The even case.\"\"\"\n")
        self.edit("tools/make.py", "print(i, 'kept')", "print(i, 'kept, unchanged')")
        self.edit("tools/lib.py", "    return 0\n", "    return 1  # never called\n")
        self.run_traced()
        self.assertEqual(self.computed(), [])

    DATA = ("import json, os, pathlib, sys\nsys.path.insert(0, '../../../procedure')\nimport resume\n"
            "def unit(i):\n"
            "    extra = pathlib.Path('extra.txt').read_text() if os.path.exists('extra.txt') else ''\n"
            "    return {'i': i, 'a': json.loads(pathlib.Path('conf.json').read_text())['a'] + i, 'extra': extra,\n"
            "            'token': os.environ.get('TOY_TOKEN')}\n"
            "if __name__ == '__main__':\n"
            "    for i in range(2):\n"
            "        out = pathlib.Path(f'out/{i}.json')\n"
            "        if not resume.kept(out, unit, i):\n            " + LOGGED)

    def data_tool(self):
        (self.base / "tools" / "make.py").write_text(self.DATA)
        (self.base / "conf.json").write_text('{"a": 1, "b": 2}')
        spec = json.loads((self.base / "pipeline.json").read_text())
        spec["stages"][0]["outputs"] = ["out/*.json"]
        (self.base / "pipeline.json").write_text(json.dumps(spec))
        self.git_commit()
        self.run_traced()
        self.assertEqual(self.computed(), ["0", "1"])

    def test_a_json_file_is_read_by_its_value_since_the_commit(self):
        """note 115 R2, R3: a .json file git reports changed since the run's commit is unchanged while its
        value is (types and key order kept); a trace holds no digest, and one whose commit this clone lacks
        is not held."""
        import re
        self.data_tool()
        tr = (self.base / "traces" / "out" / "0.json").read_text()
        self.assertIsNone(re.search(r"\b[0-9a-f]{64}\b", tr))
        self.assertIn('"content/toy/procedure/conf.json": null', tr)
        (self.base / "conf.json").write_text('{\n "a": 1,\n "b": 2\n}\n')
        self.run_traced()
        self.assertEqual(self.computed(), [])
        (self.base / "conf.json").write_text('{"b": 2, "a": 1}')
        self.run_traced()
        self.assertEqual(self.computed(), ["0", "1"])
        self.git_commit()
        self.run_traced()
        self.assertEqual(self.computed(), [])             # kept, and anchored at the new commit
        self.assertEqual(json.loads((self.base / "traces" / "out" / "0.json").read_text())["base"],
                         sh(self.t, "git", "rev-parse", "HEAD").stdout.strip())
        tp = self.base / "traces" / "out" / "1.json"
        tr = json.loads(tp.read_text())
        tr["base"] = "0" * 40
        tp.write_text(json.dumps(tr))
        self.run_traced()
        self.assertEqual(self.computed(), ["1"])

    def test_a_file_not_committed_when_read_is_held_by_its_stat(self):
        """note 115 R2: a repository file that differs from the run's commit is held while its stat is, so a
        write with the same content recomputes, and once it is committed the next run anchors the trace there."""
        import os
        self.data_tool()
        (self.base / "extra.txt").write_text("e")
        self.run_traced()
        self.assertEqual(self.computed(), ["0", "1"])
        self.run_traced()
        self.assertEqual(self.computed(), [])
        tr = json.loads((self.base / "traces" / "out" / "0.json").read_text())
        self.assertEqual(tr["repo"]["content/toy/procedure/extra.txt"][2], 1)    # [mtime, ctime, size, inode]
        (self.base / "extra.txt").write_text("e")
        self.run_traced()
        self.assertEqual(self.computed(), ["0", "1"])
        self.git_commit()
        self.run_traced()                                  # kept, and anchored at the commit that holds it
        self.assertEqual(self.computed(), [])
        tr = json.loads((self.base / "traces" / "out" / "0.json").read_text())
        self.assertIsNone(tr["repo"]["content/toy/procedure/extra.txt"])
        os.utime(self.base / "extra.txt", ns=(1, 1))       # committed: its stat no longer counts
        self.run_traced()
        self.assertEqual(self.computed(), [])

    def test_a_variable_whose_name_marks_a_secret_is_never_written(self):
        """note 115 R3: values are written into the trace, so a unit that reads a secret's value is not traced."""
        self.data_tool()
        r = self.run_traced(TOY_TOKEN="s3cr3t")
        self.assertIn("whose value no trace holds", r.stdout)
        self.assertEqual(self.computed(), ["0", "1"])
        for p in (self.base / "traces").rglob("*.json"):
            self.assertNotIn("s3cr3t", p.read_text())
        self.run_traced(TOY_TOKEN="s3cr3t")
        self.assertEqual(self.computed(), ["0", "1"])

    def test_a_change_recomputes_exactly_the_units_that_ran_it(self):
        """odd() ran (in a pool worker) only for unit 1; a module constant is part of every unit."""
        self.traced()
        self.edit("tools/lib.py", "return -i - K", "return -i - K - 1")
        self.run_traced()
        self.assertEqual(self.computed(), ["1"])
        self.assertEqual(json.loads((self.base / "out" / "1.json").read_text())["v"], -3)
        self.edit("tools/lib.py", "K = 1", "K = 2")
        self.run_traced()
        self.assertEqual(self.computed(), ["0", "1", "2"])

    def test_an_environment_variable_read_is_part_of_the_unit(self):
        self.traced()
        self.run_traced(TOY_K="5")
        self.assertEqual(self.computed(), ["0", "1", "2"])
        self.run_traced(TOY_K="5")
        self.assertEqual(self.computed(), [])

    def test_a_module_that_now_shadows_an_import_recomputes(self):
        """lib is found in tools/; a lib.py earlier on the path would be imported instead."""
        self.traced()
        self.edit("tools/make.py", "sys.path.insert(0, '../../../procedure')\n",
                  "sys.path.insert(0, '../../../procedure')\nsys.path.insert(0, 'first')\n")
        (self.base / "first").mkdir()
        self.run_traced()
        self.assertEqual(self.computed(), ["0", "1", "2"])       # make.py's top level changed
        (self.base / "first" / "lib.py").write_text(self.LIB.replace("K = 1", "K = 7"))
        self.run_traced()
        self.assertEqual(self.computed(), ["0", "1", "2"])
        self.assertEqual(json.loads((self.base / "out" / "0.json").read_text())["v"], 7)

    def test_a_unit_that_starts_a_process_is_never_kept(self):
        self.traced()
        self.edit("tools/make.py", "    return {'i': i,", "    import subprocess; subprocess.run(['true'])\n    return {'i': i,")
        r = self.run_traced()
        self.assertIn("written without a trace", r.stdout)
        self.assertEqual(self.computed(), ["0", "1", "2"])
        self.run_traced()
        self.assertEqual(self.computed(), ["0", "1", "2"])

    def test_a_file_read_while_a_module_is_imported_is_part_of_the_unit(self):
        """pipeline review 28 F1: lib's top level reads a table under the import system's frames."""
        self.traced()
        (self.base / "tools" / "table.txt").write_text("1")
        self.edit("tools/lib.py", "K = 1\n", "K = int((pathlib.Path(__file__).parent / 'table.txt').read_text())\n")
        self.run_traced()
        self.assertEqual(self.computed(), ["0", "1", "2"])
        (self.base / "tools" / "table.txt").write_text("4")
        self.run_traced()
        self.assertEqual(self.computed(), ["0", "1", "2"])
        self.assertEqual(json.loads((self.base / "out" / "0.json").read_text())["v"], 4)

    def test_a_method_of_a_class_under_an_if_is_hashed(self):
        """pipeline review 28 F2: methods of a class under a compound statement are code units too."""
        self.traced()
        self.edit("tools/lib.py", "def even(i):\n    return i + K\n",
                  "if True:\n    class E:\n        def f(self, i):\n            return i + K\ndef even(i):\n    return E().f(i)\n")
        self.run_traced()
        self.assertEqual(self.computed(), ["0", "1", "2"])
        self.git_commit()
        self.run_traced()                # kept, and anchored at the commit that holds the new lib.py (note 115 R1)
        self.assertEqual(self.computed(), [])
        self.edit("tools/lib.py", "            return i + K\n", "            return i + K + 10\n")
        self.run_traced()
        self.assertEqual(self.computed(), ["0", "2"])

    def test_a_unit_in_another_working_directory_recomputes(self):
        """note 114 review 2 B4: a relative path names a different file from another directory."""
        self.traced()
        self.edit("tools/make.py", "sys.path.insert(0, '../../../procedure')\n",
                  "sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / 'procedure'))\n"
                  "sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))\n")
        self.edit("tools/make.py", "if __name__ == '__main__':\n",
                  "if __name__ == '__main__':\n    os.chdir(os.environ.get('TOY_DIR', '.'))\n")
        (self.base / "sub").mkdir()
        self.run_traced()
        self.computed()
        self.run_traced(TOY_DIR="sub")
        self.assertEqual(self.log("sub/computed.log"), ["0", "1", "2"])

    def test_a_spawned_pool_is_never_kept(self):
        """pipeline review 28 F3: spawn starts its workers unwatched, so the unit is written untraced."""
        self.traced()
        self.edit("tools/make.py", "mp.Pool(2)", "mp.get_context('spawn').Pool(2)")
        r = self.run_traced()
        self.assertIn("a process started by exec", r.stdout)
        self.assertEqual(self.computed(), ["0", "1", "2"])
        self.run_traced()
        self.assertEqual(self.computed(), ["0", "1", "2"])

    def test_a_recomputed_unit_with_the_same_record_leaves_its_file(self):
        """note 114 review 1 B2, note 115 R6: the trace is kept beside the record, and a unit recomputed because
        code it ran changed, with a record of the same value, does not write its file (a write policy, seen in
        the file's modification time)."""
        import os
        self.traced()
        before = os.stat(self.base / "out" / "0.json").st_mtime_ns
        self.assertTrue((self.base / "traces" / "out" / "0.json").is_file())
        self.edit("tools/lib.py", "return i + K", "return K + i")
        self.run_traced()
        self.assertEqual(self.computed(), ["0", "2"])
        self.assertEqual(os.stat(self.base / "out" / "0.json").st_mtime_ns, before)

    def test_a_function_never_started_is_held_by_its_kind_and_docstring(self):
        """note 114 review 1 B1: a generator called but never started, and a docstring read, recompute."""
        self.traced()
        self.edit("tools/lib.py", "def spare(i):\n    return 0\n", "def spare(i):\n    \"\"\"one\"\"\"\n    yield 0\n")
        self.edit("tools/make.py", "'k': os.environ.get('TOY_K')}", "'k': os.environ.get('TOY_K'), "
                  "'g': type(lib.spare(0)).__name__, 'd': lib.spare.__doc__}")
        self.run_traced()
        self.computed()
        self.edit("tools/lib.py", "    yield 0\n", "    return 0\n")
        self.run_traced()
        self.assertEqual(self.computed(), ["0", "1", "2"])
        self.edit("tools/lib.py", "one", "two")
        self.run_traced()
        self.assertEqual(self.computed(), ["0", "1", "2"])

    def test_the_interpreters_start_up_settings_are_part_of_the_unit(self):
        """note 114 review 4 F1: -O drops asserts, a locale changes the default encoding."""
        self.traced()
        self.run_traced(PYTHONOPTIMIZE="1")
        self.assertEqual(self.computed(), ["0", "1", "2"])
        self.run_traced(PYTHONOPTIMIZE="1")
        self.assertEqual(self.computed(), [])
        self.run_traced(PYTHONOPTIMIZE="1", LC_ALL="C")
        self.assertEqual(self.computed(), ["0", "1", "2"])

    def test_package_data_read_through_a_loader_is_part_of_the_unit(self):
        """note 114 review 4 F2: pkgutil.get_data reads through importlib's FileLoader.get_data."""
        self.traced()
        (self.base / "tools" / "pkg").mkdir()
        (self.base / "tools" / "pkg" / "__init__.py").write_text("")
        (self.base / "tools" / "pkg" / "d.txt").write_text("1")
        self.edit("tools/make.py", "'k': os.environ.get('TOY_K')}",
                  "'k': os.environ.get('TOY_K'), 'd': __import__('pkgutil').get_data('pkg', 'd.txt').decode()}")
        self.run_traced()
        self.computed()
        self.run_traced()
        self.assertEqual(self.computed(), [])
        (self.base / "tools" / "pkg" / "d.txt").write_text("2")
        self.run_traced()
        self.assertEqual(self.computed(), ["0", "1", "2"])

    def test_a_modules_own_source_read_as_data_is_part_of_the_unit(self):
        """note 114 review 6 G2: pkgutil.get_data of a module's own file is a data read, not an import."""
        self.traced()
        (self.base / "tools" / "pkg").mkdir()
        (self.base / "tools" / "pkg" / "__init__.py").write_text("# one\n")
        self.edit("tools/make.py", "'k': os.environ.get('TOY_K')}",
                  "'k': os.environ.get('TOY_K'), 's': __import__('pkgutil').get_data('pkg', '__init__.py').decode()}")
        self.run_traced()
        self.computed()
        self.run_traced()
        self.assertEqual(self.computed(), [])
        (self.base / "tools" / "pkg" / "__init__.py").write_text("# two\n")
        self.run_traced()
        self.assertEqual(self.computed(), ["0", "1", "2"])

    def test_what_site_runs_at_start_up_is_part_of_the_unit(self):
        """note 114 review 6 G1: the unit starts without site and runs it under the watch, so a
        usercustomize module that appears in the user site recomputes."""
        import os, sysconfig
        user = self.base / "userbase"
        site_dir = pathlib.Path(sysconfig.get_path("purelib", f"{os.name}_user", vars={"userbase": str(user)}))
        self.traced()
        self.edit("tools/make.py", "'k': os.environ.get('TOY_K')}",
                  "'k': os.environ.get('TOY_K'), 'm': getattr(__import__('builtins'), 'SITE_MARK', None)}")
        self.run_traced(PYTHONUSERBASE=str(user))
        self.computed()
        self.run_traced(PYTHONUSERBASE=str(user))
        self.assertEqual(self.computed(), [])
        site_dir.mkdir(parents=True)
        (site_dir / "usercustomize.py").write_text("import builtins\nbuiltins.SITE_MARK = 'here'\n")
        self.run_traced(PYTHONUSERBASE=str(user))
        self.assertEqual(self.computed(), ["0", "1", "2"])
        self.assertEqual(json.loads((self.base / "out" / "0.json").read_text())["m"], "here")

    def test_a_modules_source_read_through_get_source_is_part_of_the_unit(self):
        """note 114 review 8 H1: a loader's get_source reaches get_data through importlib's own frames;
        only the import machinery loading the file as a module is not a data read."""
        self.traced()
        (self.base / "tools" / "pkg").mkdir()
        (self.base / "tools" / "pkg" / "__init__.py").write_text("# one\n")
        self.edit("tools/make.py", "'k': os.environ.get('TOY_K')}",
                  "'k': os.environ.get('TOY_K'), "
                  "'s': __import__('pkg') and __import__('importlib.util').util.find_spec('pkg').loader.get_source('pkg')}")
        self.run_traced()
        self.computed()
        self.run_traced()
        self.assertEqual(self.computed(), [])
        (self.base / "tools" / "pkg" / "__init__.py").write_text("# two\n")     # imported, so its code is traced too
        self.run_traced()
        self.assertEqual(self.computed(), ["0", "1", "2"])

    def test_the_standard_library_and_the_interpreter_are_kept_by_their_owner(self):
        """note 115 R2 (theory reviews 1 B1 and 2 F1): installed files carry clamped times, so a standard-library
        module (json, imported before the watch starts; sitecustomize where the image has one) and the
        interpreter's binary are in the trace by the interpreter's build, and a different one recomputes."""
        import json as J, os
        self.traced()
        tp = self.base / "traces" / "out" / "0.json"
        tr = json.loads(tp.read_text())
        self.assertEqual(tr["outside"][os.path.abspath(J.__file__)], ["python", sys.version])
        self.assertIn(os.path.realpath(sys.executable), tr["startup"]["binary"])
        r = subprocess.run([sys.executable, "-c", "import sitecustomize; print(sitecustomize.__file__)"],
                           capture_output=True, text=True)
        if r.returncode == 0:
            self.assertIn(os.path.abspath(r.stdout.strip()), tr["outside"])
        tr["outside"][os.path.abspath(J.__file__)] = ["python", sys.version + " (another build)"]   # as if rebuilt
        tp.write_text(json.dumps(tr))
        self.run_traced()
        self.assertEqual(self.computed(), ["0"])

    def test_a_module_resolved_by_import_module_that_is_now_shadowed_recomputes(self):
        """note 114 round 5: importlib.import_module resolves a name with no import audit event; every
        resolution passes through importlib's _find_spec, which the watch records."""
        self.traced()
        (self.base / "first").mkdir()
        (self.base / "tools" / "extra.py").write_text("V = 1\n")
        self.edit("tools/make.py", "sys.path.insert(0, '../../../procedure')\n",
                  "sys.path.insert(0, '../../../procedure')\nsys.path.insert(0, 'first')\n")
        self.edit("tools/make.py", "'k': os.environ.get('TOY_K')}",
                  "'k': os.environ.get('TOY_K'), 'x': __import__('importlib').import_module('extra').V}")
        self.run_traced()
        self.computed()
        self.run_traced()
        self.assertEqual(self.computed(), [])
        (self.base / "first" / "extra.py").write_text("V = 2\n")
        self.run_traced()
        self.assertEqual(self.computed(), ["0", "1", "2"])
        self.assertEqual(json.loads((self.base / "out" / "0.json").read_text())["x"], 2)

    def test_a_module_found_by_util_find_spec_that_is_now_shadowed_recomputes(self):
        """note 114 review 10 I1: importlib.util.find_spec holds its own binding of _find_spec. The watch
        records the search at the file system: each folder a finder lists and each path it tries."""
        self.traced()
        (self.base / "first").mkdir()
        (self.base / "tools" / "extra.py").write_text("V = 1\n")
        self.edit("tools/make.py", "sys.path.insert(0, '../../../procedure')\n",
                  "sys.path.insert(0, '../../../procedure')\nsys.path.insert(0, 'first')\n")
        self.edit("tools/make.py", "'k': os.environ.get('TOY_K')}",
                  "'k': os.environ.get('TOY_K'), "
                  "'x': os.path.basename(os.path.dirname(__import__('importlib.util').util.find_spec('extra').origin))}")
        self.run_traced()
        self.computed()
        self.run_traced()
        self.assertEqual(self.computed(), [])
        (self.base / "first" / "extra.py").write_text("V = 2\n")
        self.run_traced()
        self.assertEqual(self.computed(), ["0", "1", "2"])
        self.assertEqual(json.loads((self.base / "out" / "0.json").read_text())["x"], "first")

    def test_a_folder_searched_by_a_finder_called_directly_is_part_of_the_unit(self):
        """note 114 round 6: a finder asked directly (pkgutil.get_importer) bypasses every import entry
        point; its search records each candidate's kind, so a module appearing in that folder recomputes."""
        self.traced()
        (self.base / "first").mkdir()
        self.edit("tools/make.py", "'k': os.environ.get('TOY_K')}",
                  "'k': os.environ.get('TOY_K'), "
                  "'x': __import__('pkgutil').get_importer('first').find_spec('extra') is not None}")
        self.run_traced()
        self.computed()
        self.run_traced()
        self.assertEqual(self.computed(), [])
        (self.base / "first" / "extra.py").write_text("V = 2\n")
        self.run_traced()
        self.assertEqual(self.computed(), ["0", "1", "2"])
        self.assertTrue(json.loads((self.base / "out" / "0.json").read_text())["x"])

    def test_a_path_resolved_through_a_link_is_kept_and_a_retargeted_link_recomputes(self):
        """note 114 review 11 B1: realpath lstats each component and reads each link's target; both are
        recorded and compared by the same call, so an unchanged link keeps the unit and a link pointed
        at another file recomputes it."""
        import os
        self.traced()
        (self.base / "a.txt").write_text("a")
        (self.base / "b.txt").write_text("b")
        os.symlink("a.txt", self.base / "data.txt")
        self.edit("tools/make.py", "'k': os.environ.get('TOY_K')}",
                  "'k': os.environ.get('TOY_K'), 'd': pathlib.Path('data.txt').resolve().name}")
        self.run_traced()
        self.computed()
        self.run_traced()
        self.assertEqual(self.computed(), [])
        (self.base / "data.txt").unlink()
        os.symlink("b.txt", self.base / "data.txt")
        self.run_traced()
        self.assertEqual(self.computed(), ["0", "1", "2"])
        self.assertEqual(json.loads((self.base / "out" / "0.json").read_text())["d"], "b.txt")

    def test_a_listed_entry_whose_kind_changes_recomputes(self):
        """pipeline review 34 J1: DirEntry.is_file and is_symlink answer from the listing, so the listing
        records each entry's own kind and its followed kind."""
        import os
        self.traced()
        (self.base / "data").mkdir()
        (self.base / "data" / "g.txt").write_text("g")
        self.edit("tools/make.py", "'k': os.environ.get('TOY_K')}",
                  "'k': os.environ.get('TOY_K'), 'f': sorted(e.name for e in os.scandir('data') if e.is_file()), "
                  "'l': sorted(e.name for e in os.scandir('data') if e.is_symlink())}")
        self.run_traced()
        self.computed()
        self.run_traced()
        self.assertEqual(self.computed(), [])
        (self.base / "data" / "g.txt").unlink()
        os.symlink("missing.txt", self.base / "data" / "g.txt")
        self.run_traced()
        self.assertEqual(self.computed(), ["0", "1", "2"])
        self.assertEqual(json.loads((self.base / "out" / "0.json").read_text())["f"], [])
        (self.base / "data" / "g.txt").unlink()
        (self.base / "real").mkdir()
        (self.base / "data" / "sub").mkdir()
        self.run_traced()
        self.computed()
        (self.base / "data" / "sub").rmdir()
        os.symlink("../real", self.base / "data" / "sub")
        self.run_traced()
        self.assertEqual(self.computed(), ["0", "1", "2"])
        self.assertEqual(json.loads((self.base / "out" / "0.json").read_text())["l"], ["sub"])

    def test_what_a_listed_link_answers_is_recorded_when_the_unit_asks(self):
        """pipeline review 36 K1, theory review 16: a listed link's target lies outside the listed folder.
        Its kind is recorded when the unit asks, so a change during the run cannot be recorded instead."""
        import os
        self.traced()
        (self.base / "d").mkdir()
        (self.base / "x").write_text("x")
        os.symlink("../x", self.base / "d" / "l")
        self.edit("tools/make.py", "    return {'i': i,",
                  "    seen = [(e.name, e.is_file()) for e in os.scandir('d')]\n"
                  "    if os.environ.get('TOY_FLIP'):\n"
                  "        try:\n            os.unlink('x'); os.mkdir('x')\n"
                  "        except OSError:\n            pass\n"
                  "    return {'seen': seen, 'i': i,")
        self.run_traced()
        self.computed()
        self.run_traced(TOY_FLIP="1")            # unit 0 reads x as a file, then makes it a folder
        self.computed()
        self.run_traced(TOY_FLIP="1")
        self.computed()
        self.assertEqual(json.loads((self.base / "out" / "0.json").read_text())["seen"], [["l", False]])

    def test_a_link_retargeted_while_the_unit_runs_is_not_kept(self):
        """note 114 round 9: a file read through a link is checked after the run through the link as it
        is then; a link replaced during the run (to an older file) has a new ctime of its own."""
        import os
        self.traced()
        for d, v in (("a", "A"), ("b", "B")):
            (self.base / d).mkdir()
            (self.base / d / "v.txt").write_text(v)
        os.symlink("a", self.base / "cfg")
        self.edit("tools/make.py", "    return {'i': i,",
                  "    v = open('cfg/v.txt').read()\n"
                  "    if i == 0:\n"
                  "        os.unlink('cfg'); os.symlink('b', 'cfg')\n"
                  "    return {'v': v, 'i': i,")
        self.run_traced()                        # unit 0 reads A, then points cfg at b (no read recorded)
        self.assertEqual(json.loads((self.base / "out" / "0.json").read_text())["v"], "A")
        self.computed()
        self.run_traced()
        self.assertIn("0", self.computed())
        self.assertEqual(json.loads((self.base / "out" / "0.json").read_text())["v"], "B")

    def test_a_file_of_a_fully_read_folder_changed_while_the_unit_runs_is_not_kept(self):
        """note 114 round 9: a folder whose every file was read is recorded as one digest after the run;
        each of its files is bracketed by its own ctime, since a write in place leaves the folder's alone."""
        self.traced()
        (self.base / "t").mkdir()
        (self.base / "t" / "a.txt").write_text("1")
        (self.base / "t" / "b.txt").write_text("1")
        self.edit("tools/make.py", "    return {'i': i,",
                  "    v = [open(f't/{n}').read() for n in ('a.txt', 'b.txt')]\n"
                  "    if i == 0:\n        open('t/a.txt', 'w').write('2')\n"
                  "    return {'v': v, 'i': i,")
        self.run_traced()                        # unit 0 reads 1, then writes 2 (no read recorded)
        self.computed()
        self.run_traced()
        self.assertIn("0", self.computed())
        self.assertEqual(json.loads((self.base / "out" / "0.json").read_text())["v"], ["2", "1"])

    def test_an_environment_variable_is_recorded_as_the_unit_read_it(self):
        """note 114 round 9: a variable's value is recorded at the read, not after the run, when the unit
        may have changed it."""
        self.traced()
        self.edit("tools/make.py", "    return {'i': i,",
                  "    v = os.environ.get('TOY_V')\n    os.environ['TOY_V'] = 'set'\n    return {'v': v, 'i': i,")
        self.run_traced()
        self.computed()
        self.run_traced(TOY_V="set")
        self.assertEqual(self.computed(), ["0", "1", "2"])
        self.assertEqual(json.loads((self.base / "out" / "0.json").read_text())["v"], "set")

    def test_reads_through_bindings_taken_before_the_watch_are_seen(self):
        """pipeline review 37 L1: glob holds os.lstat and os.scandir bound before the unit starts. The watch
        is the system calls, which no binding can skip: a link that becomes a folder, and a literal name
        that appears, both recompute."""
        import os
        self.traced()
        (self.base / "d").mkdir()
        (self.base / "x").write_text("x")
        os.symlink("../x", self.base / "d" / "s")
        self.edit("tools/make.py", "'k': os.environ.get('TOY_K')}",
                  "'k': os.environ.get('TOY_K'), 'g': sorted(str(p) for p in pathlib.Path('d').glob('*/f.txt')), "
                  "'h': sorted(str(p) for p in pathlib.Path('d').glob('lit.txt'))}")
        self.run_traced()
        self.computed()
        self.run_traced()
        self.assertEqual(self.computed(), [])
        (self.base / "x").unlink()
        (self.base / "x").mkdir()
        (self.base / "x" / "f.txt").write_text("f")
        self.run_traced()
        self.assertEqual(self.computed(), ["0", "1", "2"])
        self.assertEqual(json.loads((self.base / "out" / "0.json").read_text())["g"], ["d/s/f.txt"])
        (self.base / "d" / "lit.txt").write_text("l")
        self.run_traced()
        self.assertEqual(self.computed(), ["0", "1", "2"])
        self.assertEqual(json.loads((self.base / "out" / "0.json").read_text())["h"], ["d/lit.txt"])

    def test_the_bracket_starts_before_the_interpreter_does(self):
        """note 114 review 18 L1: the interpreter, libpython and the modules the helper imports are read
        before its first line runs; the bracket starts in the parent, before the process exists, and the
        trace holds those files by content."""
        import os, json as J
        self.traced()
        tr = json.loads((self.base / "traces" / "out" / "0.json").read_text())
        self.assertIn(os.path.abspath(J.__file__), tr["outside"])
        self.assertIn("procedure/resume.py", tr["repo"])
        src = (self.t / "procedure" / "resume.py").read_text()
        self.assertIn("started = time.time_ns() - 50_000_000     # before the process exists", src)

    def test_a_read_under_proc_is_never_kept(self):
        """note 114 reviews 19 B1 and 20 M1: /proc holds the environment, any file (through root and cwd)
        and other processes' state. Only the process's own memory map and status line are left out; any
        other read there makes the unit untraced, so it is recomputed at every run."""
        self.traced()
        (self.base / "data.txt").write_text("a")
        reads = ["open('/proc/self/environ', 'rb').read().count(b'TOY_X=')",
                 f"open('/proc/self/root{self.base / 'data.txt'}').read()",
                 "open('/proc/self/cwd/data.txt').read()",
                 "open(f'/proc/{os.getppid()}/environ', 'rb').read().count(b'TOY_X=')",
                 "sorted(os.listdir('/proc/self/fd'))[:0]",
                 "os.path.exists('/proc/self/root/nothing')"]
        last = "'k': os.environ.get('TOY_K')}"
        for r in reads:
            self.edit("tools/make.py", last, f"'k': os.environ.get('TOY_K'), 'p': {r}}}")
            last = f"'k': os.environ.get('TOY_K'), 'p': {r}}}"
            self.run_traced()
            self.computed()
            self.run_traced()
            self.assertEqual(self.computed(), ["0", "1", "2"], r)

    def test_a_write_calls_answer_is_part_of_the_unit(self):
        """note 114 reviews 19 B2 and 20 M2: a failed mkdir, unlink or rename tells whether a name exists,
        so it makes the unit untraced; a name the unit made was free, which is recorded and checked."""
        import os
        self.traced()
        (self.base / "flag").mkdir()
        self.edit("tools/make.py", "    return {'i': i,",
                  "    try:\n        os.mkdir('flag'); first = True\n"
                  "    except OSError:\n        first = False\n"
                  "    return {'first': first, 'i': i,")
        self.run_traced()
        self.computed()
        self.run_traced()
        self.assertEqual(self.computed(), ["0", "1", "2"])
        for bad in ("os.unlink('nothere')", "os.rename('nothere', 'there')", "os.rmdir('flag')"):
            self.edit("tools/make.py", "    try:\n        os.mkdir('flag')", f"    try:\n        {bad}")
            self.run_traced()
            self.computed()
            self.run_traced()
            self.assertEqual(self.computed(), ["0", "1", "2"], bad)
            self.edit("tools/make.py", f"    try:\n        {bad}", "    try:\n        os.mkdir('flag')")
        # made and removed by the unit: the name was free, and is kept while it stays free
        self.edit("tools/make.py", "os.mkdir('flag'); first = True", "os.mkdir(f'm{i}'); os.rmdir(f'm{i}'); first = True")
        self.run_traced()
        self.computed()
        self.run_traced()
        self.assertEqual(self.computed(), [])
        (self.base / "m1").mkdir()
        self.run_traced()
        self.assertEqual(self.computed(), ["1"])
        self.assertFalse(json.loads((self.base / "out" / "1.json").read_text())["first"])
        os.rmdir(self.base / "m1")

    def test_a_file_opened_for_appending_is_read(self):
        """note 114 reviews 21 B1 and 22 N1: an append open's descriptor answers the file's size (Python's
        append mode seeks to the end), through calls the tracer does not show. The open is a read of the
        file, hashed and bracketed, so a file grown by another writer recomputes the unit."""
        self.traced()
        (self.base / "grow").write_text("abc")
        self.edit("tools/make.py", "    return {'i': i,",
                  "    with open('grow', 'a') as f:\n        size = f.tell()\n"
                  "    return {'size': size, 'i': i,")
        self.run_traced()
        self.computed()
        self.run_traced()
        self.assertEqual(self.computed(), [])
        (self.base / "grow").write_text("abcdefghij")
        self.run_traced()
        self.assertEqual(self.computed(), ["0", "1", "2"])
        self.assertEqual(json.loads((self.base / "out" / "0.json").read_text())["size"], 10)

    def test_a_descriptor_call_that_does_not_answer_from_content_is_never_kept(self):
        """note 114 reviews 23 B1, 24 P1, pipeline review 41 O1: a lock test, a file system's counts and
        extended attributes are answered through a descriptor of a file the trace holds, but not from its
        content. Every call on a descriptor is traced, and one
        the model does not allow makes the unit untraced."""
        self.traced()
        (self.base / "lockf").write_text("x")
        last = "'k': os.environ.get('TOY_K')}"
        for r in ("__import__('fcntl').flock(open('lockf'), 6)",
                  "(lambda f: os.fstatvfs(f.fileno()).f_ffree)(open('lockf'))",
                  "__import__('fcntl').fcntl(open('lockf'), 1025)",
                  "(lambda f: os.listxattr(f.fileno()))(open('lockf'))"):
            self.edit("tools/make.py", last, f"'k': os.environ.get('TOY_K'), 'p': {r}}}")
            last = f"'k': os.environ.get('TOY_K'), 'p': {r}}}"
            self.run_traced()
            self.computed()
            self.run_traced()
            self.assertEqual(self.computed(), ["0", "1", "2"], r)

    def test_a_file_the_unit_writes_is_bracketed(self):
        """note 114 review 24 P2: another process may write a file the unit made or truncated while it runs,
        and a write moves the ctime whoever made it. A file the unit wrote that is still there after the
        run makes it untraced; one it made and removed is kept while its name stays free."""
        self.traced()
        for w in ("open('w.txt', 'w').write('a')", "open(f'x{i}.txt', 'x').write('a')"):
            self.edit("tools/make.py", "    return {'i': i,", f"    {w}\n    return {{'i': i,")
            self.run_traced()
            self.computed()
            for f in self.base.glob("x*.txt"):
                f.unlink()                       # its name free again: only the bracket recomputes it
            self.run_traced()
            self.assertEqual(self.computed(), ["0", "1", "2"], w)
            self.edit("tools/make.py", f"    {w}\n    return {{'i': i,", "    return {'i': i,")

    def test_a_trace_written_by_another_version_of_the_helper_is_not_held(self):
        """note 114 round 4: a watcher that changed may record more than the one that wrote the trace."""
        self.traced()
        p = self.t / "procedure" / "resume.py"
        text = p.read_text()
        self.assertIn("    def stop(self):\n", text)
        p.write_text(text.replace("    def stop(self):\n", "    def stop(self):\n        pass\n", 1))
        self.run_traced()
        self.assertEqual(self.computed(), ["0", "1", "2"])
        self.run_traced()
        self.assertEqual(self.computed(), [])

    def test_a_unit_that_raises_fails_the_run_and_writes_nothing(self):
        self.traced()
        self.edit("tools/lib.py", "return i + K", "raise ValueError('no')")
        r = subprocess.run([sys.executable, "procedure/pipeline.py", "run", "toy", "make"], cwd=self.t,
                           capture_output=True, text=True)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("ValueError: no", r.stderr)


if __name__ == "__main__":
    unittest.main()
