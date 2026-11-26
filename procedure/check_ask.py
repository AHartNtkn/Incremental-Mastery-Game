#!/usr/bin/env python3
"""Check the shape of a research ask against docs/research-asks.md.

Usage:
    python3 procedure/check_ask.py                 # every ask numbered >= FIRST
    python3 procedure/check_ask.py PATH [PATH ...] # a draft or a committed ask

Checks what a program can see: the required sections, a decision table
that covers every question, a line per standard item, latitude phrases,
"declared convention" without a source, relative links, and (for a
committed ask) that nothing below the banner changed except appended
addenda (Q12). It does not check substance; the pre-send review (Q20)
does. Passing is necessary, not sufficient.

Asks numbered below FIRST were written before this standard and are
frozen; they are graded in docs/reviews/research-question-quality.md.
"""
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
THEORY = ROOT / "docs" / "theory"
FIRST = 54  # the first ask number written under docs/research-asks.md
ITEMS = range(1, 21)  # Q1..Q20

REQUIRED = [
    "Decision this sets",
    "What is settled here",
    "Hard constraints",
    "Definitions",
    "Questions",
    "What the answer must be",
    "Domain and operating point",
    "Latitude check",
    "Pre-send review",
    "Standard checklist",
]
# Sections in which the ask asks; latitude phrases are banned there.
ASKING = ["Decision this sets", "Hard constraints", "Definitions", "Questions",
          "What the answer must be"]
LATITUDE = [
    "objective you state", "you can best defend", "whichever is", "if you think",
    "or your own", "of your choice", "you may choose", "you choose",
    "a better one is a result", "acceptable if the answer says which",
    "to be declared", "state a default", "free number",
]
REVIEW_TESTS = {  # what the pre-send review must have tried (Q20)
    "a compliant but useless answer": ["useless"],
    "an infinite or undefined quantity": ["infinite", "undefined"],
    "the operating point": ["operating point"],
    "an unsourced premise or parameter": ["premise", "parameter"],
}
HEADING = re.compile(r"^##\s+(?:§?\d+[.)]?\s+)?(.+?)\s*$")
QUESTION = re.compile(r"^\*\*Q(\d+)[.(]", re.M)
LINK = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)")


def sections(text):
    """Split into (opening, {heading: body}) on '## ' headings, keyed by REQUIRED name."""
    found, current, opening, buf = {}, None, [], []
    for line in text.splitlines():
        m = HEADING.match(line)
        if m and not line.startswith("###"):
            if current is None:
                opening = buf
            else:
                found.setdefault(current, "\n".join(buf))
            title = m.group(1)
            current = next((r for r in REQUIRED if title.lower().startswith(r.lower())), title)
            buf = []
        else:
            buf.append(line)
    if current is None:
        opening = buf
    else:
        found.setdefault(current, "\n".join(buf))
    return "\n".join(opening), found


def table_rows(body):
    rows = [l for l in body.splitlines() if l.strip().startswith("|")]
    return [r for r in rows[2:]] if len(rows) >= 2 else []


def flat(text):
    """Lower-case with runs of whitespace (line breaks included) as one space."""
    return " ".join(text.lower().split())


def paragraphs(body):
    return [p for p in re.split(r"\n\s*\n", body) if p.strip()]


def check_text(text, path=None):
    errors = []
    opening, secs = sections(text)

    if "procedure only" not in opening.lower():
        errors.append("opening lines: say 'Procedure only' (decision 2026-11-24)")
    if "research-asks.md" not in opening:
        errors.append("opening lines: link to docs/research-asks.md, the standard the ask meets")

    for name in REQUIRED:
        if name not in secs:
            errors.append(f"missing section '## {name}'")
        elif len(secs[name].split()) < 5:
            errors.append(f"section '{name}' is empty")

    questions = sorted({int(n) for n in QUESTION.findall(secs.get("Questions", ""))})
    if "Questions" in secs and not questions:
        errors.append("Questions: no question headed '**Q<n>.'")
    rows = table_rows(secs.get("Decision this sets", ""))
    if "Decision this sets" in secs and len(rows) < 2:
        errors.append("Decision this sets: needs a table with a row per outcome (Q1)")
    for q in questions:
        n = sum(1 for r in rows if re.search(rf"\bQ{q}\b", r))
        if n < 2:
            errors.append(f"Decision this sets: Q{q} has {n} outcome row(s); every question needs at least two (Q1, Q18)")

    checklist = secs.get("Standard checklist")
    for i in ITEMS if checklist is not None else ():
        m = re.search(rf"^\s*(?:[-*]\s*)?\**Q{i}\b[^\n]*", checklist, re.M)
        if not m:
            errors.append(f"Standard checklist: no line for Q{i}")
        elif len(re.sub(rf"^\s*(?:[-*]\s*)?\**Q{i}\b[.:*\s]*", "", m.group(0)).split()) < 3:
            errors.append(f"Standard checklist: Q{i} says nothing about how the ask meets it")

    for name in ASKING:
        low = flat(secs.get(name, ""))
        for phrase in LATITUDE:
            if phrase in low:
                errors.append(f"{name}: latitude phrase '{phrase}' (Q6, Q9)")
    for name, body in secs.items():
        for p in paragraphs(body):
            if "declared convention" in flat(p) and "source" not in flat(p):
                errors.append(f"{name}: a 'declared convention' with no source in its paragraph (Q6)")

    review = flat(secs.get("Pre-send review", ""))
    if "Pre-send review" in secs:
        for what, words in REVIEW_TESTS.items():
            if not any(w in review for w in words):
                errors.append(f"Pre-send review: no record of trying {what} (Q20)")

    domain = flat(secs.get("Domain and operating point", ""))
    if "Domain and operating point" in secs:
        for word, what, item in [("simplest", "the simplest instance", "Q13"),
                                 ("operating point", "the operating point", "Q15"),
                                 ("reachable", "which states are reachable", "Q16")]:
            if word not in domain:
                errors.append(f"Domain and operating point: says nothing about {what} ({item})")

    if path is not None:
        for target in LINK.findall(text):
            if re.match(r"^[a-z]+:", target):
                continue
            if not (path.parent / target).exists():
                errors.append(f"link does not resolve: {target}")
    return errors


def body_below_banner(text):
    i = text.find("\n## ")
    return text[i:] if i >= 0 else ""


def frozen_errors(path):
    """Q12: a committed ask changes only above its first section, or by appended addenda."""
    rel = path.resolve().relative_to(ROOT) if path.resolve().is_relative_to(ROOT) else None
    cwd = ROOT if rel else path.parent
    name = str(rel) if rel else path.name
    try:
        first = subprocess.run(["git", "log", "--diff-filter=A", "--format=%H", "--", name],
                               cwd=cwd, capture_output=True, text=True, check=True).stdout.split()
    except (subprocess.CalledProcessError, FileNotFoundError):
        return []
    if not first:
        return []  # not committed yet: a draft
    original = subprocess.run(["git", "show", f"{first[-1]}:{name}"], cwd=cwd,
                              capture_output=True, text=True).stdout
    before, now = body_below_banner(original).rstrip(), body_below_banner(path.read_text())
    if not now.startswith(before):
        return ["changed below its banner after it was committed (Q12): add a dated '## Addendum' at the end, or write a new note"]
    extra = now[len(before):]
    for line in extra.splitlines():
        m = HEADING.match(line)
        if m and not line.startswith("###") and not m.group(1).lower().startswith("addendum"):
            return [f"section '{m.group(1)}' added after commit; only '## Addendum …' may be appended (Q12)"]
    if extra.strip() and not re.match(r"\s*##\s+Addendum", extra):
        return ["text appended after commit outside an '## Addendum' section (Q12)"]
    return []


def asks_to_check():
    out = []
    for p in sorted(THEORY.glob("*-open-problem-*.md")):
        m = re.match(r"(\d+)-", p.name)
        if m and int(m.group(1)) >= FIRST:
            out.append(p)
    return out


def main(argv):
    paths = [pathlib.Path(a) for a in argv] or asks_to_check()
    bad = 0
    for p in paths:
        errors = check_text(p.read_text(), p) + frozen_errors(p)
        if errors:
            bad += 1
            print(f"FAIL {p}")
            for e in errors:
                print(f"  - {e}")
        else:
            print(f"ok   {p}")
    if not paths:
        print(f"no asks numbered {FIRST} or above yet")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
