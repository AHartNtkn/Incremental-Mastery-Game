#!/usr/bin/env python3
"""Theory review 11 of note 105: reproduce the quotes and the small tables this review uses.

    python3 -I docs/reviews/theory/105-usable-answers-review-11-check.py [<commit>]

Reads only git objects at <commit> (default f5f4eb55, the reviewed commit). Writes nothing.
"""
import itertools, json, re, subprocess, sys

ROOT = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True).stdout.strip()
git = lambda *a: subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True).stdout
rev = sys.argv[1] if len(sys.argv) > 1 else "f5f4eb55"
show = lambda p: git("show", f"{rev}:{p}")
norm = lambda t: re.sub(r"\s+", " ", t)
has = lambda text, s: s in norm(text)

n105 = show("docs/theory/105-usable-answers-resolution.md")
asks = show("docs/research-asks.md")
askpy = show("procedure/ask.py")
dec = show("docs/decisions.md")

def quote(label, text, s):
    print(f"[{'ok' if has(text, s) else 'MISSING'}] {label}: {s!r}")

print("# 1. B1: the narrowing route of R6's fourth case, and what A1 and R5 (b) require")
quote("105 R6 case 4", n105, "or by an ask on one pair whose answer drops an option, after which A4 is run again")
quote("105 R6 third exit", n105, "Go on to A5 with one unknown for that pair.")
quote("105 R5 (b)", n105, "each is set by some option or excluded with a source")
quote("105 R5 (c)", n105, "any other difference is split out, by adding the mixed settings as options, so that A4 compares them")
quote("ask.py A1", askpy, 'need(a.get("status_quo") in a["options"], "A1: the status quo must be one of the options")')
quote("105 R6 mechanism", n105, "The tool computes the closure, drops dominated options, merges ties, and computes the exit")

print("\n# 2. B1: two open components give four undominated settings (R5 (a), (c); R6's dominance)")
# components a in {a1, a2}, b in {b1, b2}; the objective adds an unknown effect of each change.
# A reading fixes the sign of each effect; every sign pair is within the declared range.
settings = list(itertools.product(["a1", "a2"], ["b1", "b2"]))
readings = list(itertools.product([-1, 1], [-1, 1]))
val = lambda s, r: r[0] * (s[0] == "a2") + r[1] * (s[1] == "b2")
def dominates(x, y):
    vx, vy = [val(x, r) for r in readings], [val(y, r) for r in readings]
    return all(p >= q for p, q in zip(vx, vy)) and any(p > q for p, q in zip(vx, vy))
undom = [s for s in settings if not any(dominates(t, s) for t in settings if t != s)]
print("undominated settings:", undom, "->", len(undom), "classes: R6's fourth case, no ask")

print("\n# 3. E1: weak dominance and maximin (the 'Why' sentence)")
quote("105 R6 Why", n105, "Dominance needs no convention: every criterion Milnor compares rejects a dominated act")
quote("105 R6 weak case", n105, "Dominance here includes the weak case (equal on some readings)")
X, Y = (1, 5), (1, 3)
print(f"X={X} weakly dominates Y={Y}; maximin values {min(X)} and {min(Y)}: tied, so maximin does not reject Y")

print("\n# 4. E2: the aggregated range's option set and A1's options (note 68's draft)")
quote("105 R6 learner bullet", n105, "names in its row the form of the minimax (maximin, minimax regret, minimax relative regret) and the option set the regret is taken against, each with a source")
quote("105 R6 note 68", n105, "aggregated by minimax regret over the tries-per-site options, the form its decision names")
d = json.loads(show("docs/ask-drafts/lesson-refusal-cap.json"))["steps"]
print("lesson-refusal-cap A1 options:")
for o in d["A1"]["options"]:
    print("   ", o)
row = [i for i in d["A2"]["inputs"] if i["name"] == "encoding class"][0]
print("its 'encoding class' row kind:", row["kind"], "| names a form:", any(w in row["value"] for w in ("regret", "maximin")))
quote("three-tries decision", dec, "separates the options under minimax regret in bias, attained only at three tries per site")
n68 = show("docs/theory/68-lesson-refusal-bound-resolution.md")
quote("note 68 §5 (its form, unsourced in §5)", n68, "The minimax regret is attained only at **t = 3**")
quote("note 68 §4 (two forms tie there)", n68, "Maximin and minimax regret then tie every finite N")

print("\n# 5. E3: how the parser would know a row is an aggregated range")
m = re.search(r'"kind": "([^"]+)"', askpy)
print("A2 row kinds in ask.py:", m.group(1) if m else None)
quote("105 R6 mechanism", n105, "A2's parser refuses an aggregated-range row that names no form or option set.")

print("\n# 6. E4: A5 and A6 sentences for several unknowns, which one unknown per ask leaves without use")
quote("research-asks A5", asks, "\"Exists, is finite and is attained\" is three unknowns, ordered by which options depend on them.")
quote("research-asks A6", asks, "With several unknowns, the rows follow A5's order.")
sec7 = n105.split("## 7. Migration")[1].split("## 8.")[0]
print("§7 names A5's several-unknowns sentence:", "three unknowns" in sec7, "| A6's:", "several unknowns" in sec7)

print("\n# 7. Earlier findings: quotes for the resolutions recorded")
for s in ["comparison that decides is the one at the operating point",
          "At the operating point every option's objective value is infinite",
          "More than two undominated classes.** No ask is built.",
          "whose **Governs** line names the draft's slug",
          "A9's action for it is to apply note N's rule when N is adopted",
          "maps to the status quo option (A6)",
          "`puzzle-set-standard` is withdrawn by this note, in the commit that adopts it (owner: this note's thread)",
          "`note.py new` numbers it"]:
    quote("105", n105, s)
quote("note 95's decision governs the draft", dec, "docs/ask-drafts/puzzle-set-standard.json")
