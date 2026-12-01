"""Theory review 1 of note 114 (round 1, reader A): the probes behind B1 to B3 and the §1 counts.

    python3 docs/reviews/theory/114-unit-reuse-by-trace-review-1-check.py          # the probes (unittest)
    python3 docs/reviews/theory/114-unit-reuse-by-trace-review-1-check.py count    # §1's rows from git

Each probe makes a change that alters the unit's record and asserts that the unit is recomputed. At
a08fc93c the first two FAIL: the unit is kept with a stale record. The probes reuse the scratch repository
of procedure/tests/test_pipeline.py. In each probe lib.py starts with `X = 0`, so that no def spans line 1:
the module's own start (line 1) is otherwise attributed to a def on that line (E2), which hides the defect.
"""
import json, pathlib, subprocess, sys, unittest

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "procedure" / "tests"))
import test_pipeline as T  # noqa: E402


class Probe(T.PipelineTest):
    def setup_unit(self, lib, body):
        (self.base / "tools" / "lib.py").write_text(lib)
        (self.base / "tools" / "make.py").write_text(
            "import os, pathlib, sys\nsys.path.insert(0, '../../../procedure')\nimport resume, lib\n"
            "def unit(i):\n"
            "    with open('computed.log', 'a') as f: f.write(f'{i}\\n')\n"
            f"    return {body}\n"
            "if __name__ == '__main__':\n"
            "    out = pathlib.Path('out/0.json')\n"
            "    if not resume.kept(out, unit, 0):\n        resume.compute(out, unit, 0)\n")
        spec = json.loads((self.base / "pipeline.json").read_text())
        spec["stages"][0]["inputs"] = ["src.txt", "tools/*.py"]
        spec["stages"][0]["outputs"] = ["out/*.json"]
        (self.base / "pipeline.json").write_text(json.dumps(spec))
        self.run_traced()
        self.assertEqual(self.computed(), ["0"])

    def rec(self):
        return json.loads((self.base / "out" / "0.json").read_text())

    def test_b1a_docstring_of_a_function_that_never_ran(self):
        """The unit reads g.__doc__ (the scan sets docs) but never calls g."""
        self.setup_unit('X = 0\ndef g():\n    """old"""\n    return 0\n', "{'d': lib.g.__doc__}")
        self.assertTrue(self.rec()["unit_trace"]["docs"])
        self.edit("tools/lib.py", '"""old"""', '"""new"""')
        self.run_traced()
        self.assertEqual(self.computed(), ["0"], "kept with d='old' though g.__doc__ is now 'new'")

    def test_b1b_generator_created_never_iterated(self):
        """g() is called; whether the call runs g's body or makes a generator depends on the body."""
        self.setup_unit("X = 0\ndef g():\n    yield 1\n", "{'t': type(lib.g()).__name__}")
        self.edit("tools/lib.py", "    yield 1\n", "    return 1\n")
        self.run_traced()
        self.assertEqual(self.computed(), ["0"], "kept with t='generator' though g() now returns an int")


def count():
    """Certificates and rank records changed between successive certify runs on main, stamp and run time
    set aside (note 114 §1, rows 1 to 3; the fourth row is the DAG thread's run, not on main)."""
    def tree(c, d):
        out = subprocess.run(["git", "ls-tree", c, d + "/"], capture_output=True, text=True, cwd=ROOT).stdout
        return {l.split("\t")[1].rsplit("/", 1)[1]: l.split()[2] for l in out.splitlines() if l}

    def load(sha):
        return json.loads(subprocess.run(["git", "cat-file", "-p", sha], capture_output=True, text=True, cwd=ROOT).stdout)

    drop = {"inputs_digest", "seconds", "unit_trace"}
    runs = ["939ff2c6", "9c702926", "0eade90e", "eaa1d06e"]
    for d in ("content/grade4/procedure/certificates", "content/grade4/procedure/ranks"):
        for a, b in zip(runs, runs[1:]):
            ta, tb = tree(a, d), tree(b, d)
            if not ta:
                print(d, b, "first run")
                continue
            ch = sum(1 for n in tb if n not in ta or (ta[n] != tb[n] and
                     {k: v for k, v in load(ta[n]).items() if k not in drop} !=
                     {k: v for k, v in load(tb[n]).items() if k not in drop}))
            print(d, b, f"{ch} of {len(tb)} changed")


if __name__ == "__main__":
    if sys.argv[1:] == ["count"]:
        count()
    else:
        unittest.main(defaultTest=["Probe.test_b1a_docstring_of_a_function_that_never_ran",
                                   "Probe.test_b1b_generator_created_never_iterated"], verbosity=2)
