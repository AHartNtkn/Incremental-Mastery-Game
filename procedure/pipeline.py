#!/usr/bin/env python3
"""The one write path for derived artefacts (note 66 §3): run procedure P's stages in order, record
what each read and wrote, and show where the work stands.

    python3 procedure/pipeline.py status [subject]           # the order of work, each step's state, what to do next
    python3 procedure/pipeline.py run <subject> <stage>|all  # run the stage (and any stale stage before it)
    python3 procedure/pipeline.py adopt <subject> <stage>    # record outputs already stored, if a clean rebuild reproduces them
    python3 procedure/pipeline.py review <subject> <review> --verdict pass|fail --file <review file>
    python3 procedure/pipeline.py bless <path> --because '<decisions.md heading or file>'   [--remove]

A stage is declared in content/<subject>/procedure/pipeline.json: its commands, the files it reads and
the files it alone writes. `run` executes the commands from the subject's procedure folder in the
declared order, refuses a run that wrote anything outside the stage's outputs, and records the hash
of every input and output in ledger.json. Outputs are never edited by hand (the edit guard refuses
it); a stored output that differs from its stage's last run is reported by procedure/verify.py.

What this tool decides is only the bookkeeping. What each stage computes is the subject's tools and
procedure/construct.py; whether a stage's result is right is the reviews and check.py.
"""
import argparse, datetime, json, pathlib, subprocess, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import verify as V  # noqa: E402  (one implementation of what a stage owns and how it is hashed)

ROOT = V.ROOT


def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def write_json(p, obj):
    p.write_text(json.dumps(obj, indent=1, ensure_ascii=False, sort_keys=True) + "\n")


def ledger_path(subject):
    return ROOT / "content" / subject / "procedure" / "ledger.json"


def snapshot(base):
    return {V.rel(p): V.sha(p) for p in base.rglob("*") if p.is_file() and "__pycache__" not in p.parts}


# ---------------------------------------------------------------- status: the lever frame

def status(subject):
    base, spec = V.pipeline(subject)
    led = V.ledger(subject)
    print(f"{subject}: order of work (note 15 §7.16; CLAUDE.md 'Order of work for a subject')")
    nxt = None
    for i, st in enumerate(spec["stages"], 1):
        state, files = V.stage_state(subject, st, led)
        mark = {"current": "✓", "stale": "✱", "hand-edited": "✗", "not run": "○", "no tool": "·"}[state]
        print(f" {mark} {i}. {st['id']:14} {state:12} {st.get('governs', '')}")
        own = V.owner_of_stage(subject, st["id"])
        if own is not None:
            print(f"      tool {own['id']} ({own['status']}): builder {own.get('builder') or 'unassigned'}; "
                  f"reviewer {own.get('reviewer') or 'unassigned'}")
        if files and state in ("stale", "hand-edited"):
            print(f"      {', '.join(files[:4])}{' …' if len(files) > 4 else ''}")
        if state == "no tool" and st.get("note"):
            print(f"      {st['note']}")
        if nxt is None and state in ("stale", "hand-edited", "not run"):
            nxt = st
    for rv in spec.get("reviews", []):
        print(f"   review {rv['id']:14} {V.review_state(subject, rv, led)}   ({rv.get('governs', '')})")
    if nxt:
        print(f"next: python3 procedure/pipeline.py run {subject} {nxt['id']}   (read first: {nxt.get('governs', '')})")
    else:
        print("next: every stage with a tool is current; see the reviews above and the stages without a tool")


# ---------------------------------------------------------------- run

def run(subject, target, force=False):
    base, spec = V.pipeline(subject)
    ids = [s["id"] for s in spec["stages"]]
    if target != "all" and target not in ids:
        sys.exit(f"{subject} has no stage {target}; stages: {ids}")
    led = V.ledger(subject)
    upto = ids.index(target) if target != "all" else len(ids) - 1
    for st in spec["stages"][:upto + 1]:
        if not st.get("run"):
            if st["id"] == target:
                sys.exit(f"{subject}/{st['id']}: no tool makes this stage yet. {st.get('note', '')}")
            continue
        state, files = V.stage_state(subject, st, led)
        if state == "current" and not (force and st["id"] == target):
            continue
        if state == "hand-edited":
            print(f"{subject}/{st['id']}: overwriting outputs that differ from its last run: {files[:5]}")
        before = snapshot(base)
        print(f"{subject}/{st['id']}: running {' ; '.join(' '.join(c) for c in st['run'])}", flush=True)
        for cmd in st["run"]:
            r = subprocess.run(cmd, cwd=base)
            if r.returncode != 0:
                sys.exit(f"{subject}/{st['id']}: {' '.join(cmd)} exited {r.returncode}; the ledger is unchanged")
        after = snapshot(base)
        changed = sorted(p for p in set(before) | set(after) if before.get(p) != after.get(p))
        stray = [p for p in changed if not V.owns(base, st, p)]
        if stray:
            sys.exit(f"{subject}/{st['id']}: the tools wrote files the stage does not own: {stray[:8]}. "
                     f"Declare them as outputs in pipeline.json (a kernel change) or fix the tool; the ledger is unchanged")
        outs = V.expand(base, st["outputs"])
        if not outs and not st.get("gate"):
            sys.exit(f"{subject}/{st['id']}: the stage wrote no outputs; the ledger is unchanged")
        led["stages"][st["id"]] = {"ran": now(), "commands": st["run"],
                                  "inputs": V.hashes(V.expand(base, st["inputs"])), "outputs": V.hashes(outs)}
        write_json(ledger_path(subject), led)
        print(f"{subject}/{st['id']}: recorded {len(outs)} outputs ({len(changed)} changed)")


def adopt(subject, target):
    """Record already-stored outputs only when a clean rebuild of HEAD's working tree reproduces them."""
    base, spec = V.pipeline(subject)
    st = next((s for s in spec["stages"] if s["id"] == target), None)
    if st is None or not st.get("run"):
        sys.exit(f"{subject}/{target}: no such stage with a tool")
    led = V.ledger(subject)
    for prev in spec["stages"]:
        if prev["id"] == target:
            break
        if prev.get("run") and V.stage_state(subject, prev, led)[0] != "current":
            sys.exit(f"{subject}/{target}: adopt {prev['id']} first (stages are recorded in order)")
    diff = V.reproduce(subject, target).get(target)
    if diff is None:
        sys.exit(f"{subject}/{target}: not reproducible by declaration; run it instead")
    if diff:
        sys.exit(f"{subject}/{target}: a clean rebuild differs in {len(diff)} file(s), e.g. {diff[:5]}; "
                 f"the stored outputs are not what the tools make. Run the stage instead")
    led["stages"][target] = {"ran": now(), "adopted": True, "commands": st["run"],
                             "inputs": V.hashes(V.expand(base, st["inputs"])),
                             "outputs": V.hashes(V.expand(base, st["outputs"]))}
    write_json(ledger_path(subject), led)
    print(f"{subject}/{target}: reproduced byte for byte in a clean export; recorded")


def review(subject, rid, verdict, file):
    base, spec = V.pipeline(subject)
    rv = next((r for r in spec.get("reviews", []) if r["id"] == rid), None)
    if rv is None:
        sys.exit(f"{subject} declares no review {rid}")
    if not (ROOT / file).is_file():
        sys.exit(f"{file}: the review must be a file in the repository")
    led = V.ledger(subject)
    stages = {s["id"]: s for s in spec["stages"]}
    for s in rv["of"]:
        state = V.stage_state(subject, stages[s], led)[0]
        if state not in ("current", "no tool"):
            sys.exit(f"{subject}/{s} is {state}: a verdict binds to outputs the pipeline made; run it first")
    outs = sorted({p for s in rv["of"] for p in V.expand(base, stages[s]["outputs"])})
    led.setdefault("reviews", {})[rid] = {"verdict": verdict, "file": file, "recorded": now(), "outputs": V.hashes(outs)}
    write_json(ledger_path(subject), led)
    print(f"{subject}/{rid}: {verdict} recorded against {len(outs)} outputs")


def bless(path, because, remove=False):
    k = V.kernel()
    p = V.rel(ROOT / path)
    if remove:
        k["files"].pop(p, None)
    else:
        cls = next((c for c, fs in V.kernel_files(k).items() if p in fs), None)
        if cls is None:
            sys.exit(f"{p} is not a kernel file (procedure/kernel.json 'classes')")
        if not V.resolves(because):
            sys.exit(f"'{because}' is neither a '## ' heading of docs/decisions.md nor a file in the repository")
        if cls == "procedure" and because in V.headings(V.git("show", "HEAD:docs/decisions.md")):
            sys.exit(f"{p} is procedure: changing it changes what counts as correct, so it needs a decisions.md "
                     f"entry added in this commit that names the rule it implements (CLAUDE.md rule 12). "
                     f"'{because}' is already in HEAD")
        k["files"][p] = {"sha256": V.sha(ROOT / p), "because": because, "class": cls, "blessed": now()}
    write_json(ROOT / V.KERNEL, k)
    print(f"{p}: {'removed from' if remove else 'blessed in'} the kernel")


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("status"); a.add_argument("subject", nargs="?")
    a = sub.add_parser("run"); a.add_argument("subject"); a.add_argument("stage"); a.add_argument("--force", action="store_true")
    a = sub.add_parser("adopt"); a.add_argument("subject"); a.add_argument("stage")
    a = sub.add_parser("review"); a.add_argument("subject"); a.add_argument("review")
    a.add_argument("--verdict", choices=["pass", "fail"], required=True); a.add_argument("--file", required=True)
    a = sub.add_parser("bless"); a.add_argument("path"); a.add_argument("--because", default="")
    a.add_argument("--remove", action="store_true")
    o = ap.parse_args(argv)
    if o.cmd == "status":
        for s in ([o.subject] if o.subject else V.subjects()):
            status(s)
    elif o.cmd == "run":
        run(o.subject, o.stage, o.force)
    elif o.cmd == "adopt":
        adopt(o.subject, o.stage)
    elif o.cmd == "review":
        review(o.subject, o.review, o.verdict, o.file)
    elif o.cmd == "bless":
        if not o.remove and not o.because:
            sys.exit("--because '<decisions.md heading or file>' is required")
        bless(o.path, o.because, o.remove)


if __name__ == "__main__":
    main(sys.argv[1:])
