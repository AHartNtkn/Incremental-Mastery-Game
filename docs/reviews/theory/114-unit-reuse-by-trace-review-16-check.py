"""Theory review 16 of note 114 (round 8, reader B): probes of procedure/resume.py.

Copies procedure/resume.py into a scratch repository (so its ROOT is the scratch tree), runs one toy
unit through resume.compute and resume.kept with PIPELINE_INPUTS_DIGEST set, makes one change at a
time, and reports whether the unit was kept and whether the kept record equals what a fresh compute
gives now. A kept record that differs from a fresh compute is a stale unit. Writes nothing in the repo.

    python3 docs/reviews/theory/114-unit-reuse-by-trace-review-16-check.py
"""
import json, os, pathlib, shutil, subprocess, sys, tempfile

REPO = pathlib.Path(__file__).resolve().parents[3]

LIB = '''import json, pathlib
HERE = pathlib.Path(__file__).parent
TABLE = json.loads((HERE / "table.json").read_text())   # read while the module is imported
if True:
    class Box:                                           # a class under a compound statement
        def val(self):
            return 1
def spare():
    return 0
def data():
    import pkgutil
    return pkgutil.get_data("pkg", "d.json").decode().strip()
def own_source():
    import pkgutil
    return pkgutil.get_data("pkg", "__init__.py").decode().strip()
def loader_source():
    import importlib.util
    return importlib.util.find_spec("pkg").loader.get_source("pkg").strip()
def where():
    import importlib.util, os
    return os.path.basename(os.path.dirname(importlib.util.find_spec("mod").origin))
def imported():
    import os, mod2
    return os.path.basename(os.path.dirname(mod2.__file__))
def asserted():
    try:
        assert False
    except AssertionError:
        return "asserts on"
    return "asserts off"
'''

TOOL = '''import sys, pathlib, os, multiprocessing as mp
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "procedure"))
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "first"))
import resume, lib
def w(i):
    return lib.spare() + i
def unit(i):
    out = {"table": lib.TABLE, "box": lib.Box().val(), "rel": open("data.txt").read().strip(),
           "mode": os.environ.get("PIPELINE_MODE"),
           "real": os.path.basename(os.path.realpath(pathlib.Path(__file__).parent / "ln")),
           "islink": os.path.islink(pathlib.Path(__file__).parent / "ln2"),
           "pkgdata": lib.data(), "opt": lib.asserted(), "src": lib.own_source(), "getsrc": lib.loader_source(), "where": lib.where(), "imp": lib.imported(),
           "custom": getattr(__import__("builtins"), "SITE_MARK", None)}
    if os.environ.get("USE_SPAWN"):
        with mp.get_context("spawn").Pool(1) as p:
            out["spawn"] = p.map(w, [i])[0]
    return out
if __name__ == "__main__":
    o = pathlib.Path(__file__).parent / "out.json"
    if resume.kept(o, unit, 0):
        print("KEPT")
    else:
        resume.compute(o, unit, 0)
        print("COMPUTED")
'''


def setup(root):
    (root / "procedure").mkdir(parents=True)
    shutil.copy(REPO / "procedure" / "resume.py", root / "procedure")
    t = root / "t"
    t.mkdir()
    (t / "lib.py").write_text(LIB)
    (t / "tool.py").write_text(TOOL)
    (t / "table.json").write_text('{"a": 1}\n')
    (t / "data.txt").write_text("rel-A\n")
    (t / "pkg").mkdir()
    (t / "pkg" / "__init__.py").write_text("# v1\n")
    (t / "pkg" / "d.json").write_text("one\n")
    (t / "mod.py").write_text("X = 1\n")
    (t / "a.txt").write_text("a\n")
    (t / "b.txt").write_text("b\n")
    os.symlink("a.txt", t / "ln")
    (t / "ln2").write_text("plain\n")
    (t / "mod2.py").write_text("X = 1\n")
    (root / "first").mkdir()
    (root / "other").mkdir()
    (root / "other" / "data.txt").write_text("rel-B\n")
    return t


def run(t, cwd=None, **env):
    e = {**os.environ, "PIPELINE_INPUTS_DIGEST": "probe", **env}
    e.pop("PIPELINE_INPUTS_STATS", None)
    e["HOME"] = str(t.parent / "home")      # the user site directory lives under it
    r = subprocess.run([sys.executable, str(t / "tool.py")], cwd=cwd or t, env=e, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    return r.stdout.split()[-1]


def record(t):
    rec = json.loads((t / "out.json").read_text())
    rec.pop("unit_trace", None)
    return rec


def probe(name, change, cwd=None, prep=None, **env):
    with tempfile.TemporaryDirectory() as d:
        t = setup(pathlib.Path(d))
        if prep:
            prep(t)
        base_env = {k: v for k, v in env.items() if k == "USE_SPAWN"}
        assert run(t, **base_env) == "COMPUTED"
        second = run(t, **base_env)     # a unit R2 writes untraced is never kept: sound by recomputing
        change(t)
        verdict = run(t, cwd=cwd and t.parent / cwd, **env)
        kept = record(t)
        (t / "out.json").unlink()
        run(t, cwd=cwd and t.parent / cwd, **env)
        fresh = record(t)
        stale = verdict == "KEPT" and kept != fresh
        print(f"{name:60} unchanged rerun: {second:9} after change: {verdict:9} {'STALE' if stale else 'sound'}"
              + (f"  kept={kept} fresh={fresh}" if stale else ""))


def edit(rel, old, new):
    def f(t):
        p = t / rel
        p.write_text(p.read_text().replace(old, new))
    return f


LISTER = '''import sys, pathlib, os
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "procedure"))
import resume
H = pathlib.Path(__file__).resolve().parent
def unit(i):
    kinds = sorted((e.name, e.is_file()) for e in os.scandir(H / "d"))   # followed kind of a listed link
    try:                                   # then the link's target changes kind while the unit runs
        os.remove(H / "x"); os.mkdir(H / "x")
    except OSError:
        os.rmdir(H / "x"); open(H / "x", "w").write("x")
    return {"kinds": kinds}
if __name__ == "__main__":
    o = H / "out" / "r.json"
    if resume.kept(o, unit, 0):
        print("KEPT")
    else:
        resume.compute(o, unit, 0)
        print("COMPUTED")
'''


def probe_target_during_run():
    """R8-1: a listed link's target changes kind during the run (outside the listed folder, so the
    folder's ctime does not move). The second run checks kept() only, so the unit does not run again."""
    with tempfile.TemporaryDirectory() as d:
        root = pathlib.Path(d)
        (root / "procedure").mkdir()
        shutil.copy(REPO / "procedure" / "resume.py", root / "procedure")
        t = root / "t"
        (t / "d").mkdir(parents=True)
        (t / "tool.py").write_text(LISTER)
        (t / "x").write_text("x")
        os.symlink("../x", t / "d" / "l")
        e = {**os.environ, "PIPELINE_INPUTS_DIGEST": "probe"}
        e.pop("PIPELINE_INPUTS_STATS", None)
        go = lambda: subprocess.run([sys.executable, str(t / "tool.py")], env=e, capture_output=True,
                                    text=True).stdout.split()[-1]
        first, second = go(), go()
        kept = json.loads((t / "out" / "r.json").read_text())["kinds"]
        fresh = sorted((x.name, x.is_file()) for x in os.scandir(t / "d"))
        stale = second == "KEPT" and kept != [list(x) for x in fresh]
        print(f"{'R8-1: a listed link target changes kind during the run':60} first: {first:9} next: {second:9} "
              f"{'STALE' if stale else 'sound'}  kept={kept} now={fresh}")


if __name__ == "__main__":
    probe_target_during_run()
    probe("control: a comment added to lib.py", edit("lib.py", "def spare", "# c\ndef spare"))
    probe("control: the same file read in the unit's body changes", edit("table.json", "1", "2"),
          prep=edit("tool.py", '"table": lib.TABLE', '"table": __import__("json").loads((lib.HERE / "table.json").read_text())'))
    probe("B1: a file read while lib is imported changes", edit("table.json", "1", "2"))
    probe("B2: a method of a class under `if True:` changes", edit("lib.py", "return 1", "return 2"))
    probe("B3: a function run only in a spawn-pool worker changes", edit("tool.py", "spare() + i", "spare() + i + 100"),
          USE_SPAWN="1")
    probe("B4a: the unit runs from another working directory", lambda t: None, cwd="other")
    probe("B4b: a PIPELINE_ variable the unit reads changes", lambda t: None, PIPELINE_MODE="z")
    probe("R2-1: interpreter configuration from the environment (PYTHONOPTIMIZE)", lambda t: None, PYTHONOPTIMIZE="1")
    probe("R2-2: package data read through pkgutil.get_data changes", edit("pkg/d.json", "one", "two"))

    def usercustomize(t):
        site = t.parent / "home" / ".local" / "lib" / f"python{sys.version_info[0]}.{sys.version_info[1]}" / "site-packages"
        site.mkdir(parents=True)
        (site / "usercustomize.py").write_text("import builtins\nbuiltins.SITE_MARK = 'customized'\n")
    probe("R3-1: a usercustomize module appears in the user site", usercustomize)
    probe("R3-2: a module's source read as data through get_data changes", edit("pkg/__init__.py", "# v1", "# v2"),
          prep=edit("tool.py", '"getsrc": lib.loader_source(), "where": lib.where(), "imp": lib.imported(),', ''))
    probe("R5-1: a module newly shadows one importlib.util.find_spec resolved", 
          lambda t: (t.parent / "first" / "mod.py").write_text("X = 2\n"))
    def first_absent(t):
        shutil.rmtree(t.parent / "first")
    def first_appears(t):
        (t.parent / "first").mkdir()
        (t.parent / "first" / "mod2.py").write_text("X = 2\n")
    probe("R6-1: a path entry absent at first appears holding an imported module", first_appears, prep=first_absent)
    def first_appears_find(t):
        (t.parent / "first").mkdir()
        (t.parent / "first" / "mod.py").write_text("X = 2\n")
    probe("R6-2: the same for importlib.util.find_spec", first_appears_find, prep=first_absent)
    def retarget(t):
        (t / "ln").unlink()
        os.symlink("b.txt", t / "ln")
    probe("R7-1: a symbolic link resolved by realpath is retargeted", retarget)
    def to_link(t):
        (t / "ln2").unlink()
        os.symlink("a.txt", t / "ln2")
    probe("R7-2: a plain file tested by islink becomes a link", to_link)
    probe("R4-1: a module's source read through its loader's get_source changes", edit("pkg/__init__.py", "# v1", "# v2"),
          prep=edit("tool.py", '"src": lib.own_source(),', ''))
