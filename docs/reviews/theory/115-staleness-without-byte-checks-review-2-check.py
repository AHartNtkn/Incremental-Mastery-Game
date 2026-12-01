"""Theory review 2 of note 115 (round 1, reader B): probes of procedure/resume.py under note 115 R2, R3.

Copies procedure/resume.py and procedure/verify.py into a scratch git repository (so ROOT is the scratch
tree), commits, runs one toy unit through resume.compute and resume.kept with PIPELINE_BASE set to that
commit, makes one change, and reports whether the unit was kept and whether the kept record equals what a
fresh compute gives now. A kept record that differs from a fresh compute is a stale unit. Writes nothing
in the repo.

    python3 docs/reviews/theory/115-staleness-without-byte-checks-review-2-check.py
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


def probe(name, unit_src, between, before=lambda r, s: None):
    with tempfile.TemporaryDirectory() as d, tempfile.TemporaryDirectory() as site:
        root, site = pathlib.Path(d), pathlib.Path(site)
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
        for q in (p / "__init__.py", p, info / "METADATA", info):
            os.utime(q, (EPOCH, EPOCH))          # as the installer leaves every file here: the wheel's time
    return f


if __name__ == "__main__":
    probe("control: a file the unit reads is edited", READ, edit)
    probe("control: a comment added to the tool", READ,
          lambda r, s: (r / "t" / "tool.py").write_text((r / "t" / "tool.py").read_text() + "# c\n"))
    probe("S1: the read file is edited under --skip-worktree", READ, flagged("--skip-worktree"))
    probe("S2: the read file is edited under --assume-unchanged", READ, flagged("--assume-unchanged"))
    probe("S3: an installed package is upgraded, same size, installer's time",
          "def unit(i):\n    import vpkg\n    return {'v': vpkg.VERSION}\n", vpkg("2.1.1"), before=vpkg("2.1.0"))
