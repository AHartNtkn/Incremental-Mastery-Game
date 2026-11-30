#!/usr/bin/env python3
"""Theory review 7 of note 105: reproduce the figures and quotes this review uses.

    python3 -I docs/reviews/theory/105-usable-answers-review-7-check.py [<commit>]

Reads only git objects at <commit> (default 180242f0, the reviewed commit). Writes nothing.
"""
import json, re, subprocess, sys

ROOT = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True).stdout.strip()
git = lambda *a: subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True).stdout
rev = sys.argv[1] if len(sys.argv) > 1 else "180242f0"
show = lambda p: git("show", f"{rev}:{p}")
ls = lambda d: git("ls-tree", "-r", "--name-only", rev, d).split()
doc = lambda pat: next(p for p in ls("docs/") if re.search(r"^docs/(theory|brainstorm)/" + pat.split("/", 1)[1], p))
h2 = lambda t: len(re.findall(r"^## ", t, re.M))
has = lambda text, s: s in re.sub(r"\s+", " ", text)

# 1. R1's counts: row 1 = 11, row 2 = 34, 104 = 45
n = {k: h2(show(doc(p))) for k, p in {"38": r"theory/38-hands-on-task-res", "66": r"theory/66-", "07": r"brainstorm/07-",
                                       "25": r"theory/25-interface-composition-res"}.items()}
n["interfaces/README.md"] = h2(show("interfaces/README.md"))
print("## sections:", n, "(interfaces/README.md with none is one unit)")
row1 = 1 + 1 + n["38"] + 1                      # decision, 15 §7.18, resolution of 38, procedure/README.md step 5
row2 = n["66"] + 1 + 1 + 1 + 4 + 1 + n["07"] + n["25"] + 1 + 1   # 66, 56 §4, compile.ts, 15 §7.16, 08 §§2-5, banner, 07, 25, decision, interfaces/README
print(f"row 1 {row1}; row 2 {row2}; 104 {row1 + row2}")

# 2. Drafts that hold only A1, and the notes that cite them as exits
for p in ls("docs/ask-drafts/"):
    if p.endswith(".json"):
        steps = list(json.loads(show(p))["steps"])
        if steps == ["A1"]:
            slug = p.split("/")[-1][:-5]
            cited = [q for q in ls("docs/theory/") if q.endswith(".md") and slug in show(q)]
            print("A1 only:", slug, "cited by", cited)
n105 = show(doc(r"theory/105-usable"))
sec7 = n105.split("## 7. Migration")[1].split("## 8.")[0]
print("§7 names carry-learning-cost:", "carry-learning-cost" in sec7, "| §1 names it:", "carry-learning-cost" in n105)
n81 = show(doc(r"theory/81-learning-cost"))
print("note 81 says it exits at A2:", has(n81, "(`docs/ask-drafts/carry-learning-cost.json`), and it exits at A2"))

# 3. R6's source: note 46 R3's scope, and the two decisions it cites
n46 = show(doc(r"theory/46-the-learning"))
print("note 46 R3:", re.search(r"\*\*R3\..*?(?=\n- \*\*R4)", n46, re.S).group(0).replace("\n", " "))
dec = show("docs/decisions.md")
print("quitting decision says 'minimax relative regret':", has(dec, "use the finite retention payoff and minimax relative regret"))
print("three-tries decision: second exit by minimax regret:",
      has(dec, "separates the options under minimax regret in bias, attained only at three tries per site. Ask construction A4's second exit: decide, no ask sent."))

# 4. Note 68 §5: t = 2 and t = 3 are not ordered on every law of the declared range
n68 = show(doc(r"theory/68-lesson-refusal"))
for s in ["Some law in the range encodes the unit only at a third try.",
          "In laws where the third try adds nothing, its regret against t = 2 is the",
          "**The derivation separates the options.** A4's second exit applies:",
          "The status quo (unbounded) is excluded"]:
    print("note 68 holds:", repr(s[:60]), has(n68, s))
r6 = n105.split("### R6.")[1].split("### R7.")[0]
print("R6 runs note 68's case:", "68" in r6.split("**On the cases.**")[1].split("**Residual")[0])
print("R6's case 4 calls its landing 'the third exit':", "(the third exit)" in r6)
asks = show("docs/research-asks.md")
print("A4's own third exit is 'Some options remain unseparated':", has(asks, "**Some options remain unseparated.** Go on to A5."))

# 5. R6 case 1 on note 104 §5: every option strictly ordered, so none is undominated
n104 = show(doc(r"theory/104-ordered-pick"))
print("104 §5: options strictly ordered:", has(n104, "every option's information is finite and the options are strictly ordered"))

# 6. R7: the removal rule has no mechanism and no residual
r7 = n105.split("### R7.")[1].split("### R8.")[0]
print("R7 residual names a removal outside send or a withdrawal:", "removed" in r7.split("**Residual.**")[1] or "delet" in r7.split("**Residual.**")[1])
