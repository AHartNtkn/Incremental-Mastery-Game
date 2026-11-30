#!/usr/bin/env python3
"""Note 105 §4: how many sections a keyword search over the governing texts returns.

    python3 docs/process-measurements/105/keyword_sections.py

A section is the text from one Markdown heading (any level, a line starting with '#') to the next.
Files searched: docs/decisions.md, docs/principles.md, every numbered docs/theory/*.md but this note, docs/vision/*.md.
A section is a hit when any term occurs at a word start, case-insensitively. The terms are the search
terms notes 102 and 104 recorded. It also reports whether the texts the reviews found missing are hit.
"""
import pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[3]
FILES = ([ROOT / "docs/decisions.md", ROOT / "docs/principles.md"]
         + sorted(p for p in (ROOT / "docs/theory").glob("[0-9]*.md") if not p.name.startswith("105-")) + sorted((ROOT / "docs/vision").glob("*.md")))
TERMS = {
    "102": ["pick", "operand group", "gesture", "instrument", "binding", "convention", "careful teacher", "order"],
    "102 without 'order'": ["pick", "operand group", "gesture", "instrument", "binding", "convention", "careful teacher"],
    "104": ["pick law", "binding", "operand group", "padding", "functional foil", "sourced convention",
            "declared convention", "ItemView", "bindings.py", "wrong act", "port symmetr"],
}
MISSED = [("38-hands-on-task-resolution", "3. Which gesture"), ("25-interface-composition", "C3."),
          ("decisions.md", "Rules for composed skill tests")]


def sections(p):
    cur, out = "(top)", {}
    for line in p.read_text().split("\n"):
        if line.startswith("#"):
            cur = line.strip("# ").strip()
        out.setdefault(cur, []).append(line)
    return out


for name, terms in TERMS.items():
    hits = set()
    for p in FILES:
        for s, lines in sections(p).items():
            txt = "\n".join(lines).lower()
            if any(re.search(r"\b" + re.escape(t.lower()), txt) for t in terms):
                hits.add((p.name, s))
    print(f"{name}: {len(hits)} sections in {len({h[0] for h in hits})} files")
    for f, s in MISSED:
        print(f"   hits {f} / {s}: {any(f in h[0] and s in h[1] for h in hits)}")
