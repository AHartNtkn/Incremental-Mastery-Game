#!/usr/bin/env python3
"""Reproduce the figures of theory review 4 of note 105 (round 2, reader B).

    python3 -I docs/reviews/theory/105-usable-answers-review-4-check.py [commit]

Reads git objects only (default commit 95931b49, the one note 105 counts at; the drafts and
CLAUDE.md are read at HEAD). Prints:
  1. numbered theory notes from 68 on containing "A4", and those mentioning ask.py;
  2. 2026-11-30 decisions whose text cites research-asks A4 or a derivation;
  3. §4's keyword search (sections split at '## ' and '### '), and whether 104's terms hit
     decision 2026-11-24 "Rules for composed skill tests" and note 25 C3;
  4. the documents named by CLAUDE.md's rows for 102 and 104, their '## ' counts, and which
     references in those rows are links;
  5. each ask draft's stored steps and A4 verdict.
"""
import json, re, subprocess, sys

C = sys.argv[1] if len(sys.argv) > 1 else "95931b49"


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True).stdout


def show(path, c=C):
    return git("show", f"{c}:{path}")


files = git("ls-tree", "-r", "--name-only", C, "docs/").split()

# 1
a4, askpy = [], []
for f in files:
    m = re.match(r"docs/theory/(\d+)-.*\.md$", f)
    if m and int(m.group(1)) >= 68:
        t = show(f)
        if "A4" in t:
            a4.append(f.split("/")[-1][:30])
            if "ask.py" in t:
                askpy.append(m.group(1))
print(f"1. notes >= 68 with A4: {len(a4)} (with ask.py: {len(askpy)}: {askpy})")
print("   note 105 itself is among them:", any(x.startswith("105-") for x in a4))

# 2
dec = show("docs/decisions.md")
parts = re.split(r"^(## .*)$", dec, flags=re.M)
print("2. 2026-11-30 decisions citing A4 / a derivation / a draft:")
for i in range(1, len(parts), 2):
    h, b = parts[i], parts[i + 1]
    if "2026-11-30" in h:
        tags = [k for k in ("A4", "derivation", "ask-drafts", "A2 exit") if k in b]
        if tags:
            print("  ", h[:95], tags)

# 3
T102 = ["pick", "operand group", "gesture", "instrument", "binding", "convention", "careful teacher", "order"]
T104 = ["pick law", "binding", "operand group", "padding", "functional foil", "sourced convention",
        "declared convention", "ItemView", "bindings.py", "wrong act", "port symmetr"]
corpus = [f for f in files if f in ("docs/decisions.md", "docs/principles.md")
          or re.match(r"docs/theory/\d+-.*\.md$", f) or (f.startswith("docs/vision/") and f.endswith(".md"))]
texts = {f: show(f) for f in corpus}
for name, T in (("102", T102), ("102 without 'order'", T102[:-1]), ("104", T104)):
    n, fs = 0, set()
    for f, t in texts.items():
        for s in re.split(r"^(?=#{2,3} )", t, flags=re.M):
            if any(x.lower() in s.lower() for x in T):
                n += 1; fs.add(f)
    print(f"3. {name}: {n} sections in {len(fs)} files (note 105 §4: 592/96, 353/84, 174/56)")
for s in re.split(r"^(?=## )", texts["docs/decisions.md"], flags=re.M):
    if "composed skill tests" in s.split("\n")[0]:
        print("   104 terms in 'Rules for composed skill tests':", [x for x in T104 if x.lower() in s.lower()])
t25 = texts[[f for f in corpus if re.match(r"docs/theory/25-", f)][0]]
for s in re.split(r"^(?=## )", t25, flags=re.M):
    if s.startswith("## C3"):
        print("   104 terms in note 25 C3:", [x for x in T104 if x.lower() in s.lower()])

# 4
claude = git("show", "HEAD:CLAUDE.md")
for task in ("Turn sampled problems into game tasks", "Build a teaching interface or skill module"):
    row = next(l for l in claude.split("\n") if l.startswith("| " + task))
    links = re.findall(r"\[([^\]]*)\]\(([^)]*)\)", row)
    print(f"4. row '{task}': links {[(a, b) for a, b in links]}")
    plain = re.sub(r"\[[^\]]*\]\([^)]*\)", "<link>", row.split("|")[2])
    print("   unlinked text:", plain.strip()[:300])
for f in ("docs/theory/38-hands-on-task-resolution.md", "docs/theory/66-tools-as-the-only-write-path-resolution.md",
          "docs/brainstorm/07-composing-skill-interfaces.md", "docs/theory/25-interface-composition-resolution.md",
          "interfaces/README.md", "docs/brainstorm/08-building-teaching-interfaces.md",
          "docs/theory/56-correct-by-construction-resolution.md", "procedure/README.md"):
    print(f"   {len(re.findall(r'^## ', show(f, 'HEAD'), re.M)):3d} '## ' sections  {f}")
print("   decision heading for 'problems are hands-on tasks':",
      [h for h in re.findall(r"^## (.*)$", git("show", "HEAD:docs/decisions.md"), re.M) if "hands-on" in h])

# 5
for f in sorted(x for x in git("ls-tree", "--name-only", "HEAD", "docs/ask-drafts/").split() if x.endswith(".json")):
    d = json.loads(show(f, "HEAD"))
    print(f"5. {f.split('/')[-1]:30s} steps {list(d['steps'])} A4 verdict {d['steps'].get('A4', {}).get('verdict')}")
