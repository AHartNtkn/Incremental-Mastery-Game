#!/usr/bin/env python3
"""Reproduce the figures of theory review 6 of note 105 (round 3, reader B).

    python3 -I docs/reviews/theory/105-usable-answers-review-6-check.py [commit]

Reads git objects only (default commit 45615ece, round 3 on main). Prints:
  1. R5 (d)'s refusal "a definition that contains the name of an A3 instance", applied to
     note 102's U1 definition and its A3 instance names as sent;
  2. R1's unit count for CLAUDE.md's row "Build a teaching interface or skill module", entry by
     entry, by the counting rule note 105 §4 and R1 state;
  3. every deletion under docs/ask-drafts/ in the history, and what the record says of it
     (note 85's withdrawal; the superseded banner on the decision that cites the draft);
  4. note 105's own keyword_sections.py, run on the commit's files (its §4 figures).
"""
import re, subprocess, sys, tempfile, pathlib

C = sys.argv[1] if len(sys.argv) > 1 else "45615ece"


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True).stdout


def show(path):
    return git("show", f"{C}:{path}")


# 1. R5 (d) on note 102 as sent
n102 = show("docs/theory/102-open-problem-pick-law-objective.md")
dom = n102.split("## Domain", 1)[1].split("## What Claude derived", 1)[0]
insts = [r.split("|")[1].strip() for r in dom.splitlines()
         if r.startswith("| ") and not r.startswith("| Instance")]
q1 = re.search(r"\*\*Q1\.\*\* \(U1\) Determine (.*?), on the domain above", n102, re.S).group(1)
print("1. note 102's A3 instance names:")
for i in insts:
    print(f"   {i!r}: in U1's definition: {i in q1}")
print(f"   U1's definition mentions 'mul.fact': {'mul.fact' in q1}; refused by an exact-name test: "
      f"{any(i in q1 for i in insts)}")

# 2. R1's count for row "Build a teaching interface or skill module"
def h2(path):
    return len(re.findall(r"^## ", show(path), re.M))

dec = show("docs/decisions.md")
d25 = sorted({h for h, body in re.findall(r"^(## 2026-11-24[^\n]*)\n(.*?)(?=^## |\Z)", dec, re.M | re.S)
              if re.search(r"theory/25|note 25", body)})
row2 = [
    ("note 66 (whole document; 'the interfaces stage' is no heading)", h2("docs/theory/66-tools-as-the-only-write-path-resolution.md")),
    ("note 56 §4", 1),
    ("interfaces/src/engine/compile.ts (a code file: one unit)", 1),
    ("note 15 §7.16", 1),
    ("brainstorm 08 §§2-5", 4),
    ("brainstorm 07 (whole document)", h2("docs/brainstorm/07-composing-skill-interfaces.md")),
    ("note 25 (whole document)", h2("docs/theory/25-interface-composition-resolution.md")),
    ("interfaces/README.md (no '## ': one unit)", max(1, h2("interfaces/README.md"))),
]
print("2. row 'Build a teaching interface or skill module':")
for k, v in row2:
    print(f"   {v:3d}  {k}")
base = sum(v for _, v in row2)
print(f"   2026-11-24 decisions whose body names theory/25 or note 25: {d25}")
print(f"   total without any decision: {base}; with 'Rules for composed skill tests' only: {base + 1}; "
      f"with every entry above: {base + len(d25)}")
print(f"   note 38's '## ' sections (row 'Turn sampled problems'): {h2('docs/theory/38-hands-on-task-resolution.md')}")

# 3. deletions under docs/ask-drafts/
print("3. deletions under docs/ask-drafts/ (all history):")
log = git("log", C, "--diff-filter=D", "--name-status", "--format=@%h %s", "--", "docs/ask-drafts/")
print("   " + (log.strip().replace("\n", "\n   ") or "none"))
n85 = show("docs/theory/85-coin-parameters-from-the-balance-objective-resolution.md")
m = re.search(r"The draft `docs/ask-drafts/coin-incentive-strength.json` is\s+withdrawn[^.]*\.", n85)
print(f"   note 85: {m.group(0) if m else 'no withdrawal sentence'}")
for h, body in re.findall(r"^(## [^\n]*)\n(.*?)(?=^## |\Z)", dec, re.M | re.S):
    if "coin-incentive-strength" in body:
        print(f"   cited by decision {h[3:]!r}; superseded banner: {'**Superseded**' in body[:600]}")

# 4. note 105's keyword script on the commit's tree
with tempfile.TemporaryDirectory() as t:
    subprocess.run(f"git archive {C} docs | tar -x -C {t}", shell=True, check=True)
    out = subprocess.run([sys.executable, "-I", f"{t}/docs/theory/105-measurements/keyword_sections.py"],
                         capture_output=True, text=True).stdout
print("4. keyword_sections.py at the commit:")
print("   " + out.strip().replace("\n", "\n   "))
