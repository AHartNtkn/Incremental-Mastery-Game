"""Reproduces the figures of theory review 20 of note 106 (round 10, reader B).

Run from the repository root: python3 docs/reviews/theory/106-real-box-certificates-review-20-check.py
It writes nothing. Item 4 runs Book I's solver at every declared parameter edge (about 1 minute on 4
cores); pass --quick to skip it.
"""
import json, multiprocessing as mp, pathlib, random, re, subprocess, sys

ROOT = pathlib.Path.cwd()
D10 = json.loads((ROOT / "docs/ask-drafts/real-box-certificates-10.json").read_text())
D9 = json.loads((ROOT / "docs/ask-drafts/real-box-certificates-9.json").read_text())
R = {i["name"]: i for i in D10["steps"]["A2"]["inputs"]}; R9 = {i["name"]: i for i in D9["steps"]["A2"]["inputs"]}
NOTE = (ROOT / "docs/theory/106-real-box-certificates-resolution.md").read_text()
BK = ROOT / "content/euclid-book1/procedure"

print("1. ask.py's A2 tests past the exit (the note's own script)")
print("  ", subprocess.run([sys.executable, "docs/theory/106-measurements/a2_past_exit.py"], capture_output=True, text=True).stdout.strip().replace("\n", "\n   "))
print("   rows:", len(R), "| added:", sorted(set(R) - set(R9)), "| removed:", sorted(set(R9) - set(R)))

print("2. The search: entries of decisions.md naming translate.py or bindings.py")
srcs = {i["source"] for i in R.values()}
hits = [s.splitlines()[0][3:] for s in re.split(r"\n(?=## )", (ROOT / "docs/decisions.md").read_text())
        if s.startswith("## 2") and ("translate.py" in s or "bindings.py" in s)]
print("   entries:", len(hits), "| rows:", sum(h in srcs for h in hits))
for h in hits:
    print("     ", "ROW " if h in srcs else "    ", h[:100])

print("3. Row edge_fixed's source")
r = subprocess.run([sys.executable, R["edge_fixed"]["source"], "--quick"], capture_output=True, text=True)
print("   source:", R["edge_fixed"]["source"], "| exit status at HEAD:", r.returncode, "|", (r.stderr.strip().splitlines() or [""])[-1][:100])
print("   §11.3 item 4 says the next round is method (a); round 10 was (a):",
      "under method (a) by note 103 R2's alternation" in NOTE, "Round 10 patches it (method (a))" in NOTE)
print("   row grade4_rank's kind:", R["grade4_rank"]["kind"], "| was:", R9["grade4_rank"]["kind"])

if "--quick" not in sys.argv:
    print("4. Every declared parameter edge, 40 draws each, with and without trace.pt's rounding")
    sys.path[:0] = [str(BK / "tools"), str(BK)]
    import sweep, solve  # noqa: E402

    def job(a):
        fid, k, end = a
        v = sweep.FAMS[fid]["params"][k]["range"][0 if end == "lo" else 1]
        orig, n, out, rnd = solve.pt, 0, 0, random.Random(f"{fid}{k}{end}")
        for _ in range(40):
            p = sweep.draw(fid, rnd); p[k] = v
            solve.pt = orig; x = sweep.run(fid, json.loads(json.dumps(p)))
            solve.pt = lambda name, X, Y: {"pt": name, "at": [X, Y]}; y = sweep.run(fid, json.loads(json.dumps(p)))
            solve.pt = orig
            n += x != "pass" and y == "pass"; out += x != "pass"
        return n, out

    jobs = [(f, k, e) for f, fam in sweep.FAMS.items() for k, s in fam["params"].items()
            if "range" in s and not sweep.COORD.fullmatch(k) and s["range"][1] - s["range"][0] < 360 for e in ("lo", "hi")]
    with mp.Pool(4) as pool:
        res = pool.map(job, jobs)
    print(f"   {len(jobs)} edges; refused with the rounding and passed without: {sum(1 for n, _ in res if n)}"
          f" | edges with some draw left out: {sum(1 for _, o in res if o)}")
