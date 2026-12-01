"""Theory review 1 of note 115 (round 1, reader A): probes of R2 and R3 (unit reuse by git, parsed form and
stat) on the scratch repository of procedure/tests/test_pipeline.py, with the unit's files committed so
that the run is anchored at a commit (R1).

    python3 docs/reviews/theory/115-staleness-without-byte-checks-review-1-check.py

Each probe makes a change and asserts the sound outcome: the unit is written untraced, or it is kept
with nothing changed and recomputed after a change that a fresh run would see. The controls assert the
reuse R2 promises (a reformatted .json file keeps the unit).
"""
import json, os, pathlib, subprocess, sys, tempfile, unittest

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "procedure" / "tests"))
import test_pipeline as T  # noqa: E402


class Probe(T.PipelineTest):
    def setup_unit(self, lib, body, files=None):
        (self.base / "tools" / "lib.py").write_text(lib)
        for name, data in (files or {}).items():
            p = self.base / "tools" / name
            p.write_bytes(data) if isinstance(data, bytes) else p.write_text(data)
        (self.base / "tools" / "make.py").write_text(
            "import os, pathlib, sys\nsys.path.insert(0, '../../../procedure')\nimport resume, lib\n"
            "def unit(i):\n"
            f"    return {body}\n"
            "if __name__ == '__main__':\n"
            "    out = pathlib.Path('out/0.json')\n"
            "    if not resume.kept(out, unit, 0):\n"
            "        with open('computed.log', 'a') as f: f.write('0\\n')\n"
            "        resume.compute(out, unit, 0)\n")
        spec = json.loads((self.base / "pipeline.json").read_text())
        spec["stages"][0]["inputs"] = ["src.txt", "tools/*.py", "tools/*.json"]
        spec["stages"][0]["outputs"] = ["out/*.json", "traces/out/*.json"]
        (self.base / "pipeline.json").write_text(json.dumps(spec))
        self.git_commit()
        self.run_traced()
        self.assertEqual(self.computed(), ["0"])
        return (self.base / "traces" / "out" / "0.json").exists()

    def sound_after(self, traced, change, fresh=None, commit=True):
        print("traced:", traced)
        if traced:
            self.run_traced()
            self.assertEqual(self.computed(), [], "not kept with nothing changed")
        change()
        if commit:
            self.git_commit()
        self.run_traced()
        self.assertEqual(self.computed(), ["0"], "kept after the change")
        if fresh is not None:
            self.assertIn(fresh, (self.base / "out" / "0.json").read_text())

    def test_control_reformatted_json_is_kept(self):
        """R2: a .json file git reports changed whose parsed value is the same keeps the unit."""
        t = self.setup_unit("import json\nX = 0\n", "{'v': lib.json.load(open('tools/data.json'))['x']}",
                            {"data.json": '{"x": 1}'})
        self.assertTrue(t)
        (self.base / "tools" / "data.json").write_text('{\n  "x": 1\n}\n')
        self.git_commit()
        self.run_traced()
        self.assertEqual(self.computed(), [], "recomputed for a layout change")
        (self.base / "tools" / "data.json").write_text('{"x": 2}')
        self.git_commit()
        self.run_traced()
        self.assertEqual(self.computed(), ["0"])

    def test_new_outside_file_rewritten_with_its_mtime_set_back(self):
        """R2: a file outside the repository is unchanged while its size and mtime are. Both are set by the
        writer: os.utime, `touch -d`, `cp -p`, `tar -x`, `rsync -a` put an mtime back. Here a file outside
        the repository is rewritten with other bytes of the same size and its old mtime."""
        d = pathlib.Path(tempfile.mkdtemp())
        p = d / "table.txt"
        p.write_text("a")
        st = os.stat(p)
        t = self.setup_unit("X = 0\n", f"{{'v': open({str(p)!r}).read()}}")

        def change():
            p.write_text("b")
            os.utime(p, ns=(st.st_atime_ns, st.st_mtime_ns))
        self.sound_after(t, change, '"b"', commit=False)

    def test_note114_r25_b1_hole_in_a_committed_file(self):
        """Note 114 review 25 B1 under note 115: SEEK_HOLE answers a file's allocation. With the file
        committed, writing the same bytes back out leaves git reporting no change, so the unit is held."""
        p = self.base / "tools" / "data.bin"
        with open(p, "wb") as f:
            f.write(b"a" * 4096)
            f.seek(1 << 20)
            f.write(b"b")
        t = self.setup_unit("import os\nX = 0\ndef get():\n    fd = os.open('tools/data.bin', os.O_RDONLY)\n"
                            "    return os.lseek(fd, 0, os.SEEK_HOLE)\n", "{'v': lib.get()}")
        self.sound_after(t, lambda: p.write_bytes(p.read_bytes()), '"v": 1048577', commit=False)


class Inventory(unittest.TestCase):
    def test_new_dag_publish_digest(self):
        """§1 lists every byte check in procedure/. dag.py's C12 compares fresh-start.json's "abandons"
        (a sha256 of the previous dag.json) with V.sha(dag.json), or with the ledger's recorded output
        hash. R6 removed verify.sha and the ledger now records outputs as a list of names, so the
        second publish of a DAG raises instead of refusing or passing."""
        src = (ROOT / "procedure" / "dag.py").read_text()
        sys.path.insert(0, str(ROOT / "procedure"))
        import verify
        uses = "V.sha(" in src
        print("dag.py calls V.sha:", uses, " verify.sha exists:", hasattr(verify, "sha"))
        self.assertFalse(uses and not hasattr(verify, "sha"), "dag.py calls a function note 115 removed")

    def test_new_rebless_in_the_same_second(self):
        """R5: a kernel file changed since BASE needs its kernel.json entry to differ from BASE's. With no
        digest the entry is {because, class, blessed}, and `blessed` is a time to the second, so a bless
        with BASE's reason in the same second as BASE's bless leaves the entry equal and verify refuses.
        test_pipeline's test_kernel_edit_needs_a_new_decision does this when it runs in under a second."""
        fails = 0
        for _ in range(10):
            r = subprocess.run([sys.executable, "-m", "pytest", "-q", str(ROOT / "procedure" / "tests" / "test_pipeline.py"),
                                "-k", "test_kernel_edit_needs_a_new_decision"], capture_output=True, text=True, cwd=ROOT)
            fails += r.returncode != 0
        print("failed runs of 10:", fails)
        self.assertEqual(fails, 0)


if __name__ == "__main__":
    unittest.main(defaultTest=[f"Probe.{n}" for n in dir(Probe) if n.startswith(("test_control", "test_new", "test_note114"))]
                  + ["Inventory.test_new_dag_publish_digest", "Inventory.test_new_rebless_in_the_same_second"],
                  verbosity=2)
