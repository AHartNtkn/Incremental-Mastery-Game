#!/usr/bin/env python3
"""Run a pipeline's stages: a plain runner, like a Makefile.

    python3 procedure/pipeline.py status [subject]           # the stages in order, and the next one with a tool
    python3 procedure/pipeline.py run <subject> <stage>|all  # run that stage's commands (or every stage in order)
    python3 procedure/pipeline.py preview <subject> <family> [--out DIR]   # render one family's items for a look

Pipelines: every content/<subject>/procedure/pipeline.json, and each folder named in
procedure/pipelines.json. A stage declares "run" (a list of commands, run from the pipeline's folder in
order), optionally "stdout" (one command; its stdout is written to that file), "requires" (programs
it needs) and "note". Nothing is recorded: git says what changed. Rerun a stage when its inputs
changed; that is the whole of staleness (decision 2026-12-01 "Process has to earn its place").
"""
import argparse, json, os, pathlib, shutil, subprocess, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent


def registry():
    p = ROOT / "procedure" / "pipelines.json"
    return json.loads(p.read_text())["pipelines"] if p.exists() else {}


def subjects():
    subj = {p.parent.parent.name for p in (ROOT / "content").glob("*/procedure/pipeline.json")}
    return sorted(subj | set(registry()))


def pipeline(subject):
    reg = registry()
    base = ROOT / reg[subject] if subject in reg else ROOT / "content" / subject / "procedure"
    f = base / "pipeline.json"
    if not f.is_file():
        sys.exit(f"no pipeline {subject}; pipelines: {subjects()}")
    return base, json.loads(f.read_text())


def status(subject):
    _, spec = pipeline(subject)
    print(f"{subject}:")
    for st in spec["stages"]:
        mark = "·" if not st.get("run") else " "
        print(f"  {mark} {st['id']}" + (f"  ({st['note']})" if not st.get("run") and st.get("note") else ""))
    print("  (· = no tool yet)")


def run_stage(subject, base, st):
    if not st.get("run"):
        print(f"{subject}/{st['id']}: no tool yet, skipped. {st.get('note', '')}")
        return
    need = [t for t in st.get("requires", []) if shutil.which(t) is None]
    if need:
        sys.exit(f"{subject}/{st['id']}: needs {', '.join(need)}, which is not installed here")
    out = base / st["stdout"] if st.get("stdout") else None
    print(f"{subject}/{st['id']}: running {' ; '.join(' '.join(c) for c in st['run'])}", flush=True)
    for cmd in st["run"]:
        r = subprocess.run(cmd, cwd=base, stdout=subprocess.PIPE if out else None, text=True,
                           env=dict(os.environ, PIPELINE_STAGE=st["id"]))
        if r.returncode != 0:
            sys.exit(f"{subject}/{st['id']}: {' '.join(cmd)} exited {r.returncode}")
        if out is not None:
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(r.stdout)


def run(subject, target):
    base, spec = pipeline(subject)
    ids = [s["id"] for s in spec["stages"]]
    if target != "all" and target not in ids:
        sys.exit(f"{subject} has no stage {target}; stages: {ids}")
    for st in spec["stages"]:
        if target == "all" or st["id"] == target:
            run_stage(subject, base, st)


def preview(subject, family, out=None):
    """Run the subject's "preview" commands ('{family}' and '{out}' substituted) and list the images."""
    base, spec = pipeline(subject)
    pv = spec.get("preview")
    if not pv or not pv.get("run"):
        sys.exit(f"{subject} declares no preview in pipeline.json")
    dest = pathlib.Path(out).resolve() if out else pathlib.Path(tempfile.mkdtemp(prefix=f"preview-{subject}-"))
    dest.mkdir(parents=True, exist_ok=True)
    for cmd in pv["run"]:
        cmd = [c.replace("{family}", family).replace("{out}", str(dest)) for c in cmd]
        r = subprocess.run(cmd, cwd=base, env=dict(os.environ, PIPELINE_PREVIEW=family))
        if r.returncode != 0:
            sys.exit(f"{subject} preview {family}: {' '.join(cmd)} exited {r.returncode}")
    got = sorted(p for p in dest.rglob("*") if p.suffix.lower() in (".png", ".jpg", ".jpeg", ".svg", ".webp"))
    for p in got:
        print(p)
    print(f"{len(got)} image(s) of {subject}/{family} at {dest}")


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("status"); a.add_argument("subject", nargs="?")
    a = sub.add_parser("run"); a.add_argument("subject"); a.add_argument("stage")
    a = sub.add_parser("preview"); a.add_argument("subject"); a.add_argument("family")
    a.add_argument("--out", help="folder for the images (default: a new temporary folder)")
    o = ap.parse_args(argv)
    if o.cmd == "status":
        for s in ([o.subject] if o.subject else subjects()):
            status(s)
    elif o.cmd == "run":
        run(o.subject, o.stage)
    elif o.cmd == "preview":
        preview(o.subject, o.family, o.out)


if __name__ == "__main__":
    main(sys.argv[1:])
