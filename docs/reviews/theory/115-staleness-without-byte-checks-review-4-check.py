"""Theory review 4 of note 115 (round 2, reader B): probes of procedure/resume.py under note 115 R2, R3.

Copies procedure/resume.py and procedure/verify.py into a scratch git repository (so ROOT is the scratch
tree), commits, runs one toy unit through resume.compute and resume.kept with PIPELINE_BASE set to that
commit, makes one change, and reports whether the unit was kept and whether the kept record equals what a
fresh compute gives now. A kept record that differs from a fresh compute is a stale unit. Writes nothing
in the repo.

    python3 docs/reviews/theory/115-staleness-without-byte-checks-review-4-check.py
"""
import json, os, pathlib, shutil, subprocess, sys, tempfile, time

REPO = pathlib.Path(__file__).resolve().parents[3]
EPOCH = 315619200          # 1980-01-02 00:00:00 UTC: the time every installed file in this container carries

HEAD = """import sys, pathlib, os
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "procedure"))
sys.path.insert(0, os.environ["PROBE_SITE"])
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


def git(root, *a):
    subprocess.run(["git", *a], cwd=root, check=True, capture_output=True)


def probe(name, unit_src, between, before=lambda r, s: None, site_name=None):
    with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as sd:
        root = pathlib.Path(d)
        site = pathlib.Path(sd) / (site_name or 'site')
        site.mkdir()
        (root / "procedure").mkdir()
        for f in ("resume.py", "verify.py"):
            shutil.copy(REPO / "procedure" / f, root / "procedure")
        t = root / "t"
        t.mkdir()
        (root / "home").mkdir()
        (t / "tool.py").write_text(HEAD + unit_src + TAIL)
        (t / "data.txt").write_text("alpha\n")
        (root / ".gitignore").write_text("t/out/\nt/../traces/\ntraces/\nhome/\n")
        before(root, site)
        git(root, "init", "-q")
        git(root, "-c", "user.name=p", "-c", "user.email=p@p", "add", "-A")
        git(root, "-c", "user.name=p", "-c", "user.email=p@p", "commit", "-qm", "probe")
        b = subprocess.run(["git", "rev-parse", "HEAD"], cwd=root, capture_output=True, text=True).stdout.strip()
        e = {**os.environ, "PIPELINE_BASE": b, "PYTHONDONTWRITEBYTECODE": "1", "HOME": str(root / "home"),
             "PROBE_SITE": str(site)}
        for k in ("PIPELINE_INPUTS_DIGEST", "PIPELINE_INPUTS_STATS"):
            e.pop(k, None)
        go = lambda: time.sleep(0.2) or subprocess.run([sys.executable, str(t / "tool.py")], env=e, cwd=root,
                                                       capture_output=True, text=True).stdout.split()[-1]
        first = go()
        again = go()
        between(root, site)
        second = go()
        kept = json.loads((t / "out" / "r.json").read_text())
        (t / "out" / "r.json").unlink()
        go()
        fresh = json.loads((t / "out" / "r.json").read_text())
        stale = second == "KEPT" and kept != fresh
        print(f"{name:58} first: {first:8} rerun: {again:8} after: {second:8} "
              f"{'STALE' if stale else 'sound'}  kept={kept} fresh={fresh}")


READ = "def unit(i):\n    return {'data': (H / 'data.txt').read_text().strip()}\n"


def edit(root, site):
    (root / "t" / "data.txt").write_text("omega\n")


def flagged(flag):
    def f(root, site):
        git(root, "update-index", flag, "t/data.txt")
        edit(root, site)
    return f


def vpkg(version):
    def f(root, site):
        p = site / "vpkg"
        for old in site.glob("vpkg-*.dist-info"):
            shutil.rmtree(old)
        p.mkdir(exist_ok=True)
        (p / "__init__.py").write_text(f'VERSION = "{version}"\n')
        info = site / f"vpkg-{version}.dist-info"
        info.mkdir()
        (info / "METADATA").write_text(f"Name: vpkg\nVersion: {version}\n")
        (info / "RECORD").write_text(f"vpkg/__init__.py,,\nvpkg-{version}.dist-info/METADATA,,\n")
        for q in (p / "__init__.py", p, info / "METADATA", info / "RECORD", info):
            os.utime(q, (EPOCH, EPOCH))          # as the installer leaves every file here: the wheel's time
    return f


def ns_dist(name, mod, version, text):
    """A distribution `name` that installs ns/<mod>.py into the shared namespace folder ns."""
    def f(root, site):
        for old in site.glob(f"{name}-*.dist-info"):
            shutil.rmtree(old)
        (site / "ns").mkdir(exist_ok=True)
        (site / "ns" / f"{mod}.py").write_text(text)
        info = site / f"{name}-{version}.dist-info"
        info.mkdir()
        (info / "RECORD").write_text(f"ns/{mod}.py,,\n{name}-{version}.dist-info/RECORD,,\n")
        for q in (site / "ns" / f"{mod}.py", site / "ns", info / "RECORD", info):
            os.utime(q, (EPOCH, EPOCH))
    return f


def keeps_first(first, second):
    """A version for `second`'s upgrade after which a listing of the folder still names `first`'s dist-info
    before `second`'s. On ext4 the listing is in hash order of the names, so whether an upgrade changes which
    distribution _owner picks depends on the version string; this tries versions in a throwaway folder of
    the same file system."""
    for k in range(1, 100):
        v = f"1.{k}"
        with tempfile.TemporaryDirectory() as d:
            for n in (f"{first}-1.0.dist-info", f"{second}-{v}.dist-info"):
                os.mkdir(os.path.join(d, n))
            names = [e for e in os.listdir(d) if e.endswith(".dist-info")]
            if names[0].startswith(first):
                return v
    return None


def probe_namespace():
    """R2-1: two distributions share the namespace folder ns. resume._owner maps a top-level folder to the
    first distribution whose RECORD the listing of the site folder reaches (setdefault), so a file of the
    other one is held by the first one's version. The unit reads ns/<the other one's module>, which is
    upgraded (same size, the installer's time) to a version after which the first stays first."""
    with tempfile.TemporaryDirectory() as d:
        for n in ("nsa-1.0.dist-info", "nsb-1.0.dist-info"):
            os.mkdir(os.path.join(d, n))
        first = [e for e in os.listdir(d) if e.endswith(".dist-info")][0].split("-")[0]
    second = "nsb" if first == "nsa" else "nsa"
    v = keeps_first(first, second)
    def before(root, site):
        ns_dist(first, "m_" + first, "1.0", "X = 0\n")(root, site)
        ns_dist(second, "m_" + second, "1.0", 'V = "1.0"\n')(root, site)
    def between(root, site):
        ns_dist(second, "m_" + second, v, f'V = "{v}"\n')(root, site)
    probe(f"R2-1: {second} upgrades to {v} beside {first} in a shared namespace folder",
          f"def unit(i):\n    from ns import m_{second}\n    return {{'v': m_{second}.V}}\n", between, before=before,
          site_name="site-packages")


def probe_sitecustomize():
    """R2-2: the interpreter's folder holds a sitecustomize.py the image added after the build (its own
    docstring says so); R2 holds it by sys.version. The unit reads a name it defines; the file changes
    while sys.version stays. The file is restored, with its times, afterwards."""
    import sitecustomize as sc
    p = pathlib.Path(sc.__file__)
    old, st = p.read_bytes(), p.stat()
    try:
        probe("R2-2: the image's sitecustomize.py changes, sys.version stays",
              "def unit(i):\n    import sitecustomize\n    return {'mark': getattr(sitecustomize, 'PROBE_MARK', None)}\n",
              lambda r, s: p.write_bytes(old + b"\nPROBE_MARK = 1\n"))
    finally:
        p.write_bytes(old)
        os.utime(p, ns=(st.st_atime_ns, st.st_mtime_ns))


def probe_old_record():
    """R2-3: note 115 R8 reads a record made before note 115 at `before(ran)`, the commit HEAD's history held
    at the recorded time. A run that read an input not yet committed then (7 of the 11 such records in the
    repository did, for 279 inputs) is judged at a commit that does not hold what it read. When the input is
    later reverted to that commit's version, verify.changed finds no change, so the record is current
    although the run read another version."""
    sys.path.insert(0, str(REPO / "procedure"))
    import verify as V
    with tempfile.TemporaryDirectory() as d:
        root = pathlib.Path(d)
        env = dict(os.environ, GIT_AUTHOR_DATE="2026-01-01T00:00:00Z", GIT_COMMITTER_DATE="2026-01-01T00:00:00Z")
        run = lambda *a, **k: subprocess.run(["git", "-c", "user.name=p", "-c", "user.email=p@p", *a], cwd=root,
                                             check=True, capture_output=True, env=k.get("env", os.environ))
        run("init", "-q")
        (root / "x.txt").write_text("v0\n")
        run("add", "-A")
        run("commit", "-qm", "v0", env=env)
        (root / "x.txt").write_text("v1\n")            # the stage runs now, reading v1 before it is committed
        ran = "2026-01-02T00:00:00Z"
        run("commit", "-qam", "v1", env=dict(env, GIT_AUTHOR_DATE="2026-01-03T00:00:00Z", GIT_COMMITTER_DATE="2026-01-03T00:00:00Z"))
        run("revert", "--no-edit", "HEAD", env=dict(env, GIT_AUTHOR_DATE="2026-01-04T00:00:00Z", GIT_COMMITTER_DATE="2026-01-04T00:00:00Z"))
        b = V.before(ran, root)
        ch = V.changed(b, {"x.txt": None}, root)
        print(f"{'R2-3: an old record whose run read an uncommitted input, later reverted':58} "
              f"read v1, now {(root / 'x.txt').read_text().strip()}, changed() = {ch}  "
              f"{'STALE (judged current)' if not ch else 'sound'}")


if __name__ == "__main__":
    probe_old_record()
    probe_namespace()
    probe_sitecustomize()
    probe("control: a file the unit reads is edited", READ, edit)
    probe("control: a comment added to the tool", READ,
          lambda r, s: (r / "t" / "tool.py").write_text((r / "t" / "tool.py").read_text() + "# c\n"))
    probe("S1: the read file is edited under --skip-worktree", READ, flagged("--skip-worktree"))
    probe("S2: the read file is edited under --assume-unchanged", READ, flagged("--assume-unchanged"))
    probe("S3: an installed package is upgraded, same size, installer's time",
          "def unit(i):\n    import vpkg\n    return {'v': vpkg.VERSION}\n", vpkg("2.1.1"), before=vpkg("2.1.0"),
          site_name="site-packages")
