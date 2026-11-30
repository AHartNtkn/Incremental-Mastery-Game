#!/usr/bin/env python3
"""Check that a research ask carries the trail of the construction in docs/research-asks.md.

Usage:
    python3 procedure/check_ask.py                 # every ask numbered >= FIRST
    python3 procedure/check_ask.py PATH [PATH ...] # a draft or a committed ask

It verifies that the construction's artefacts are present and linked:
sections A1-A7 in order, a source for every input, a definition for every
unknown and either a cut and its derivation (a quantity) or a proposition
(an indicator, note 105 R4), one unknown per question, outcome rows with
a not-determined row per unknown and a no-decision row, and (for a
committed ask) the A8 freeze.

It cannot tell whether a derivation is right, a search complete, or a
source apt, and nothing stops it from being edited. It shows a step was
skipped, not that a step was done well. Relaxing it needs a decisions.md
entry in the same commit (docs/research-asks.md).
"""
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
THEORY = ROOT / "docs" / "theory"
FIRST = 54  # the first ask built by the construction

SECTIONS = ["Decision record", "Inputs", "Domain", "What Claude derived",
            "Unknowns and cuts", "Outcomes", "Questions"]
HEADING = re.compile(r"^##\s+(?:§?\d+[.)]?\s+)?(.+?)\s*$")
QUESTION = re.compile(r"^\*\*Q(\d+)\.\*\*\s*(.*)$", re.M)
UNKNOWN = re.compile(r"\bU(\d+)\b")
EMPTY = {"", "—", "-", "tbd", "todo", "?", "declared", "to be declared", "none"}


def split(text):
    """Return (opening, [(title, body)]) on '## ' headings."""
    opening, secs, title, buf = None, [], None, []
    for line in text.splitlines():
        m = HEADING.match(line)
        if m and not line.startswith("###"):
            if title is None:
                opening = "\n".join(buf)
            else:
                secs.append((title, "\n".join(buf)))
            title, buf = m.group(1), []
        else:
            buf.append(line)
    if title is None:
        opening = "\n".join(buf)
    else:
        secs.append((title, "\n".join(buf)))
    return opening, secs


def named(secs):
    out = {}
    for title, body in secs:
        for s in SECTIONS:
            if title.lower().startswith(s.lower()):
                out.setdefault(s, body)
    return out


def header(body):
    """Header cells of the first markdown table in body."""
    lines = [l.strip() for l in body.splitlines() if l.strip().startswith("|")]
    return [c.strip() for c in lines[0].strip("|").split("|")] if lines else []


def rows(body):
    """Data rows of the first markdown table in body, as lists of cells."""
    lines = [l.strip() for l in body.splitlines() if l.strip().startswith("|")]
    return [[c.strip() for c in l.strip("|").split("|")] for l in lines[2:]]


def check_text(text, path=None):
    errors = []
    opening, secs = split(text)
    if "procedure only" not in " ".join(opening.lower().split()):
        errors.append("opening lines: say 'Procedure only' (decision 2026-11-24)")
    if "research-asks.md" not in opening:
        errors.append("opening lines: link to docs/research-asks.md, the construction followed")

    have = named(secs)
    order = [s for t, _ in secs for s in SECTIONS if t.lower().startswith(s.lower())]
    for s in SECTIONS:
        if s not in have:
            errors.append(f"missing section '## {s}'")
        elif len(have[s].split()) < 5:
            errors.append(f"section '{s}' is empty")
    present = [s for s in SECTIONS if s in order]
    if [s for s in order if s in present] != present:
        errors.append("sections out of construction order (A1-A7): " + ", ".join(order))

    inputs = rows(have.get("Inputs", ""))
    if "Inputs" in have and not inputs:
        errors.append("Inputs: no table of input, value, source (A2)")
    for r in inputs:
        if len(r) < 3 or r[-1].lower().strip("*_ ") in EMPTY:
            errors.append(f"Inputs: '{r[0]}' has no source; settle it before asking (A2 exit)")

    unknowns = {}
    head = header(have.get("Unknowns and cuts", ""))
    col = lambda name: next((k for k, h in enumerate(head) if h.lower().startswith(name)), None)
    cdef, ccut, cder = col("definition"), col("cut"), col("derivation")
    for r in rows(have.get("Unknowns and cuts", "")):
        m = UNKNOWN.search(r[0]) if r else None
        if not m:
            continue
        u = int(m.group(1))
        unknowns[u] = r
        get = lambda k: r[k].strip() if k is not None and k < len(r) else ""
        if None in (cdef, ccut, cder):
            errors.append("Unknowns and cuts: the table has columns Definition, Cut and Derivation of the cut (A5)")
            break
        if get(cdef).lower() in EMPTY:
            errors.append(f"Unknowns and cuts: U{u} needs a definition (A5)")
        if get(ccut).lower().startswith("indicator"):
            if get(ccut).split(":", 1)[-1].strip().lower() in EMPTY or ":" not in get(ccut):
                errors.append(f"Unknowns and cuts: U{u} is an indicator and needs its proposition, 'indicator: P' (R4)")
        elif get(ccut).lower() in EMPTY or get(cder).lower() in EMPTY:
            errors.append(f"Unknowns and cuts: U{u} needs a cut and the cut's derivation, or is an indicator with a proposition (A5, R4)")
    if "Unknowns and cuts" in have and not unknowns:
        errors.append("Unknowns and cuts: no unknown U<n> in a table (A5)")

    outcomes = rows(have.get("Outcomes", ""))
    if outcomes and not any("no-decision" in " ".join(r).lower() for r in outcomes):
        errors.append("Outcomes: no row labelled no-decision (A6)")
    for u in unknowns:
        mine = [r for r in outcomes if re.search(rf"\bU{u}\b", r[0] if r else "")]
        if len(mine) < 3:
            errors.append(f"Outcomes: U{u} needs a row for each side of its cut and one for not determined (A6)")
        elif not any("not determined" in " ".join(r).lower() for r in mine):
            errors.append(f"Outcomes: U{u} has no 'not determined' row (A6)")

    asked = []
    for q, rest in QUESTION.findall(have.get("Questions", "")):
        us = set(UNKNOWN.findall(rest[:40]))
        if len(us) != 1:
            errors.append(f"Questions: Q{q} must name exactly one unknown as '(U<k>)' (A7)")
            continue
        u = int(us.pop())
        asked.append(u)
        if u not in unknowns:
            errors.append(f"Questions: Q{q} asks U{u}, which is not in the unknown table (A7)")
    if "Questions" in have and not asked and not errors:
        errors.append("Questions: no question headed '**Q<n>.** (U<k>)' (A7)")
    for u in unknowns:
        if u not in asked:
            errors.append(f"Questions: U{u} is in the unknown table but no question asks it (A7)")

    if path is not None:
        for target in re.findall(r"\]\(([^)#\s]+)(?:#[^)]*)?\)", text):
            if not re.match(r"^[a-z]+:", target) and not (path.parent / target).exists():
                errors.append(f"link does not resolve: {target}")
    return errors


def below_banner(text):
    i = text.find("\n## ")
    return text[i:] if i >= 0 else ""


def frozen_errors(path):
    """A8: a committed ask changes only above its first section, or by appended addenda."""
    path = path.resolve()
    inside = path.is_relative_to(ROOT)
    cwd, name = (ROOT, str(path.relative_to(ROOT))) if inside else (path.parent, path.name)
    try:
        first = subprocess.run(["git", "log", "--diff-filter=A", "--format=%H", "--", name],
                               cwd=cwd, capture_output=True, text=True, check=True).stdout.split()
    except (subprocess.CalledProcessError, FileNotFoundError):
        return []
    if not first:
        return []  # a draft
    original = subprocess.run(["git", "show", f"{first[-1]}:{name}"], cwd=cwd,
                              capture_output=True, text=True).stdout
    before, now = below_banner(original).rstrip(), below_banner(path.read_text())
    if not now.startswith(before):
        return ["changed below its banner after it was committed (A8): append a dated '## Addendum', or write a new note"]
    extra = now[len(before):]
    if extra.strip() and not re.match(r"\s*##\s+Addendum", extra):
        return ["text appended after commit outside an '## Addendum' section (A8)"]
    for line in extra.splitlines():
        m = HEADING.match(line)
        if m and not line.startswith("###") and not m.group(1).lower().startswith("addendum"):
            return [f"section '{m.group(1)}' added after commit; only '## Addendum …' may be appended (A8)"]
    return []


def asks_to_check():
    return [p for p in sorted(THEORY.glob("*-open-problem-*.md"))
            if re.match(r"(\d+)-", p.name) and int(p.name.split("-")[0]) >= FIRST]


def main(argv):
    paths = [pathlib.Path(a) for a in argv] or asks_to_check()
    bad = 0
    for p in paths:
        errors = check_text(p.read_text(), p) + frozen_errors(p)
        print(("FAIL " if errors else "ok   ") + str(p))
        for e in errors:
            print(f"  - {e}")
        bad += bool(errors)
    if not paths:
        print(f"no asks numbered {FIRST} or above yet")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
