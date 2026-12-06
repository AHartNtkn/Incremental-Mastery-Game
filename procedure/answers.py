#!/usr/bin/env python3
"""Answers to standing questions are never removed without a named replacement.

The project lead's rule (2026-12-01): the project is driven by questions; an answer to a question that still
stands can be replaced by a better answer but never removed. The registry is docs/questions.md. This
script refuses, in well under a second:

  1. an anchor of a current answer that no longer resolves: a file that is gone, or a quoted piece of
     text (`path::text`) no longer in that file. This is what catches deleting the code that
     implements an answer (the storehouse capacity, 2026-12-01 ae1e3b19).
  2. a current answer that cites a decision now under a whole "Superseded" or "Withdrawn" banner, or a
     theory note whose index row says Withdrawn or Superseded (not "in part").
  3. compared with the registry at --base (default HEAD): a question that disappeared without a row in
     "Questions withdrawn" naming the project lead, or an anchor dropped from a question's current answer
     without a row in "Answers removed" for that question naming the anchor and a replacement (not
     empty, "none" or "pending").

  python3 procedure/answers.py            # check the working tree against HEAD
  python3 procedure/answers.py --base REV # against another commit

Runs as the pre-commit hook (procedure/githooks/pre-commit). It reads the working tree, not the index.
A moved file is followed: an anchor whose file name and quoted text reappear at a new path in the
same row, or whose file git reports renamed with the row pointing at the new name, is a move, not a
removal.
Trial: removed if it refuses nothing real in its first 20 refusals (decision 2026-12-01
"Answers to standing questions are protected").
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REGISTRY = "docs/questions.md"
EMPTY = {"", "—", "-", "none", "pending", "tbd", "n/a"}


def vacant(cell: str) -> bool:
    """A replacement cell that names nothing: empty, a dash, or starting with none/nothing/pending."""
    c = cell.strip().lower().strip("*_ .")
    return c in EMPTY or c.startswith(("none", "nothing", "pending", "tbd"))


def sections(text: str) -> dict[str, list[list[str]]]:
    """Table rows (cells) under each '## ' heading, keyed by the heading's first word."""
    out: dict[str, list[list[str]]] = {}
    cur = ""
    for line in text.splitlines():
        if line.startswith("## "):
            cur = line[3:].strip().split()[0].lower()
            continue
        if line.startswith("| Q") or line.startswith("| **Q"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            cells[0] = cells[0].strip("*")
            out.setdefault(cur, []).append(cells)
    return out


def anchors(cells: list[str]) -> list[str]:
    """The anchors in a row's Current answer and Implemented by cells: backticked repo paths (optionally `path::text`) and relative links to theory notes."""
    found = []
    for cell in cells:
        for span in re.findall(r"`([^`]+)`", cell):
            path = span.split("::", 1)[0]
            if re.fullmatch(r"[\w./-]+\.[A-Za-z]{1,5}", path) and ("/" in path or (ROOT / path).exists()):
                found.append(span)
        for link in re.findall(r"\]\((theory/[^)#\s]+\.md)", cell):
            found.append("docs/" + link)
    return found


def theory_status() -> dict[str, str]:
    idx = ROOT / "docs/theory/README.md"
    st = {}
    for line in idx.read_text().splitlines():
        m = re.match(r"\| \[[^\]]+\]\(([^)]+\.md)\) \|[^|]*\|([^|]*)\|", line)
        if m:
            st["docs/theory/" + m.group(1)] = m.group(2).strip()
    return st


def resolve(anchor: str, theory: dict[str, str]) -> str | None:
    """None when the anchor resolves to a live answer, else why not."""
    path, _, needle = anchor.partition("::")
    f = ROOT / path
    staged = None
    if not f.exists():
        # a checkout narrowed to its task's row (procedure/tasks.md §4) leaves files out of the working tree
        # that the index still holds: the answer is read from the index, and only a verdict is returned
        r = subprocess.run(["git", "show", f":{path}"], cwd=ROOT, capture_output=True, text=True)
        if r.returncode != 0:
            return f"{path} does not exist"
        staged = r.stdout
    if not needle:
        s = theory.get(path, "")
        if (s.startswith("Withdrawn") or s.startswith("Superseded")) and "in part" not in s:
            return f"{path} is '{s[:60]}' in the theory index"
        return None
    text = staged if staged is not None else f.read_text(errors="replace")
    if needle not in text:
        return f"'{needle}' is no longer in {path}"
    if path == "docs/decisions.md":
        lines = text.splitlines()
        heads = [i for i, l in enumerate(lines) if l.startswith("## ") and needle in l]
        at = heads[0] if heads else next(i for i, l in enumerate(lines) if needle in l)
        for l in lines[at + 1: at + 8]:
            if l.startswith("## "):
                break
            head = l.lstrip("> *_").lower()
            if (head.startswith("superseded") or head.startswith("withdrawn")) and "in part" not in head:
                return f"decision '{needle}' carries a banner: {l.strip()[:80]}"
    return None


def moved_key(anchor: str) -> tuple[str, str]:
    path, _, needle = anchor.partition("::")
    return Path(path).name, needle


def renames(rev: str) -> dict[str, str]:
    """Files git sees as renamed between rev and the working tree (old path -> new path)."""
    r = subprocess.run(["git", "-C", str(ROOT), "diff", "-M", "--name-status", rev],
                       capture_output=True, text=True)
    out = {}
    for line in r.stdout.splitlines():
        parts = line.split("\t")
        if parts[0].startswith("R") and len(parts) == 3:
            out[parts[1]] = parts[2]
    return out


def base_registry(rev: str) -> str | None:
    r = subprocess.run(["git", "-C", str(ROOT), "show", f"{rev}:{REGISTRY}"], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None


def check(base: str = "HEAD") -> list[str]:
    reg = ROOT / REGISTRY
    if not reg.exists():
        return [f"{REGISTRY} is missing: it is the registry of the project's questions"]
    cur = sections(reg.read_text())
    theory = theory_status()
    errors = []
    current = {r[0]: r for r in cur.get("registry", [])}
    removed = cur.get("answers", [])
    withdrawn = {r[0]: r for r in cur.get("questions", [])}
    for qid, row in current.items():
        for a in anchors(row[3:5]):
            why = resolve(a, theory)
            if why:
                errors.append(f"{qid}: answer anchor `{a}`: {why}. Restore the answer, or replace it: update "
                              f"the question's row and add a row to 'Answers removed' naming the replacement.")
    old_text = base_registry(base)
    if old_text:
        old = {r[0]: r for r in sections(old_text).get("registry", [])}
        renamed = renames(base)
        for qid, row in old.items():
            if qid not in current:
                w = withdrawn.get(qid)
                if not w or "project lead" not in " ".join(w).lower():
                    errors.append(f"{qid} left the registry. Only the project lead withdraws a question: add it to "
                                  f"'Questions withdrawn' citing his message, or put it back.")
                continue
            now = set(anchors(current[qid][3:5]))
            moved = {moved_key(a) for a in now}
            gone = set(anchors(row[3:5])) - now
            for a in sorted(gone):
                if moved_key(a) in moved:
                    continue  # the same file name and text at a new path: a move, not a removal
                path, sep, needle = a.partition("::")
                if path in renamed and renamed[path] + sep + needle in now:
                    continue  # git renamed the file and the row follows it: a move, not a removal
                ok = [r for r in removed if r[0] == qid and a in " ".join(r[1:2])
                      and len(r) > 3 and not vacant(r[3])]
                if not ok:
                    errors.append(f"{qid}: `{a}` was dropped from its current answer with no replacement. Add a "
                                  f"row to 'Answers removed' with this anchor and what replaces it.")
    return errors


def main(argv: list[str]) -> int:
    base = argv[argv.index("--base") + 1] if "--base" in argv else "HEAD"
    errors = check(base)
    for e in errors:
        print("answers:", e, file=sys.stderr)
    if errors:
        print(f"answers: {len(errors)} refusal(s). The rule: an answer to a standing question is never removed, "
              f"only replaced (CLAUDE.md, first section; {REGISTRY}).", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
