"""Theory review 18 of note 114 (round 9, reader B): how long after a unit's process starts does
resume.py take `started`, the time every after-the-run ctime bracket goes back to?

Runs a copy of procedure/resume.py, cut to print `started + margin` and exit at that line, as
compute launches it (python -S, a fresh PYTHONPYCACHEPREFIX), and reports launch -> started in ms.
Writes nothing in the repo.

    python3 docs/reviews/theory/114-unit-reuse-by-trace-review-18-check.py
"""
import os, pathlib, re, subprocess, sys, tempfile, time

REPO = pathlib.Path(__file__).resolve().parents[3]
src = (REPO / "procedure" / "resume.py").read_text()
line = re.search(r"^    started = time\.time_ns\(\) - (\d[\d_]*).*$", src, re.M)
margin = int(line.group(1).replace("_", ""))
cut = src.replace(line.group(0), f"    print(time.time_ns()); sys.exit(0)")
with tempfile.TemporaryDirectory() as d:
    p = pathlib.Path(d) / "resume_cut.py"
    p.write_text(cut)
    gaps = []
    for _ in range(8):
        with tempfile.TemporaryDirectory() as cache:
            a = time.time_ns()
            r = subprocess.run([sys.executable, "-S", str(p), "--unit", "/x"], capture_output=True, text=True,
                               env=dict(os.environ, PYTHONPYCACHEPREFIX=cache))
            gaps.append((int(r.stdout.split()[0]) - a) / 1e6)
print(f"margin {margin / 1e6:.0f} ms; launch -> started: " + ", ".join(f"{g:.0f}" for g in gaps) + " ms")
print(f"uncovered window before the bracket: {min(gaps) - margin / 1e6:.0f} to {max(gaps) - margin / 1e6:.0f} ms")
