#!/usr/bin/env python3
"""Reproduce the quotes and the one computation of theory review 22 of note 105 (round 11, reader B).

    python3 -I docs/reviews/theory/105-usable-answers-review-22-check.py [commit]

Reads git objects only (default commit 13f32ffe, round 11 on main). Prints:
  1. R8 brief 4 beside the several-unknown sentences of research-asks.md A5 and A6 that round 11
     keeps, ask.py's A5 and A6 parsers (one unknown per unseparated pair, each row selecting one
     option of its pair, not-determined on the status quo), R5 (c), and the round-10 section 7
     sentence that struck those sentences and routed R5 (c)'s splits, with whether that sentence
     is in note 105 or note 111 at the commit; then, over three pairwise unseparated options
     with one unknown per pair, the answer combinations whose rows disagree and whose
     not-determined row lands on an option another determined row beats (B1);
  2. every use of "reading" in note 105 at the commit, R6's round-10 definition (now only in
     note 111), review 4 S4 and review 18 E2, and brief 5 at rounds 10 and 11 (B2);
  3. which stored drafts reach A5 (live instances);
  4. the editorial items' quotes (E1 to E5).
"""
import itertools, json, re, subprocess, sys

C = sys.argv[1] if len(sys.argv) > 1 else "13f32ffe"
R10 = "eb466178"
NOTE = "docs/theory/105-usable-answers-resolution.md"
N111 = "docs/theory/111-a4-comparison-exits-resolution.md"
N109 = "docs/theory/109-held-status-quo-resolution.md"
REV = "docs/reviews/theory/105-usable-answers-review-{}.md"


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True).stdout


def show(path, c=C):
    return git("show", f"{c}:{path}")


def find(text, pat, width=300, label=""):
    m = re.search(pat, text, re.S)
    if not m:
        print(f"    {label}NOT FOUND:", pat)
        return False
    print(f"    {label}…" + text[m.start():m.end() + width].replace("\n", " ") + "…")
    return True


note, n111, n109 = show(NOTE), show(N111), show(N109)
note10 = show(NOTE, R10)
asks, askpy = show("docs/research-asks.md"), show("procedure/ask.py")

print("1. B1: brief 4 against the several-unknown sentences round 11 keeps")
find(note, r"4\. \*\*Outcomes\.\*\*", 260)
find(asks, r"\*\*One quantity each\.\*\*", 120)
find(asks, r"With several unknowns", 60)
find(askpy, r"exactly one unknown per unseparated comparison", 0)
find(askpy, r"each side of \{u\['id'\]\}'s cut selects one of its compared options", 0)
find(askpy, r"not determined \(a bound that straddles the cut, or a partial answer\)", 40)
find(note, r"- \(c\) Each unknown names the components", 220)
s10 = "a pair split by R5 (c) into components whose mixed settings give more than two undominated classes is held under R6 case 5"
print("    round 10 section 7:"); find(note10, r"A5's sentence .'Exists", 520)
print("    that sentence in note 105 at", C, ":", s10 in note, "; in note 111:", s10 in n111)
print("    'conjoins' in note 105:", "conjoin" in note, "; in note 111:", "conjoin" in n111)
print("    note 111 Governs:"); find(n111, r"Governs:", 230)
# Three options S (status quo), X, Y pairwise unseparated: one unknown per pair, rows as ask.py builds them.
opts, pairs = ["S", "X", "Y"], [("S", "X"), ("S", "Y"), ("X", "Y")]
disagree = d4 = alone_ok = cells = 0
for ans in itertools.product(["first", "second", "nd"], repeat=3):
    acts, beaten = [], set()
    for (a, b), r in zip(pairs, ans):
        if r == "nd":
            acts.append("S")
        else:
            w, l = (a, b) if r == "first" else (b, a)
            acts.append(w); beaten.add(l)
    disagree += len(set(acts)) > 1
    d4 += "nd" in ans and "S" in beaten
print(f"    27 answer combinations: rows disagree in {disagree}; a not-determined row lands on S while a"
      f" determined row beats S in {d4}")
for order in itertools.permutations(opts):  # each true order of the three options
    best = order[0]
    for a, b in pairs:
        w = a if order.index(a) < order.index(b) else b
        cells += 1; alone_ok += (w == best)
print(f"    cells whose selection is the act on the true order (brief 4, 'from the cell's value alone'):"
      f" {alone_ok} of {cells}; a cell that selects X is wrong whenever Y beats X")

print("\n2. B2: 'reading' in note 105, and the term's definition")
for m in re.finditer(r"[^.]{0,90}\breadings?\b[^.]{0,90}", note):
    print("    -", m.group(0).strip().replace("\n", " "))
find(n111, r"\*\*Readings\.\*\*", 330, "note 111: ")
find(n111, r"\*\*At one reading\.\*\*", 200, "note 111: ")
find(show(REV.format(4)), r"\*\*S4\.\*\*", 230, "review 4: ")
find(show(REV.format(18)), r"\*\*E2\. Neither R8 brief 5", 200, "review 18: ")
find(note10, r"5\. \*\*Comparisons\.\*\*", 520, "round 10: ")
find(note, r"5\. \*\*Comparisons\.\*\*", 520, "round 11: ")

print("\n3. Stored drafts and the furthest step each reached")
for f in sorted(git("ls-tree", "--name-only", C, "docs/ask-drafts/").split()):
    if f.endswith(".json"):
        st = json.loads(show(f))["steps"]
        print(f"    {f.split('/')[-1]}: {sorted(st)}; A4 verdict {st.get('A4', {}).get('verdict')}")

print("\n4. Editorial")
find(note, r"The drafts of note 104's later rounds", 200, "E1: ")
find(note, r"- \(b\) For each component", 230, "E2: ")
find(note, r"\*\*Status:\*\*", 330, "E2 status: ")
find(note, r"\| R6 \(note 111\)", 140, "E3: ")
find(note, r"### R3\.", 700, "E3 R3: ")
for pat in [r"This is the route R6 case 5 takes first", r"R6 case 5 changes when this note is settled",
            r"more than two undominated classes, pairwise unseparated"]:
    find(n109, pat, 60, "E4 note 109: ")
find(show(REV.format(19)), r"\"The question\" lists", 300, "E4 review 19: ")
find(note, r"what follows a D4 finding", 40, "E5: ")
print("    note 111 mentions brief 5 or an ask failed on D4:", "brief 5" in n111 and "D4 finding" in n111)
