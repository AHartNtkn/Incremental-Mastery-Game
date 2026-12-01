"""Theory review 17 of note 114 (round 9, reader A): the probes of round 1's review 1 B1 and B2 against
round 3's resume.py, review 3's B1 probe (now `test_r2_b1_...`), and one new probe: a file the interpreter
runs at start-up (site's usercustomize.py, and likewise a .pth file or sitecustomize.py) before any step.

    python3 docs/reviews/theory/114-unit-reuse-by-trace-review-17-check.py

Each probe makes a change and asserts the sound outcome. They reuse the scratch repository of
procedure/tests/test_pipeline.py. In each, lib.py starts with `X = 0`, so no def spans line 1.
"""
import json, pathlib, subprocess, sys, unittest

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "procedure" / "tests"))
import test_pipeline as T  # noqa: E402


class Probe(T.PipelineTest):
    def setup_unit(self, lib, body, files=None):
        (self.base / "tools" / "lib.py").write_text(lib)
        for name, text in (files or {}).items():
            (self.base / "tools" / name).write_text(text)
        (self.base / "tools" / "make.py").write_text(
            "import os, pathlib, sys\nsys.path.insert(0, '../../../procedure')\nimport resume, lib\n"
            "def unit(i):\n"
            "    with open('computed.log', 'a') as f: f.write(f'{i}\\n')\n"
            f"    return {body}\n"
            "if __name__ == '__main__':\n"
            "    out = pathlib.Path('out/0.json')\n"
            "    if not resume.kept(out, unit, 0):\n        resume.compute(out, unit, 0)\n")
        spec = json.loads((self.base / "pipeline.json").read_text())
        spec["stages"][0]["inputs"] = ["src.txt", "tools/*.py", "tools/*.json"]
        spec["stages"][0]["outputs"] = ["out/*.json", "traces/out/*.json"]
        (self.base / "pipeline.json").write_text(json.dumps(spec))
        self.run_traced()
        self.assertEqual(self.computed(), ["0"])
        self.assertTrue((self.base / "traces" / "out" / "0.json").exists(), "no trace written")

    def trace(self):
        return json.loads((self.base / "traces" / "out" / "0.json").read_text())

    def test_r1_b1a_docstring_of_a_function_that_never_ran(self):
        self.setup_unit('X = 0\ndef g():\n    """old"""\n    return 0\n', "{'d': lib.g.__doc__}")
        self.assertTrue(self.trace()["docs"])
        self.edit("tools/lib.py", '"""old"""', '"""new"""')
        self.run_traced()
        self.assertEqual(self.computed(), ["0"], "kept with a stale docstring")

    def test_r1_b1b_generator_created_never_iterated(self):
        self.setup_unit("X = 0\ndef g():\n    yield 1\n", "{'t': type(lib.g()).__name__}")
        self.edit("tools/lib.py", "    yield 1\n", "    return 1\n")
        self.run_traced()
        self.assertEqual(self.computed(), ["0"], "kept with t='generator'")

    def test_r1_b2_unchanged_result_keeps_the_record_bytes(self):
        self.setup_unit("X = 0\ndef g():\n    return 1\n", "{'v': lib.g()}")
        before = (self.base / "out" / "0.json").read_bytes()
        self.edit("tools/lib.py", "    return 1\n", "    y = 1\n    return y\n")
        self.run_traced()
        self.assertEqual(self.computed(), ["0"])                    # g ran: recomputed
        self.assertEqual((self.base / "out" / "0.json").read_bytes(), before)   # same bytes for readers

    def test_r2_b1_data_read_through_the_import_loader(self):
        """pkgutil.get_data reads a data file through the loader's get_data, whose caller is importlib."""
        self.setup_unit("import pkgutil\nX = 0\n",
                        "{'t': lib.pkgutil.get_data('lib', 'table.json').decode()}", {"table.json": '{"a": 1}'})
        print("files traced:", sorted(self.trace()["files"]))
        (self.base / "tools" / "table.json").write_text('{"a": 2}')
        self.run_traced()
        self.assertEqual(self.computed(), ["0"], "kept with the old table")

    def test_r3_b1_startup_file_run_by_site(self):
        """HOME is fixed; the user site directory's usercustomize.py, which site runs at start-up before the
        watch starts, changes. Nothing in the start-up environment changes."""
        import os, tempfile
        home = tempfile.mkdtemp()
        site = pathlib.Path(home) / ".local" / "lib" / f"python{sys.version_info[0]}.{sys.version_info[1]}" / "site-packages"
        site.mkdir(parents=True)
        (site / "usercustomize.py").write_text("import builtins\nbuiltins.MAGIC = 1\n")
        os.environ["HOME"] = home
        try:
            self.setup_unit("import builtins\nX = 0\n", "{'m': lib.builtins.MAGIC}")
            self.assertEqual(json.loads((self.base / "out" / "0.json").read_text())["m"], 1)
            (site / "usercustomize.py").write_text("import builtins\nbuiltins.MAGIC = 2\n")
            self.run_traced()
            self.assertEqual(self.computed(), ["0"], "kept with MAGIC 1 though start-up now sets 2")
        finally:
            del os.environ["HOME"]

    def test_r4_b1_sitecustomize_in_the_stdlib_directory_is_traced(self):
        """site.main() now runs under the watch and imports sitecustomize. Where that module is not part of
        the Python distribution but lies in its library directory (this image's
        /usr/local/lib/python3.13/sitecustomize.py, added by the image's build), resume.stdlib() counts it
        as the standard library, which the Python version stands for, so its content is not in the trace.
        This probe does not edit the system file: it asserts the trace holds its content (files or code)."""
        try:
            import sitecustomize
        except ImportError:
            self.skipTest("no sitecustomize on this interpreter")
        self.setup_unit("X = 0\n", "{'v': 1}")
        tr = self.trace()
        print("imports:", {k: v for k, v in tr["imports"].items() if k == "sitecustomize"})
        hashed = [p for p in [*tr["files"], *tr["code"]] if p.endswith("sitecustomize.py")]
        self.assertTrue(hashed, f"{sitecustomize.__file__} ran under the watch; the trace holds its import's path "
                                "but not its content (files or code)")

    def test_r5_b1_find_spec_through_importlib_util(self):
        """importlib.util binds _find_spec at its own import (`from ._bootstrap import _find_spec`), before
        the watch replaces _bootstrap._find_spec, so util.find_spec's resolutions are not recorded. The
        listing of `first` that would show a new file was made inside `import lib`'s recorded resolution,
        and is dropped as the finder's."""
        (self.base / "first").mkdir()
        (self.base / "tools" / "other.py").write_text("V = 'tools'\n")
        self.setup_unit("import importlib.util\nX = 0\n", "{'o': lib.importlib.util.find_spec('other').origin.rsplit('/', 2)[-2]}")
        (self.base / "tools" / "make.py").write_text((self.base / "tools" / "make.py").read_text().replace(
            "import resume, lib\n", "sys.path.insert(0, os.path.abspath('first'))\nimport resume, lib\n"))
        self.run_traced()
        self.assertEqual(self.computed(), ["0"])                       # make.py changed
        self.assertEqual(json.loads((self.base / "out" / "0.json").read_text())["o"], "tools")
        (self.base / "first" / "other.py").write_text("V = 'first'\n")
        self.run_traced()
        kept = self.computed() == []
        (self.base / "traces" / "out" / "0.json").unlink()            # a fresh computation, for comparison
        self.run_traced()
        self.computed()
        self.assertEqual(json.loads((self.base / "out" / "0.json").read_text())["o"], "first")
        self.assertFalse(kept, "kept with origin in tools/ though a fresh run finds first/other.py")

    def test_r6_b1_symlink_unchanged_is_kept(self):
        """E1: the unit resolves a symbolic link (Path.resolve, which lstats it) and reads the file it names.
        The trace records the lstat's kind ('other'); holds compares it with kind(), which follows the link
        ('file'). So the unit is never kept, even with nothing changed. (Retargeting the link does
        recompute, but only for that reason: the target a readlink returned is not a traced read.)"""
        import os
        (self.base / "tools" / "a.json").write_text('"a"')
        (self.base / "tools" / "b.json").write_text('"b"')
        os.symlink("a.json", self.base / "tools" / "data.json")
        self.setup_unit("import pathlib\nX = 0\n",
                        "{'v': lib.pathlib.Path('tools/data.json').resolve().read_text()}")
        self.run_traced()
        unchanged = self.computed()
        tr = self.trace()
        print("stats:", {k: v for k, v in tr["stats"].items() if "data" in k or k.endswith("tools")})
        os.unlink(self.base / "tools" / "data.json")
        os.symlink("b.json", self.base / "tools" / "data.json")
        self.run_traced()
        self.assertEqual(self.computed(), ["0"])
        self.assertEqual(unchanged, [], "recomputed with nothing changed: the link's recorded kind never holds")
        self.assertEqual(json.loads((self.base / "out" / "0.json").read_text())["v"], '"b"')

    def test_r7_walk_into_a_folder_that_becomes_a_link(self):
        """os.walk (followlinks=False) descends into an entry only when DirEntry.is_symlink() is false. The
        listing records (name, is_dir) per entry, and is_dir follows links. So a folder replaced by a link to
        an equal folder leaves both listings as recorded, while a fresh walk no longer descends."""
        import os, shutil
        top = self.base / "tools" / "tree"
        (top / "d").mkdir(parents=True)
        (top / "d" / "x.txt").write_text("x")
        self.setup_unit("import os\nX = 0\n",
                        "{'w': sorted(os.path.relpath(os.path.join(r, f), 'tools/tree') for r, _, fs in lib.os.walk('tools/tree') for f in fs)}")
        self.assertEqual(json.loads((self.base / "out" / "0.json").read_text())["w"], ["d/x.txt"])
        shutil.copytree(top / "d", self.base / "tools" / "d2")
        shutil.rmtree(top / "d")
        os.symlink(self.base / "tools" / "d2", top / "d")
        self.run_traced()
        kept = self.computed() == []
        (self.base / "traces" / "out" / "0.json").unlink()            # a fresh computation, for comparison
        self.run_traced()
        self.computed()
        self.assertEqual(json.loads((self.base / "out" / "0.json").read_text())["w"], [])
        self.assertFalse(kept, "kept with ['d/x.txt'] though a fresh walk no longer descends into the link")

    def listing_probe(self, expr, change, before, after):
        import os
        d = self.base / "tools" / "data"
        (d / "sub").mkdir(parents=True)
        (d / "sub" / "x.txt").write_text("x")
        (d / "g.txt").write_text("g")
        self.setup_unit("import os\nX = 0\n", expr)
        self.assertEqual(json.loads((self.base / "out" / "0.json").read_text())["v"], before)
        self.run_traced()
        self.assertEqual(self.computed(), [], "recomputed with nothing changed")
        change(d)
        self.run_traced()
        kept = self.computed() == []
        (self.base / "traces" / "out" / "0.json").unlink()
        self.run_traced()
        self.computed()
        self.assertEqual(json.loads((self.base / "out" / "0.json").read_text())["v"], after)
        self.assertFalse(kept, f"kept with {before!r} though a fresh run gives {after!r}")

    def test_r8_is_file_after_file_becomes_broken_link(self):
        import os
        def change(d):
            os.unlink(d / "g.txt")
            os.symlink(d / "missing", d / "g.txt")
        self.listing_probe("{'v': sorted(e.name for e in lib.os.scandir('tools/data') if e.is_file())}",
                           change, ["g.txt"], [])

    def test_r8_is_symlink_after_folder_becomes_link(self):
        import os, shutil
        def change(d):
            shutil.copytree(d / "sub", self.base / "tools" / "sub2")
            shutil.rmtree(d / "sub")
            os.symlink(self.base / "tools" / "sub2", d / "sub")
        self.listing_probe("{'v': sorted(e.name for e in lib.os.scandir('tools/data') if e.is_symlink())}",
                           change, [], ["sub"])

    def test_r8_is_dir_nofollow_after_folder_becomes_link(self):
        import os, shutil
        def change(d):
            shutil.copytree(d / "sub", self.base / "tools" / "sub2")
            shutil.rmtree(d / "sub")
            os.symlink(self.base / "tools" / "sub2", d / "sub")
        self.listing_probe("{'v': sorted(e.name for e in lib.os.scandir('tools/data') if e.is_dir(follow_symlinks=False))}",
                           change, ["sub"], [])

    def test_new_helper_changed_during_the_run(self):
        """The helper's code (format) is hashed when the trace is written, after the run, and resume.py is
        not bracketed by a ctime. A helper edited while the unit runs is recorded as if it had made the
        trace; the edited helper then holds a trace the old one wrote (§5: never held). Here the unit
        itself edits the scratch repository's resume.py (a new top-level name, so its AST changes), standing
        in for another thread's edit; resume.py is not a declared input of the toy stage."""
        self.setup_unit("import pathlib\nX = 0\n",
                        "{'v': 1, 'w': lib.pathlib.Path('../../../procedure/resume.py').open('a').write('PROBE = 1\\n')}")
        # setup ran the unit once, which edited resume.py; reset and record a run that edits it
        (self.t / "procedure" / "resume.py").write_text(
            (self.t / "procedure" / "resume.py").read_text().replace("PROBE = 1\n", ""))
        (self.base / "traces" / "out" / "0.json").unlink(missing_ok=True)
        self.run_traced()                                     # the old helper runs; the unit edits it
        self.assertEqual(self.computed(), ["0"])
        self.assertTrue((self.base / "traces" / "out" / "0.json").exists(), "written untraced")
        # the next run uses the edited helper; the unit must not be kept on a trace the old helper wrote
        r = subprocess.run([sys.executable, "-c", "import sys; sys.path.insert(0, '../../../procedure'); "
                            "import resume, json; tr = json.load(open('traces/out/0.json')); "
                            "print(tr['format'] == resume._format())"], cwd=self.base, capture_output=True,
                           text=True, env={**__import__('os').environ, "PIPELINE_INPUTS_DIGEST": "x"})
        self.assertEqual(r.stdout.strip(), "False", "the trace names the edited helper's code, not the one that ran")


if __name__ == "__main__":
    unittest.main(defaultTest=[f"Probe.{n}" for n in dir(Probe) if n.startswith(("test_r1", "test_r2", "test_r3", "test_r4", "test_r5", "test_r6", "test_r7", "test_r8", "test_new"))],
                  verbosity=2)
