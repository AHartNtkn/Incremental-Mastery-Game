#!/usr/bin/env python3
"""Theory review 5 of note 105: reproduce the figures this review uses.

    python3 -I docs/reviews/theory/105-usable-answers-review-5-check.py [<commit>]

Reads only git objects at <commit> (default 45615ece, the reviewed commit). Writes nothing.
"""
import json, re, subprocess, sys

ROOT = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True).stdout.strip()
git = lambda *a: subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True).stdout
rev = sys.argv[1] if len(sys.argv) > 1 else "45615ece"
show = lambda p: git("show", f"{rev}:{p}")
ls = lambda d: git("ls-tree", "-r", "--name-only", rev, d).split()
h2 = lambda t: re.findall(r"^## (.+)$", t, re.M)

# 1. R1's unit counts for the two rows of CLAUDE.md's table (§4: 11 and 32; R1: 104 gets 43)
claude = show("CLAUDE.md")
for row in ("Turn sampled problems into game tasks", "Build a teaching interface or skill module"):
    print("row:", re.search(r"^\| " + re.escape(row) + r" \|.*$", claude, re.M).group(0)[:400])
doc = lambda pat: next(p for p in ls("docs/") if re.search(pat, p))
n = {k: len(h2(show(doc(p)))) for k, p in
     {"38": r"theory/38-hands-on", "66": r"theory/66-", "07": r"brainstorm/07-", "25": r"theory/25-interface"}.items()}
n["interfaces/README.md"] = len(h2(show("interfaces/README.md")))
print("## sections:", n)
row1 = 1 + 1 + n["38"] + 1                      # decision, note 15 §7.18, note 38 whole, procedure/README.md step 5
row2 = n["66"] + 1 + 1 + 4 + n["07"] + n["25"] + 1 + 1   # 66 whole, 56 §4, 15 §7.16, 08 §§2-5, 07, 25, decision(s) 2026-11-24, interfaces/README.md
print(f"row 1 units {row1}; row 2 units {row2} without compile.ts, {row2 + 1} with it (a code file named in column 2)")
dec = show("docs/decisions.md")
print("2026-11-24 decisions naming note 25 / theory/25:",
      [h for h in re.findall(r"^## (2026-11-24: .+)$", dec, re.M)
       if re.search(r"theory/25|note 25", re.search(r"^## " + re.escape(h) + r"\n.*?(?=^## )", dec, re.M | re.S).group(0))])
b08 = show(doc(r"brainstorm/08-")).split("\n")
print("brainstorm 08: banner line", next(i for i, l in enumerate(b08, 1) if "Superseded in part" in l),
      "; its ## headings at", [(i, l) for i, l in enumerate(b08, 1) if l.startswith("## ")][:3])

# 2. R5 (d): does 102's U1 definition contain the name of an A3 instance?
n102 = show(doc(r"theory/102-open-problem"))
dom = re.search(r"^## Domain\n(.*?)^## ", n102, re.M | re.S).group(1)
insts = [r.split(" | ")[0].lstrip("| ").strip() for r in dom.split("\n") if r.startswith("| ") and not r.startswith("| Instance") ]
u1 = re.search(r"^\| U1 \| .*?\| (Under the fidelity.*?) \| ", n102, re.M).group(1)
print("102 A3 instance names:", insts)
print("U1 definition contains an instance name:", [i for i in insts if i in u1], "; 'mul.fact instance' in it:", "mul.fact instance" in u1)
for f in ("pick-fixed-ports", "regime-l-terminal-value"):
    print(f, "A3 instance names:", [i["name"] for i in json.loads(show(f"docs/ask-drafts/{f}.json"))["steps"]["A3"]["instances"]])

# 3. R2: operating-point rows whose source is neither a code/script path nor quotable prose
print("102's bank row source:", re.search(r"^\| bank \| operating point \|.*\| ([^|]+) \|$", n102, re.M).group(1).strip())
print("lesson-refusal-cap operating point source:",
      [i["source"] for i in json.loads(show("docs/ask-drafts/lesson-refusal-cap.json"))["steps"]["A2"]["inputs"] if i["kind"] == "operating point"])

# 4. A7's text still gives the question's domain as A3's
ra = show("docs/research-asks.md")
print("A7 says '- its domain (A3);':", "- its domain (A3);" in re.search(r"^### A7\..*?(?=^### )", ra, re.M | re.S).group(0))

# 5. research-question-quality.md has a '## Regrades' section?
print("'## Regrades' in research-question-quality.md:", "\n## Regrades\n" in show("docs/reviews/research-question-quality.md"))

# 6. R7 and the stored drafts: the cited, deleted draft and the A1-only drafts
print("coin-incentive-strength.json on", rev, ":", "docs/ask-drafts/coin-incentive-strength.json" in ls("docs/ask-drafts/"))
print("  added/deleted in:", git("log", "--format=%h %s", rev, "--", "docs/ask-drafts/coin-incentive-strength.json").strip().split("\n"))
print("  cited by:", sorted({p for p in ls("docs/") if p.endswith(".md") and "coin-incentive-strength" in show(p)}))
for f in ("puzzle-set-standard", "pick-star-size-bound"):
    print(f, "stored steps:", list(json.loads(show(f"docs/ask-drafts/{f}.json"))["steps"]))

# 7. ask.py's exits: which save the draft
ask = show("procedure/ask.py")
for k in ("A2 exit", "A3 exit", "A4 exit", "A5 exit", "A6 exit"):
    i = ask.find(k)
    print(f"{k}: present {i >= 0}; save() in the 400 chars before: {'save(' in ask[max(0, i - 400):i]}")
