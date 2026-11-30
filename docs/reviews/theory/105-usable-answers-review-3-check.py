#!/usr/bin/env python3
"""Theory review 3 of note 105: reproduce the figures this review uses.

    python3 -I docs/reviews/theory/105-usable-answers-review-3-check.py [<commit>]

Reads only git objects at <commit> (default c8e95326, the reviewed commit). Writes nothing.
"""
import json, re, subprocess, sys

ROOT = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True).stdout.strip()
git = lambda *a: subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True).stdout
show = lambda rev, p: git("show", f"{rev}:{p}")
rev = sys.argv[1] if len(sys.argv) > 1 else "c8e95326"

# §4: keyword hits by section, with 102's and 104's recorded terms (note 105 counts at 95931b49)
T102 = ["pick", "operand group", "gesture", "instrument", "binding", "convention", "careful teacher", "order"]
T104 = json.loads(show(rev, "docs/ask-drafts/pick-reading.json"))["steps"]["A2"]["search"]["terms"]
for r in ("95931b49",):
    files = [p for p in git("ls-tree", "-r", "--name-only", r, "docs/").split()
             if p in ("docs/decisions.md", "docs/principles.md") or (p.startswith("docs/vision/") and p.endswith(".md"))
             or re.match(r"docs/theory/\d+-.*\.md$", p)]
    texts = {p: show(r, p) for p in files}
    for ci in (True, False):
        def hits(terms):
            n, f = 0, set()
            for p, t in texts.items():
                for s in re.split(r"^(?=#{1,6} )", t, flags=re.M):
                    a = s.lower() if ci else s
                    if any((x.lower() if ci else x) in a for x in terms):
                        n += 1; f.add(p)
            return n, len(f)
        print(f"§4 at {r}, {'case-insensitive' if ci else 'case-sensitive'}, any heading level: 102 {hits(T102)}, "
              f"102 without 'order' {hits([t for t in T102 if t != 'order'])}, 104 {hits(T104)}")
    d = texts["docs/decisions.md"]
    sec = re.search(r"^## [^\n]*Rules for composed skill tests[^\n]*\n.*?(?=^## )", d, re.M | re.S)
    print("  104's terms hit 'Rules for composed skill tests':", bool(sec and any(x.lower() in sec.group(0).lower() for x in T104)))
    n25 = texts[next(p for p in texts if p.startswith("docs/theory/25-"))]
    c3 = re.search(r"^## C3\..*?(?=^## )", n25, re.M | re.S).group(0)
    print("  104's terms hit note 25 C3:", any(x.lower() in c3.lower() for x in T104))

# §4: '## ' sections of the documents the two CLAUDE.md rows name
docs = {"38": "docs/theory/38-hands-on-task-resolution.md", "66": "docs/theory/66-tools-as-the-only-write-path-resolution.md",
        "56": "docs/theory/56-correct-by-construction-resolution.md", "b08": "docs/brainstorm/08-building-teaching-interfaces.md",
        "b07": "docs/brainstorm/07-composing-skill-interfaces.md", "25": "docs/theory/25-interface-composition-resolution.md",
        "interfaces/README": "interfaces/README.md", "procedure/README": "procedure/README.md"}
cnt = {k: len(re.findall(r"^## ", show(rev, p), re.M)) for k, p in docs.items()}
print("'## ' sections:", cnt)
print("  whole 38+66+56+b08+b07+25:", sum(cnt[k] for k in ("38", "66", "56", "b08", "b07", "25")),
      "| by R1's rule (56 §4 = 1, b08 §§2-5 = 4, procedure/README step 5 = 1):",
      cnt["38"] + cnt["66"] + 1 + 4 + cnt["b07"] + cnt["25"] + cnt["interfaces/README"] + 1)

# R1: the forms the row of note 102's task uses
claude = show(rev, "CLAUDE.md")
row = next(l for l in claude.splitlines() if l.startswith("| Turn sampled problems into game tasks"))
print("102's row:", row)
heads = re.findall(r"^## (.+)$", show(rev, "docs/decisions.md"), re.M)
print("  a decisions.md heading equal to 'problems are hands-on tasks':", "problems are hands-on tasks" in heads)
print("  procedure/README.md has a heading naming step 5:",
      bool(re.search(r"^#+ .*[Ss]tep 5", show(rev, "procedure/README.md"), re.M)))

# R2 on D1′: a verbatim quote of rule 1 cut short of its second sentence
n69 = re.sub(r"\s+", " ", show(rev, "docs/theory/69-compiled-offers-and-wrong-acts-resolution.md"))
print("R2: 'every legal binding of visible carriers to the type's input ports' is verbatim in note 69:",
      "every legal binding of visible carriers to the type's input ports" in n69)

# R5 (d) on note 102: the domain its rendered question ranges over, and the definition's own scope
n102 = show(rev, "docs/theory/102-open-problem-pick-law-objective.md")
q1 = n102[n102.index("**Q1.**"):]
print("R5(d): 102's Q1 ranges over grade 4's bank:", "grade 4's bank" in q1.split("The cut is")[0],
      "| its definition says 'applied at A3's mul.fact instance':", "applied at A3's mul.fact instance" in n102)

# F4: live text that states 102's input table held the text that fixes the reading
print("grading row says the table 'already held the text':",
      "The input table already held the text that fixes the reading" in show(rev, "docs/reviews/research-question-quality.md"))
print("research-asks.md history row says the rows define a binding 'compared by equality':",
      "compared by equality" in show(rev, "docs/research-asks.md"))

# F5: drafts cited on main that no commit holds
for p in ("docs/ask-drafts/coin-incentive-strength.json",):
    cited = [f for f in ("docs/decisions.md", "docs/theory/82-side-currency-incentives-resolution.md",
                         "docs/theory/85-coin-parameters-from-the-balance-objective-resolution.md") if p in show(rev, f)]
    print(p, "cited by", cited, "| in any commit:", bool(git("log", "--all", "--oneline", "--", p).strip()))
print("note 95's status cites 'the A2 exit of the ask draft':",
      "the A2 exit of the ask draft" in show(rev, next(f"docs/theory/{x}" for x in git("ls-tree", "--name-only", rev, "docs/theory/").split()
                                                     if x.split("/")[-1].startswith("95-")).replace("docs/theory/docs/theory/", "docs/theory/")))

# side: the theory index row of note 105
print("index row:", next(l for l in show(rev, "docs/theory/README.md").splitlines() if l.startswith("| [105]")))
