"""Theory review 3 of note 115 (round 2, reader A).

    python3 docs/reviews/theory/115-staleness-without-byte-checks-review-3-check.py

- Review 1's probes, rerun at round 2: an outside file rewritten with its mtime set back (B1), and a hole
  found by lseek in a committed file (note 114 review 25 B1). The DAG publish (B2) and the one-second
  blessing (B3) are checked by reading the code and running test_pipeline.py.
- New: a module in the interpreter's library folder that is not the interpreter's (as this image's
  sitecustomize.py is), held by sys.version; and a kernel change committed where the hooks are not
  installed, after which `verify.py` is asked.
- A measurement of R8 over the ledgers' records made before note 115 (`r8_measure`, printed, not a test).

Each probe asserts the sound outcome.
"""
import hashlib, json, os, pathlib, subprocess, sys, tempfile, unittest

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "procedure" / "tests"))
import test_pipeline as T  # noqa: E402

STDLIB = pathlib.Path(os.__file__).resolve().parent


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

    def test_r1_b1_outside_file_rewritten_with_its_mtime_set_back(self):
        d = pathlib.Path(tempfile.mkdtemp())
        p = d / "table.txt"
        p.write_text("a")
        st = os.stat(p)
        t = self.setup_unit("X = 0\n", f"{{'v': open({str(p)!r}).read()}}")

        def change():
            p.write_text("b")
            os.utime(p, ns=(st.st_atime_ns, st.st_mtime_ns))
        self.sound_after(t, change, '"b"', commit=False)

    def test_r1_note114_hole_in_a_committed_file(self):
        p = self.base / "tools" / "data.bin"
        with open(p, "wb") as f:
            f.write(b"a" * 4096)
            f.seek(1 << 20)
            f.write(b"b")
        t = self.setup_unit("import os\nX = 0\ndef get():\n    fd = os.open('tools/data.bin', os.O_RDONLY)\n"
                            "    return os.lseek(fd, 0, os.SEEK_HOLE)\n", "{'v': lib.get()}")
        self.sound_after(t, lambda: p.write_bytes(p.read_bytes()), '"v": 1048577', commit=False)

    def test_new_module_added_to_the_library_folder(self):
        """R2: "a file of the interpreter's installation (its executable, libpython, the standard library)"
        is held by sys.version. resume.outside decides that by folder: any file under the stdlib folder
        outside a -packages folder. This image's sitecustomize.py lies there and says "Added by the sandbox
        image's build; not part of python-build-standalone's Python", and every unit runs it. Here a module
        is put in that folder, a unit imports it, and the module is changed (as an image rebuild would
        change sitecustomize.py) with the interpreter unchanged."""
        m = STDLIB / "zz_note115_review3_probe.py"
        if not os.access(STDLIB, os.W_OK):
            self.skipTest("the library folder is not writable here")
        try:
            m.write_text("VALUE = 1\n")
            t = self.setup_unit("import zz_note115_review3_probe as P\nX = 0\n", "{'v': lib.P.VALUE}")
            tr = json.loads((self.base / "traces" / "out" / "0.json").read_text()) if t else {}
            print("held as:", tr.get("outside", {}).get(str(m)))
            self.sound_after(t, lambda: m.write_text("VALUE = 2\n"), '"v": 2', commit=False)
        finally:
            m.unlink(missing_ok=True)
            subprocess.run(["find", str(STDLIB / "__pycache__"), "-name", "zz_note115_review3_probe*", "-delete"])

    def test_new_unlicensed_kernel_change_committed_without_hooks(self):
        """R7: a kernel change is licensed by its commit, checked by the commit-msg and push hooks. A clone
        where no procedure tool has run has no hooks (core.hooksPath unset), and git commits and pushes
        there without them. Before round 2, the blessing in kernel.json differed from the file, so every
        later `verify.py`, in any clone, reported it until it was blessed. Asked now: is the unlicensed
        change in HEAD reported by anything?"""
        subprocess.run(["git", "config", "--unset", "core.hooksPath"], cwd=self.t)
        p = self.t / "procedure" / "pipeline.py"
        p.write_text(p.read_text() + "\nWEAKENED = True\n")
        self.git_commit()                                     # no hook ran: nothing checked the licence
        r = self.verify()
        print("verify after an unlicensed kernel commit:", r.returncode, r.stdout.strip().splitlines()[-1:])
        self.assertNotEqual(r.returncode, 0, "an unlicensed kernel change in HEAD is reported by nothing")


def r8_measure():
    """For each ledger record made before note 115 (it has input digests and no base): the commit R8 reads
    it at (`verify.before(ran)`), how many of its recorded inputs that commit holds differently from what
    the run recorded, the stage's state now, and how many inputs are now as the run read them."""
    sys.path.insert(0, str(ROOT / "procedure"))
    import verify as V

    def blob(c, p):
        r = subprocess.run(["git", "cat-file", "blob", f"{c}:{p}"], capture_output=True, cwd=ROOT)
        return r.stdout if r.returncode == 0 else None
    for subj, f in [("grade4", "content/grade4/procedure/ledger.json"),
                    ("euclid-book1", "content/euclid-book1/procedure/ledger.json"), ("game", "game/ledger.json")]:
        led = json.loads((ROOT / f).read_text())
        for st in V.pipeline(subj, ROOT)[1]["stages"]:
            rec = led["stages"].get(st["id"])
            if rec is None or "base" in rec:
                continue
            b = V.before(rec.get("ran"), ROOT)
            ins = rec.get("inputs", {})
            at_b = sum(1 for p, h in ins.items() if (lambda d: d is None or hashlib.sha256(d).hexdigest() != h)(blob(b, p)))
            now = sum(1 for p, h in ins.items()
                      if not (ROOT / p).is_file() or hashlib.sha256((ROOT / p).read_bytes()).hexdigest() != h)
            state = V.stage_state(subj, st, led, ROOT)[0]
            print(f"{subj}/{st['id']}: ran {rec.get('ran')}, R8 base {b[:10] if b else None}, inputs {len(ins)}, "
                  f"differing at that base {at_b}, differing now {now}, state {state}")


if __name__ == "__main__":
    r8_measure()
    unittest.main(defaultTest=[f"Probe.{n}" for n in dir(Probe) if n.startswith(("test_r1", "test_new"))], verbosity=2)
