#!/usr/bin/env python3
"""The edit guard (note 66 §3): a Claude Code PreToolUse hook, configured in .claude/settings.json.

Edit, Write, MultiEdit, NotebookEdit:
  - refuses any file that a subject's pipeline declares as a stage's output (bank traces, split,
    anchors, translation records, certificates, compiled items, the DAG): those are written only by
    `python3 procedure/pipeline.py run <subject> <stage>`; the message names the stage and its inputs,
    which are where a change belongs;
  - refuses procedure/kernel.json, any pipeline's ledger.json and procedure/tool-reviews.json (written
    only by procedure/pipeline.py);
  - refuses creating a numbered theory note (docs/theory/NN-*.md) and changing the index's "Next free
    number" (procedure/note.py new, or ask.py send, allocate numbers);
  - refuses changing the generated status block of CLAUDE.md (pipeline.py status --write-claude), a
    research-ask grade row of docs/reviews/research-question-quality.md (ask.py grade), and an
    added, changed or removed docs/decisions.md heading (entries: procedure/decide.py add);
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


def after(p, tool, inp):
    """The file's text as the tool would leave it (None if it cannot be worked out)."""
    old = p.read_text() if p.is_file() else ""
    if tool == "Write":
        return inp.get("content", "")
    edits = inp.get("edits") if tool == "MultiEdit" else [inp] if tool == "Edit" else None
    if edits is None:
        return None
    for e in edits:
        a, b = e.get("old_string", ""), e.get("new_string", "")
        old = old.replace(a, b) if e.get("replace_all") else old.replace(a, b, 1)
    return old


def regions(text, pattern):
    return re.findall(pattern, text or "", re.M | re.S)


# (file, pattern of the generated parts, the tool that writes them)
GENERATED = [
    ("docs/theory/README.md", r"Next free number: \*\*\d+\*\*",
     "the counter moves only when a number is allocated: python3 procedure/note.py new <slug> ... (or ask.py send)"),
    ("CLAUDE.md", r"<!-- status:begin.*?<!-- status:end -->",
     "the block is generated: python3 procedure/pipeline.py status --write-claude (run, adopt and review also refresh it)"),
    ("docs/reviews/research-question-quality.md", r"^\| [A-D] \| .*$",
     "the grade table is written by: python3 procedure/ask.py grade <note> --grade A-D [--amends <changed step file>]"),
]


def guard_path(path, tool, inp=None):
    import verify as V
    p = pathlib.Path(path)
    p = (p if p.is_absolute() else ROOT / p).resolve()
    try:
        r = p.relative_to(ROOT.resolve()).as_posix()
    except ValueError:
        return
    ledgers = {V.rel(V.base_dir(s) / "ledger.json") for s in V.subjects()} | \
        {d.rstrip("/") + "/ledger.json" for d in V.registry().values()}
    if r in (V.KERNEL, "procedure/tool-reviews.json") or r in ledgers or r.endswith("procedure/ledger.json"):
        deny(f"{r} is written only by procedure/pipeline.py (run, adopt, review, review-tool, bless, classify). "
             f"To change a kernel file, edit it and run: python3 procedure/pipeline.py bless <file> --because '<decisions.md heading>'")
    if re.fullmatch(r"docs/ask-drafts/[^/]+\.json", r):
        deny(f"{r} is kept by procedure/ask.py: write the step's artefact to a scratch file and run "
             f"python3 procedure/ask.py set <slug> A<n> <file.json>, which parses it and drops the steps built from the old one.")
    if re.fullmatch(r"docs/theory/\d+-open-problem-[^/]+\.md", r) and not p.exists():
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
                     f"{st.get('note', '')} Build the tool and declare it in {V.rel(base / 'pipeline.json')}; "
                     f"nothing in this stage is written by hand.")
    if re.fullmatch(r"docs/theory/\d+-[^/]+\.md", r) and not p.exists():
        deny("A numbered theory note is created only by the allocator: python3 procedure/note.py new <slug> --title ... "
             "--section ... --governs ... (a research ask: procedure/ask.py send). It takes the next free number, "
             "writes the index row and moves the counter.")
    for f, pat, how in GENERATED:
        if r == f and inp is not None:
            new = after(p, tool, inp)
            if new is not None and regions(p.read_text() if p.is_file() else "", pat) != regions(new, pat):
                deny(f"{r}: this edit changes a generated part; {how}.")
    if r == "docs/decisions.md" and inp is not None:
        new = after(p, tool, inp)
        old = regions(p.read_text() if p.is_file() else "", r"^## .*$")
        if new is not None and old != regions(new, r"^## .*$"):
            deny("docs/decisions.md: this edit adds, changes or removes a '## ' heading. Entries are written by "
                 "python3 procedure/decide.py add --title ... --who ... --what ... --why ... [--supersedes <file#heading> ...], "
                 "which writes the banner in each superseded file; existing headings are what blessings cite and stay as they are. "
                 "Edits inside an entry's body pass.")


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
        guard_path(inp.get("file_path") or inp.get("notebook_path") or "", tool, inp)
    elif tool == "Bash" and re.search(r"(^|[;&|(]\s*|\s)git(\s+-C\s+\S+)?\s+commit\b", inp.get("command", "")):
        guard_commit()


if __name__ == "__main__":
    main()
