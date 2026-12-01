"""Note 106: the A2 constraint search over docs/decisions.md, as a script (review 21 B1).

Run from the repository root: python3 docs/theory/106-measurements/search.py [draft slug]
It writes nothing, and exits 1 if some hit is neither a row nor disposed of.

What "names a component" means. An entry of decisions.md (a '## ' section) names a component when
its text matches the component's pattern below:
- P §7.18 rule 12: "§7.18 rule(s) … 12" or the rule's own heading words;
- procedure/construct.py (A1 lands in the whole file): "construct.py", "construct.<name>", or the
  name of a function construct.py defines (read from the file, names of five or more letters that are
  not common words);
- procedure/check.py (the whole file): "check.py";
- each Book I file A1 or the search names (tools/record.py, domain/families.json, productions.py,
  TRANSLATE.md, tools/translate.py, tools/bindings.py): the file's name, in an entry that also says
  "Book I" or "euclid-book1".
docs/principles.md is read with the same patterns (A2 searches it too); it names none of the
components, and the script prints its hits if that changes.
A hit is a row when some A2 input's source is that entry's heading. Otherwise it must be in
DISPOSED below, with the reason it does not bear. The reasons are judgments, written here.
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path.cwd()
slug = sys.argv[1] if len(sys.argv) > 1 else "real-box-certificates-12"
A2 = json.loads((ROOT / "docs/ask-drafts" / f"{slug}.json").read_text())["steps"]["A2"]
ROWS = {i["source"]: i["name"] for i in A2["inputs"]}
DEC = (ROOT / "docs/decisions.md").read_text()
SECS = [(s.splitlines()[0][3:], s) for s in re.split(r"\n(?=## )", DEC) if s.startswith("## ")]

COMMON = {"split", "select", "signature", "fits", "rows", "sigma"}
FUNCS = sorted({f for f in re.findall(r"^def (\w+)", (ROOT / "procedure/construct.py").read_text(), re.M)
                if f.strip("_") not in COMMON and len(f.strip("_")) >= 5})
BOOK = r"Book I\b|euclid-book1"
COMPONENTS = {
    "P §7.18 rule 12": r"§7\.18 rules? [\d ,\-–and]*\b12\b|Certify the whole declared parameter set",
    "procedure/construct.py": r"construct\.py|\bconstruct\.\w+|\b(" + "|".join(map(re.escape, FUNCS)) + r")\b",
    "procedure/check.py": r"check\.py",
}
BOOK_FILES = {"Book I tools/record.py": r"record\.py", "Book I families.json": r"families\.json",
              "Book I productions.py": r"productions\.py", "Book I TRANSLATE.md": r"TRANSLATE\.md",
              "Book I tools/translate.py": r"translate\.py", "Book I tools/bindings.py": r"bindings\.py"}

G4 = "governs grade 4's own files (a different subject, integer ranges); nothing in it reads a real range"
DISPOSED = {
    '2026-11-26. Productions declare their port sorts as data (note 69 §5)':
        "the ports, SORTS and REFINE as data, and check.py's reproduction of them; ports reach m only through Book I's count (rows ports_reading, compiled_counts), and nothing here reads a range",
    "2026-11-26. Grade 4's productions declare their port sorts":
        G4,
    '2026-11-26. A declared decision domain must give two outcomes':
        "the Θ it names is a decision production's declared input domain over which a written anchor is built, not a sampled family's real range; the restricted support it waits on is row anchor_support_read",
    '2026-11-30. The carrier search of the joint selection is exact by components':
        "the carriers' search, which rule 11 ranks after feasibility and evidence; it reads no parameter",
    '2026-11-30. Notes that state game or pipeline rules are records; the rule lives in its code':
        'where a rule lives once adopted (in its code); this note proposes no rule, and when one lands it lands in the files A1 names',
    '2026-12-01. Grade 4 stages that call translate.candidates declare bindings.py and construct.py':
        G4,
    '2026-11-25: Lesson offers, pass rules, the base and standard durations follow notes 41–44':
        "the scheduler's lesson offers, pass rules, base and durations; it names check.py for the base, not for supports",
    "2026-11-26: Book I's step builder after trace review 5":
        'a step-builder rule and the replay that reports it; its tests are on the certified path, whose inventory float_bound takes from the code (rows code_*), not from decisions',
    '2026-11-26. Book I: port sorts for every production':
        "Book I's port declarations; they reach m only through rows ports_reading and compiled_counts",
    "2026-11-26. Book I: anchor families are the split-anchor stage's own output":
        "anchor families lie outside D's support and have no declared Θ to certify",
    '2026-11-26. The procedure check reads written anchor families from the split-anchor output':
        "anchor families lie outside D's support and have no declared Θ to certify",
    "2026-11-26. Book I: an anchor problem carries its source's figure":
        "an anchor problem's figure, outside D's support, with no declared Θ",
    '2026-11-26. A problem is a written anchor exactly when its family is outside the domain support; the session setup is kernel':
        "ties the written-anchor mark to D's support; anchors have no declared Θ to certify",
    "2026-11-30. Grade 4's record is its own tool, writes rule 8's e as min_evidence, and refuses a record without a selection":
        G4,
    "2026-11-30. Grade 4's record refuses a type with no feasible template and its families, and selects over the rest":
        G4,
    "2026-11-30. A family's goal stated as a value reads as the kit's sentence for it":
        "presentation of a family's goal; it reads no parameter",
    "2026-11-26. A template's response may differ from its product: the kit's product() says what it sets":
        "what a kit's product() sets on a carrier, a presentation rule; it reads no parameter",
    "2026-11-27. A carrier shows its subject's words through the kit's face":
        'presentation of carriers; it reads no parameter',
    '2026-12-01. A ports law that states no order is refused at compile (review 5)':
        "the compiler's refusal of a ports law without an order; Book I's record states one, and m's count is row ports_reading",
    '2026-12-01. Ordered groups over carriers in two sorts are counted exactly (note 69)':
        "the compiler's count, which Book I's tools/bindings.py count reproduces (row ports_reading)",
}

if __name__ == "__main__":
    hits = {}
    for comp, pat in COMPONENTS.items():
        for h, s in SECS:
            if re.search(pat, s):
                hits.setdefault(h, []).append(comp)
    for comp, pat in BOOK_FILES.items():
        for h, s in SECS:
            if re.search(pat, s) and re.search(BOOK, s):
                hits.setdefault(h, []).append(comp)
    bad = 0
    per = {}
    for h, comps in hits.items():
        kind = "row " + ROWS[h] if h in ROWS else ("disposed" if h in DISPOSED else "UNDISPOSED")
        for c in comps:
            per.setdefault(c, [0, 0, 0])
            per[c][0] += 1
            per[c][1] += h in ROWS
            per[c][2] += h in DISPOSED
        bad += kind == "UNDISPOSED"
        print(f"{kind:28} | {h[:100]} | {', '.join(comps)}" + (f" | {DISPOSED[h]}" if h in DISPOSED else ""))
    print()
    for c, (n, r, d) in per.items():
        print(f"{c}: {n} entries, {r} rows, {d} disposed")
    pr = [s.splitlines()[0] for s in re.split(r"\n(?=## )", (ROOT / "docs/principles.md").read_text())
          if any(re.search(p, s) for p in COMPONENTS.values()) or (re.search(BOOK, s) and any(re.search(p, s) for p in BOOK_FILES.values()))]
    print("docs/principles.md sections naming a component:", pr or "none")
    bad += len(pr)
    stale = [h for h in DISPOSED if h not in hits]
    print(f"entries named: {len(hits)}; rows {sum(h in ROWS for h in hits)}; disposed {sum(h in DISPOSED for h in hits)}; undisposed {bad}; dispositions matching no hit {stale}")
    sys.exit(1 if bad or stale else 0)
