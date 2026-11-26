#!/usr/bin/env python3
"""The edit guard (note 66 §3): a Claude Code PreToolUse hook, configured in .claude/settings.json.

Edit, Write, MultiEdit, NotebookEdit:
  - refuses any file that a subject's pipeline declares as a stage's output (bank traces, split,
    anchors, translation records, certificates, compiled items, the DAG): those are written only by
    `python3 procedure/pipeline.py run <subject> <stage>`; the message names the stage and its inputs,
    which are where a change belongs;
  - refuses procedure/kernel.json and any ledger.json (written only by procedure/pipeline.py);
  - refuses editing a research-ask draft (docs/ask-drafts/*.json: ask.py set) and creating a research ask (docs/theory/NN-open-problem-*.md): asks are made only by
    `python3 procedure/ask.py send <slug>` from a completed construction (docs/research-asks.md).
Bash `git commit ...`:
  - runs HEAD's procedure/verify.py --commit on the working tree (HEAD's copy, so an edit to the
    verifier is judged by the verifier before the edit) and refuses the commit on any error.

Anything else passes. The guard is in the kernel; it is a convenience that puts the refusal at the
moment of the wrong action, and procedure/verify.py finds whatever gets past it (a file written by a
shell command instead of an editor tool).
"""
import json, pathlib, re, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "procedure"))


def deny(msg):
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                                             "permissionDecisionReason": msg}}))
    sys.exit(0)


def guard_path(path, tool):
    import verify as V
    p = pathlib.Path(path)
    p = (p if p.is_absolute() else ROOT / p).resolve()
    try:
        r = p.relative_to(ROOT.resolve()).as_posix()
    except ValueError:
        return
    if r == V.KERNEL or r.endswith("procedure/ledger.json"):
        deny(f"{r} is written only by procedure/pipeline.py (run, adopt, review, bless). "
             f"To change a kernel file, edit it and run: python3 procedure/pipeline.py bless <file> --because '<decisions.md heading>'")
    if re.fullmatch(r"docs/ask-drafts/[^/]+\.json", r):
        deny(f"{r} is kept by procedure/ask.py: write the step's artefact to a scratch file and run "
             f"python3 procedure/ask.py set <slug> A<n> <file.json>, which parses it and drops the steps built from the old one.")
    m = re.fullmatch(r"docs/theory/(\d+)-open-problem-[^/]+\.md", r)
    if m and not p.exists():
        deny("A research ask is sent only by its construction: python3 procedure/ask.py new <slug>, then each step A1-A7, "
             "then python3 procedure/ask.py send <slug> (docs/research-asks.md; CLAUDE.md rule 11).")
    for s in V.subjects():
        base, spec = V.pipeline(s)
        for st in spec["stages"]:
            if V.owns(base, st, r):
                if st.get("run"):
                    deny(f"{r} is an output of {s}/{st['id']} ({st.get('governs', '')}). It is written only by "
                         f"`python3 procedure/pipeline.py run {s} {st['id']}`. Change what it is made from instead: "
                         f"{', '.join(st.get('inputs', []))}.")
                deny(f"{r} belongs to {s}/{st['id']} ({st.get('governs', '')}), which no tool makes yet: "
                     f"{st.get('note', '')} Build the tool and declare it in content/{s}/procedure/pipeline.json; "
                     f"nothing in this stage is written by hand.")


def guard_commit():
    head = subprocess.run(["git", "show", "HEAD:procedure/verify.py"], cwd=ROOT, capture_output=True, text=True)
    if head.returncode == 0:
        r = subprocess.run([sys.executable, "-", "--commit"], input=head.stdout, cwd=ROOT, capture_output=True, text=True)
    else:
        r = subprocess.run([sys.executable, str(ROOT / "procedure" / "verify.py"), "--commit"], cwd=ROOT,
                           capture_output=True, text=True)
    out = (r.stdout + r.stderr).strip()
    if r.returncode != 0:
        deny("Commit refused by procedure/verify.py (HEAD's copy):\n" + out)
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "additionalContext": out[-3000:]}}))
    sys.exit(0)


def main():
    try:
        ev = json.load(sys.stdin)
    except json.JSONDecodeError:
        return
    tool, inp = ev.get("tool_name", ""), ev.get("tool_input", {}) or {}
    if tool in ("Edit", "Write", "MultiEdit", "NotebookEdit"):
        guard_path(inp.get("file_path") or inp.get("notebook_path") or "", tool)
    elif tool == "Bash" and re.search(r"(^|[;&|(]\s*|\s)git(\s+-C\s+\S+)?\s+commit\b", inp.get("command", "")):
        guard_commit()


if __name__ == "__main__":
    main()
