"""Theory review 25 of note 114 (round 13, reader A): my probes of reviews 1 to 23 against round 13's
resume.py. Review 19's five probes are `test_r10_...`, review 21's two `test_r11_...` and review 23's two
`test_r12_...`. Each is sound when the unit is written untraced, or is kept unchanged and recomputed
after the change. The toy unit's run is logged by the main loop, outside the unit. One new probe: an
lseek for a hole (SEEK_HOLE), which answers the file's allocation, not its content.

    python3 docs/reviews/theory/114-unit-reuse-by-trace-review-25-check.py

Each probe makes a change and asserts the sound outcome. They reuse the scratch repository of
procedure/tests/test_pipeline.py. In each, lib.py starts with `X = 0`, so no def spans line 1.
"""
import json, pathlib, subprocess, sys, unittest

ROOT = pathlib.Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "procedure" / "tests"))
import test_pipeline as T  # noqa: E402


class Probe(T.PipelineTest):
    def setup_unit(self, lib, body, files=None, untraced_ok=False):
        (self.base / "tools" / "lib.py").write_text(lib)
        for name, text in (files or {}).items():
            (self.base / "tools" / name).write_text(text)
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
        self.run_traced()
        self.assertEqual(self.computed(), ["0"])
        if untraced_ok:
            return (self.base / "traces" / "out" / "0.json").exists()
        self.assertTrue((self.base / "traces" / "out" / "0.json").exists(), "no trace written")
        return True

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
        old = os.environ.get("HOME")
        os.environ["HOME"] = home
        try:
            self.setup_unit("import builtins\nX = 0\n", "{'m': lib.builtins.MAGIC}")
            self.assertEqual(json.loads((self.base / "out" / "0.json").read_text())["m"], 1)
            (site / "usercustomize.py").write_text("import builtins\nbuiltins.MAGIC = 2\n")
            self.run_traced()
            self.assertEqual(self.computed(), ["0"], "kept with MAGIC 1 though start-up now sets 2")
        finally:
            if old is None:
                del os.environ["HOME"]
            else:
                os.environ["HOME"] = old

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

    def test_r9_b1_helper_changed_during_the_run(self):
        """Review 17 B1: the unit edits the scratch repository's resume.py while it runs (standing in for
        another thread's edit). Sound: the unit is written untraced, or the next run, under the edited
        helper, recomputes it."""
        try:
            self.setup_unit("import pathlib\nX = 0\n",
                            "{'v': 1, 'w': lib.pathlib.Path('../../../procedure/resume.py').open('a').write('PROBE = 1\\n')}")
        except AssertionError:
            pass                                              # setup asserts a trace; untraced is the sound outcome
        self.computed()
        trace = self.base / "traces" / "out" / "0.json"
        print("written untraced:", not trace.exists())
        self.run_traced()                                     # the edited helper
        self.assertEqual(self.computed(), ["0"], "kept on a trace the old helper wrote")

    def sound_after(self, traced, change, fresh=None):
        """Untraced at the first run is sound. Traced, it must be kept with nothing changed, and after
        `change` it must be recomputed (to `fresh`, when given)."""
        print("traced:", traced)
        if traced:
            self.run_traced()
            self.assertEqual(self.computed(), [], "not kept with nothing changed")
        change()
        self.run_traced()
        self.assertEqual(self.computed(), ["0"], "kept after the change")
        if fresh is not None:
            self.assertIn(fresh, (self.base / "out" / "0.json").read_text())

    def test_r10_existence_answered_by_a_failed_mkdir(self):
        import os
        os.makedirs(self.base / "tools" / "sub")
        (self.base / "tools" / "sub" / "thing").write_text("")
        t = self.setup_unit("import os\nX = 0\ndef mk():\n    try:\n        os.mkdir('tools/sub/thing')\n        return 'made'\n"
                            "    except FileExistsError:\n        return 'exists'\n", "{'v': lib.mk()}", untraced_ok=True)
        self.computed()
        self.sound_after(t, lambda: (self.base / "tools" / "sub" / "thing").unlink(), "made")

    def test_r10_environment_read_through_proc_self_environ(self):
        t = self.setup_unit("X = 0\n", "{'v': [str(v) for v in open('/proc/self/environ', 'rb').read().split(b'\\0') if v.startswith(b'TOY_X=')]}",
                            untraced_ok=True)
        self.computed()
        print("traced:", t)
        self.run_traced(TOY_X="2")
        self.assertEqual(self.computed(), ["0"], "kept with TOY_X changed")
        self.assertIn("TOY_X=2", (self.base / "out" / "0.json").read_text())

    def test_r10_file_read_through_proc_self_root(self):
        t = self.setup_unit("X = 0\n", "{'v': open('/proc/self/root' + __import__('os').path.abspath('tools/data.txt')).read()}",
                            {"data.txt": "a"}, untraced_ok=True)
        self.computed()
        self.sound_after(t, lambda: (self.base / "tools" / "data.txt").write_text("b"), '"b"')

    def test_r10_file_read_through_proc_self_cwd(self):
        t = self.setup_unit("X = 0\n", "{'v': open('/proc/self/cwd/tools/data.txt').read()}", {"data.txt": "a"}, untraced_ok=True)
        self.computed()
        self.sound_after(t, lambda: (self.base / "tools" / "data.txt").write_text("b"), '"b"')

    def test_r10_other_process_state_through_proc_pid(self):
        t = self.setup_unit("import os\nX = 0\n",
                            "{'v': [str(v) for v in open(f'/proc/{lib.os.getppid()}/environ', 'rb').read().split(b'\\0') if v.startswith(b'TOY_X=')]}",
                            untraced_ok=True)
        self.computed()
        print("traced:", t)
        self.run_traced(TOY_X="2")
        self.assertEqual(self.computed(), ["0"], "kept with TOY_X changed")

    def test_r12_extended_attribute_through_a_descriptor(self):
        """os.getxattr on a descriptor is fgetxattr, a descriptor call the tracer does not show. The file
        is in *files* by content, but an extended attribute is not content: setting it moves the ctime,
        which brackets only the run. (getxattr by path is a traced call and makes the unit untraced.)"""
        import os
        (self.base / "tools" / "data.txt").write_text("a")
        os.setxattr(self.base / "tools" / "data.txt", "user.k", b"1")
        t = self.setup_unit("import os\nX = 0\ndef get():\n    fd = os.open('tools/data.txt', os.O_RDONLY)\n"
                            "    return os.getxattr(fd, 'user.k').decode()\n", "{'v': lib.get()}", untraced_ok=True)
        self.computed()
        self.sound_after(t, lambda: os.setxattr(self.base / "tools" / "data.txt", "user.k", b"2"), '"v": "2"')

    def test_r12_lock_through_a_descriptor(self):
        """flock on a descriptor answers whether another process holds a lock on the file: state outside
        the process, asked by an untraced descriptor call, and not a function of the file's content."""
        import os, subprocess as sp
        (self.base / "tools" / "data.txt").write_text("a")
        t = self.setup_unit("import fcntl\nX = 0\ndef get():\n    f = open('tools/data.txt')\n    try:\n"
                            "        fcntl.flock(f, fcntl.LOCK_SH | fcntl.LOCK_NB)\n        return 'free'\n"
                            "    except BlockingIOError:\n        return 'locked'\n", "{'v': lib.get()}", untraced_ok=True)
        self.computed()
        holder = []
        def change():
            p = sp.Popen([sys.executable, "-c", "import fcntl, sys, time; f = open(sys.argv[1]); "
                          "fcntl.flock(f, fcntl.LOCK_EX); print('held', flush=True); time.sleep(120)",
                          str(self.base / "tools" / "data.txt")], stdout=sp.PIPE, text=True)
            p.stdout.readline()
            holder.append(p)
        try:
            self.sound_after(t, change, "locked")
        finally:
            for p in holder:
                p.kill()

    def test_new_hole_found_by_lseek(self):
        """lseek(fd, 0, SEEK_HOLE) on a file in *files* returns where its first hole starts: where the file
        system has no blocks, which is not a function of the bytes. A sparse file and the same bytes
        written out have one content hash and different answers. H2 allows lseek on a file as answering
        "from the file's content and kind"."""
        import os
        p = self.base / "tools" / "data.bin"
        with open(p, "wb") as f:
            f.write(b"a" * 4096)
            f.seek(1 << 20)
            f.write(b"b")
        t = self.setup_unit("import os\nX = 0\ndef get():\n    fd = os.open('tools/data.bin', os.O_RDONLY)\n"
                            "    return os.lseek(fd, 0, os.SEEK_HOLE)\n", "{'v': lib.get()}", untraced_ok=True)
        self.computed()
        def change():
            data = p.read_bytes()
            p.write_bytes(data)                          # the same bytes, written out: no hole
        self.sound_after(t, change, '"v": 1048577')

    def test_r11_size_of_a_file_opened_for_appending(self):
        """A file opened only for writing is recorded under *writes* as writable, and not under *files*.
        But the descriptor answers more: Python's append mode seeks to the end (lseek), so tell() is the
        file's size, and fstat on the descriptor gives every field. Neither call is traced; the note's
        reason for skipping an fstat ("its open is recorded") holds only for opens for reading."""
        import os
        os.makedirs(self.base / "tools" / "sub")
        (self.base / "tools" / "sub" / "log").write_text("abc")
        t = self.setup_unit("X = 0\n", "{'v': open('tools/sub/log', 'a').tell()}", untraced_ok=True)
        self.computed()
        self.sound_after(t, lambda: (self.base / "tools" / "sub" / "log").write_text("abcdef"), '"v": 6')

    def test_r11_rename_destination(self):
        """os.replace(src, dst) of a file succeeds when dst is missing or a file, and fails (EISDIR) when
        dst is a folder. The unit renames a file it made onto tools/sub/final: round 11 adds the
        destination to the names the unit made and records nothing about what it was."""
        import os
        os.makedirs(self.base / "tools" / "sub")
        t = self.setup_unit("import os\nX = 0\ndef put():\n    open('tools/sub/tmp', 'x').write('v')\n    try:\n"
                            "        os.replace('tools/sub/tmp', 'tools/sub/final')\n        return 'ok'\n"
                            "    except OSError:\n        os.unlink('tools/sub/tmp')\n        return 'fail'\n",
                            "{'v': lib.put()}", untraced_ok=True)
        self.computed()
        def change():
            (self.base / "tools" / "sub" / "final").unlink()
            (self.base / "tools" / "sub" / "final").mkdir()
            (self.base / "tools" / "sub" / "final" / "x").write_text("")
        self.sound_after(t, change, "fail")


if __name__ == "__main__":
    unittest.main(defaultTest=[f"Probe.{n}" for n in dir(Probe) if n.startswith(("test_r1", "test_r2", "test_r3", "test_r4", "test_r5", "test_r6", "test_r7", "test_r8", "test_r9", "test_r10", "test_r11", "test_r12", "test_new"))],
                  verbosity=2)
