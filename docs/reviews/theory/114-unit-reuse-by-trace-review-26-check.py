"""Theory review 26 of note 114 (round 13, reader B): probes of procedure/resume.py.

Copies procedure/resume.py into a scratch repository (so its ROOT is the scratch tree), runs one toy
unit through resume.compute and resume.kept with PIPELINE_INPUTS_DIGEST set, makes one change at a
time, and reports whether the unit was kept and whether the kept record equals what a fresh compute
gives now. A kept record that differs from a fresh compute is a stale unit. Writes nothing in the repo.

    python3 docs/reviews/theory/114-unit-reuse-by-trace-review-26-check.py
"""
import json, os, pathlib, shutil, subprocess, sys, tempfile, time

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
    (root / "home").mkdir()                 # an existing HOME: site reads no socket
    (root / "other").mkdir()
    (root / "other" / "data.txt").write_text("rel-B\n")
    return t


def run(t, cwd=None, **env):
    time.sleep(0.2)                         # files made just now would fall inside the 50 ms margin
    e = {**os.environ, "PIPELINE_INPUTS_DIGEST": "probe", "PYTHONDONTWRITEBYTECODE": "1", **env}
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
        e = {**os.environ, "PIPELINE_INPUTS_DIGEST": "probe", "PYTHONDONTWRITEBYTECODE": "1"}
        e.pop("PIPELINE_INPUTS_STATS", None)
        go = lambda: time.sleep(0.2) or subprocess.run([sys.executable, str(t / "tool.py")], env=e, capture_output=True,
                                    text=True).stdout.split()[-1]
        first, second = go(), go()
        kept = json.loads((t / "out" / "r.json").read_text())["kinds"]
        fresh = sorted((x.name, x.is_file()) for x in os.scandir(t / "d"))
        stale = second == "KEPT" and kept != [list(x) for x in fresh]
        print(f"{'R8-1: a listed link target changes kind during the run':60} first: {first:9} next: {second:9} "
              f"{'STALE' if stale else 'sound'}  kept={kept} now={fresh}")


def small(tool_src, before, between):
    """One unit in a scratch tree: run, change, check kept() only, then compare with a fresh compute."""
    with tempfile.TemporaryDirectory() as d:
        root = pathlib.Path(d)
        (root / "procedure").mkdir()
        shutil.copy(REPO / "procedure" / "resume.py", root / "procedure")
        t = root / "t"
        t.mkdir()
        (root / "home").mkdir()
        (t / "tool.py").write_text(tool_src)
        e = {**os.environ, "PIPELINE_INPUTS_DIGEST": "probe", "PYTHONDONTWRITEBYTECODE": "1", "HOME": str(root / "home")}
        e.pop("PIPELINE_INPUTS_STATS", None)
        go = lambda: time.sleep(0.2) or subprocess.run([sys.executable, str(t / "tool.py")], env=e, capture_output=True,
                                    text=True).stdout.split()[-1]
        before(t)
        first = go()
        between(t)
        second = go()
        kept = json.loads((t / "out" / "r.json").read_text())
        (t / "out" / "r.json").unlink()
        go()
        fresh = json.loads((t / "out" / "r.json").read_text())
        return first, second, kept, fresh


HEAD = """import sys, pathlib, os
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "procedure"))
import resume
H = pathlib.Path(__file__).resolve().parent
"""
TAIL = """
if __name__ == "__main__":
    o = H / "out" / "r.json"
    if resume.kept(o, unit, 0):
        print("KEPT")
    else:
        resume.compute(o, unit, 0)
        print("COMPUTED")
"""


def report(name, got):
    first, second, kept, fresh = got
    stale = second == "KEPT" and kept != fresh
    print(f"{name:60} first: {first:9} next: {second:9} {'STALE' if stale else 'sound'}  kept={kept} fresh={fresh}")


def probe_other_process():
    """R10-1: the unit reads another process's /proc entry (here a sleep's oom_score_adj)."""
    p = subprocess.Popen(["sleep", "300"])
    try:
        adj = pathlib.Path(f"/proc/{p.pid}/oom_score_adj")
        src = HEAD + f"def unit(i):\n    return {{'adj': open('{adj}').read().strip()}}\n" + TAIL
        report("R10-1: another process's /proc entry changes",
               small(src, lambda t: adj.write_text("0"), lambda t: adj.write_text("500")))
    finally:
        p.kill()


def probe_write_outcome():
    """R10-2: the unit branches on a write call's outcome (mkdir: created, or found existing)."""
    src = HEAD + ("def unit(i):\n    try:\n        os.mkdir(H / 'flag')\n        return {'first': True}\n"
                  "    except FileExistsError:\n        return {'first': False}\n") + TAIL
    report("R10-2: a folder a mkdir found existing is removed",
           small(src, lambda t: (t / "flag").mkdir(), lambda t: (t / "flag").rmdir()))


def probe_append_position():
    """R11-1: the unit opens an existing file for appending and returns its position (its size); the file
    is not read, so its content is not hashed, and the open is recorded as writable only."""
    src = HEAD + "def unit(i):\n    with open(H / 'log', 'a') as f:\n        return {'size': f.tell()}\n" + TAIL
    report("R11-1: a file opened for appending grows",
           small(src, lambda t: (t / "log").write_text("abc"), lambda t: (t / "log").write_text("abcdefghij")))


def probe_stdin():
    """R10-3 (a stated residual, H2): the unit reads its inherited standard input."""
    src = HEAD + "def unit(i):\n    return {'stdin': sys.stdin.readline().strip()}\n" + TAIL
    with tempfile.TemporaryDirectory() as d:
        root = pathlib.Path(d)
        (root / "procedure").mkdir()
        shutil.copy(REPO / "procedure" / "resume.py", root / "procedure")
        t = root / "t"
        t.mkdir()
        (root / "home").mkdir()
        (t / "tool.py").write_text(src)
        e = {**os.environ, "PIPELINE_INPUTS_DIGEST": "probe", "PYTHONDONTWRITEBYTECODE": "1", "HOME": str(root / "home")}
        e.pop("PIPELINE_INPUTS_STATS", None)
        go = lambda s: time.sleep(0.2) or subprocess.run([sys.executable, str(t / "tool.py")], env=e, input=s, capture_output=True,
                                      text=True).stdout.split()[-1]
        first, second = go("AAA\n"), go("BBB\n")
        kept = json.loads((t / "out" / "r.json").read_text())
        print(f"{'R10-3 (residual H2): a different standard input':60} first: {first:9} next: {second:9} "
              f"{'STALE' if second == 'KEPT' and kept['stdin'] != 'BBB' else 'sound'}  kept={kept}")


def probe_lock():
    """R12-1: the unit opens a file it reads (in files, hashed) and asks through its descriptor whether
    another process holds a lock on it (flock with LOCK_NB). The answer is not a function of the file's
    content and moves no ctime."""
    src = HEAD + ("import fcntl\ndef unit(i):\n    with open(H / 'lockf') as f:\n        try:\n"
                  "            fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)\n            return {'free': True}\n"
                  "        except BlockingIOError:\n            return {'free': False}\n") + TAIL
    holder = []
    def before(t):
        (t / "lockf").write_text("x")
        holder.append(subprocess.Popen([sys.executable, "-c", "import fcntl, sys, time\n"
            "f = open(sys.argv[1])\nfcntl.flock(f, fcntl.LOCK_EX)\nprint('held', flush=True)\ntime.sleep(300)",
            str(t / "lockf")], stdout=subprocess.PIPE, text=True))
        holder[0].stdout.readline()
    def between(t):
        holder[0].kill()
        holder[0].wait()
    try:
        report("R12-1: another process releases a lock the unit tested", small(src, before, between))
    finally:
        for h in holder:
            h.kill()


def probe_fstatvfs():
    """R12-2: the unit opens a file it reads and asks through its descriptor how many inodes its file
    system has free (fstatfs). The answer is not a function of the file's content and moves no ctime."""
    src = HEAD + ("def unit(i):\n    with open(H / 'data') as f:\n        return {'ffree': os.fstatvfs(f.fileno()).f_ffree}\n") + TAIL
    def between(t):
        (t / "junk").mkdir()
        for k in range(50):
            (t / "junk" / str(k)).write_text("")
    report("R12-2: free inodes of the file's file system change", small(src, lambda t: (t / "data").write_text("x"), between))


def probe_truncated_concurrent():
    """R12-3: the unit opens a file write-only with truncation (left out of files: its descriptor is said
    to answer only the unit's own writes) and reads its size through fstat. Another process writes to the
    file while the unit runs. Nothing brackets the file, so the record holds the other writer's size."""
    src = HEAD + ("import time\ndef unit(i):\n    with open(H / 'out.txt', 'w') as f:\n        t = time.time()\n"
                  "        while os.fstat(f.fileno()).st_size == 0 and time.time() - t < 3:\n            time.sleep(0.01)\n"
                  "        return {'size': os.fstat(f.fileno()).st_size}\n") + TAIL
    import threading
    stop = threading.Event()
    def writer(p):
        while not stop.is_set():
            try:
                if p.exists() and p.stat().st_size == 0:
                    with open(p, "a") as g:
                        g.write("written")
                    return
            except OSError:
                pass
            time.sleep(0.005)
    def before(t):
        (t / "out.txt").write_text("old content")
        threading.Thread(target=writer, args=(t / "out.txt",), daemon=True).start()
    try:
        report("R12-3: another process writes a truncated file during the run", small(src, before, lambda t: stop.set()))
    finally:
        stop.set()


def small_cmd(tool_src, prefixes):
    """One unit run three times (compute, then kept(), then a fresh compute after the record is removed),
    each under its own command prefix, so that state outside the file system can differ between runs."""
    with tempfile.TemporaryDirectory() as d:
        root = pathlib.Path(d)
        (root / "procedure").mkdir()
        shutil.copy(REPO / "procedure" / "resume.py", root / "procedure")
        t = root / "t"
        t.mkdir()
        (root / "home").mkdir()
        (t / "tool.py").write_text(tool_src)
        e = {**os.environ, "PIPELINE_INPUTS_DIGEST": "probe", "PYTHONDONTWRITEBYTECODE": "1", "HOME": str(root / "home")}
        e.pop("PIPELINE_INPUTS_STATS", None)
        go = lambda pre: time.sleep(0.2) or subprocess.run([*pre, sys.executable, str(t / "tool.py")], env=e,
                                                           capture_output=True, text=True).stdout.split()[-1]
        first = go(prefixes[0])
        second = go(prefixes[1])
        kept = json.loads((t / "out" / "r.json").read_text())
        (t / "out" / "r.json").unlink()
        go(prefixes[1])
        fresh = json.loads((t / "out" / "r.json").read_text())
        return first, second, kept, fresh


def probe_uname():
    """R13-1: the unit returns the host name (uname). uname is in none of the traced classes, so the
    tracer does not show it, and no rule of the model allows or refuses it."""
    src = HEAD + "def unit(i):\n    return {'node': os.uname().nodename}\n" + TAIL
    host = lambda n: ["unshare", "-u", "sh", "-c", f'hostname {n} && exec "$0" "$@"']
    report("R13-1: the host name changes (uname)", small_cmd(src, [host("probe-a"), host("probe-b")]))


def probe_sysinfo():
    """R13-2: the unit returns the number of free memory pages (glibc asks sysinfo). sysinfo is in none
    of the traced classes. Between runs another process holds 512 MB."""
    src = HEAD + "def unit(i):\n    return {'avphys': os.sysconf('SC_AVPHYS_PAGES') // 16384}\n" + TAIL
    hog = []
    def between(t):
        hog.append(subprocess.Popen([sys.executable, "-c", "import time\nb = bytearray(512 << 20)\n"
                                     "print('held', flush=True)\ntime.sleep(300)"], stdout=subprocess.PIPE, text=True))
        hog[0].stdout.readline()
    try:
        report("R13-2: free memory changes (sysinfo)", small(src, lambda t: None, between))
    finally:
        for h in hog:
            h.kill()


if __name__ == "__main__":
    probe_uname()
    probe_sysinfo()
    probe_lock()
    probe_fstatvfs()
    probe_truncated_concurrent()
    probe_other_process()
    probe_write_outcome()
    probe_append_position()
    probe_stdin()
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
        site.mkdir(parents=True, exist_ok=True)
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
