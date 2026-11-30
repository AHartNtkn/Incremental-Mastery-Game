#!/usr/bin/env python3
"""Theory review 13 of note 105: reproduce the quotes and the small tables this review uses.

    python3 -I docs/reviews/theory/105-usable-answers-review-13-check.py [<commit>]

Reads only git objects at <commit> (default c6bfcd3a, the reviewed commit). Writes nothing.
"""
import itertools, json, random, re, subprocess, sys

ROOT = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True).stdout.strip()
git = lambda *a: subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True).stdout
rev = sys.argv[1] if len(sys.argv) > 1 else "c6bfcd3a"
show = lambda p: git("show", f"{rev}:{p}")
norm = lambda t: re.sub(r"\s+", " ", t)
has = lambda text, s: s in norm(text)

n105 = show("docs/theory/105-usable-answers-resolution.md")
n104 = show("docs/theory/104-ordered-pick-objective-resolution.md")
n102 = show("docs/theory/102-open-problem-pick-law-objective.md")
n95 = show("docs/theory/95-puzzle-set-objective-resolution.md")
asks = show("docs/research-asks.md")
dec = show("docs/decisions.md")

def quote(label, text, s):
    print(f"[{'ok' if has(text, s) else 'MISSING'}] {label}: {s!r}")

print("# 1. B1: R6's classes are defined over readings; the operating point's contexts are not named")
quote("105 R6 beats", n105, "one **beats** the other (strictly better on every reading)")
quote("105 R6 reading", n105, "A reading is a value of each input within its sourced range")
quote("105 R6 weak refused", n105, "Two undominated options where one is at least as good on every reading and better on one")
quote("105 R6 weak reason", n105, "maximin can tie such a pair, so dropping it needs a source the note does not have")
quote("105 R6 why", n105, "of the stored drafts and sent asks, only 102 reaches a refused case")
print("R6 mentions 'context':", "context" in n105.split("### R6")[1].split("### R7")[0])

print("\n# 2. B1: the stored comparisons are better at some contexts and equal at the rest")
quote("104 §4 step 5", n104, "Each narrower option is strictly below it at the contexts §1 gives")
quote("104 §4 step 5", n104, "and above it nowhere")
quote("104 §4 decision", n104, "**Decision (when this note passes review).** At single-input and bounded ports, (H)")
quote("104 §5 hand-on", n104, "It is handed on to the research-asks construction (review 5 S5), which is being amended by note 105.")
quote("104 §5", n104, "(H) is below (H*) at 44 types, 1,040 of the 1,086 bank contexts with a populated `*` port.")
quote("102 A4", n102, "both accept the same acts wherever S commits, and option 2 also commits the 147 repeated-input steps S refuses")
for slug in ["carrier-per-act", "lesson-refusal-cap", "pick-fixed-ports", "pick-reading",
             "pick-set-or-ordered", "pick-star-ports", "regime-l-terminal-value"]:
    s = json.loads(show(f"docs/ask-drafts/{slug}.json"))["steps"]
    ev = " ".join(e["value"] for e in s["A4"]["evaluations"].values())
    weak = any(w in ev for w in ("higher at no context", "below (H*) at", "Below (H2) at", "rises strictly with L",
                                 "Fails rule 7(a) at 1,142"))
    print(f"   {slug}: stored verdict {s['A4']['verdict']}; per-context 'better at some, equal at the rest': {weak}")

print("\n# 3. B1: weak dominance never makes the dominated act the only optimum (Milnor's four criteria)")
random.seed(13)
def crit(acts):
    n = len(acts[0]); out = {}
    out["laplace"] = [sum(a) / n for a in acts]
    out["maximin"] = [min(a) for a in acts]
    out["hurwicz.5"] = [0.5 * min(a) + 0.5 * max(a) for a in acts]
    best = [max(a[j] for a in acts) for j in range(n)]
    out["-maxregret"] = [-max(best[j] - a[j] for j in range(n)) for a in acts]
    return out
bad = 0; ties = 0
for _ in range(20000):
    n = random.randint(2, 4)
    y = [random.randint(0, 5) for _ in range(n)]
    x = [v + random.choice([0, 0, 1]) for v in y]
    if x == y: continue
    others = [[random.randint(0, 6) for _ in range(n)] for _ in range(random.randint(0, 2))]
    for name, v in crit([x, y] + others).items():
        if v[1] > v[0]: bad += 1
        if v[1] == v[0] == max(v): ties += 1
print(f"tables with Y strictly preferred to X under some criterion: {bad}; with X and Y both optimal (a tie): {ties}")

print("\n# 4. B2: A4's artefact has three pairwise classes; the weak case has none")
quote("105 R6 mechanism", n105, "A4's artefact gives each pair's class at the operating point and, for \"beats\", the winner with the derivation")
quote("105 R6 third exit", n105, "exactly two undominated classes, and the status quo is in one of them. Go on to A5")
quote("105 R6 weak", n105, "No answer can select the other, so A6 already refuses the unknown")

print("\n# 5. E1: options excluded by a constraint have no class")
quote("102 A4", n102, "Options 3 and 4 are excluded")
quote("lesson-refusal-cap", json.dumps(json.loads(show("docs/ask-drafts/lesson-refusal-cap.json"))), "excluded by the finiteness constraint")
quote("pick-fixed-ports", json.dumps(json.loads(show("docs/ask-drafts/pick-fixed-ports.json"))), "Fails rule 7(a)")

print("\n# 6. E2: learner ranges")
quote("105 R6", n105, "A range of a quantity describing learners enters as note 46 R3 and the note applying it state, as today; R6 does not change how.")
quote("105 R6 residual", n105, "**Residual.** Whether each pairwise class is right (D5; 100 r14 F1; 104 r2 F1; 104 r4 F1's premise). R8's readers check it.")

print("\n# 7. E3 (review 12 S3): references to the withdrawn draft")
quote("decision (note 95) Governs", dec, "docs/ask-drafts/puzzle-set-standard.json")
quote("note 95 status", n95, "This settles the A2 exit of the ask draft `docs/ask-drafts/puzzle-set-standard.json`")
quote("105 §7", n105, "`puzzle-set-standard` is withdrawn by this note, in the commit that adopts it")
print("105 §7 says the references are repointed:", "repoint" in n105 or "points both" in n105)

print("\n# 8. E4 (review 11 E5): A5 and A6's several-unknown sentences")
quote("research-asks A5", asks, "\"Exists, is finite and is attained\" is three")
quote("research-asks A6", asks, "With several unknowns, the rows follow A5's order.")
quote("105 R6 third exit", n105, "Go on to A5 with one unknown for the pair.")
