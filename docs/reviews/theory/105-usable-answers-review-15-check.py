#!/usr/bin/env python3
"""Theory review 15 of note 105: reproduce the quotes and the small tables this review uses.

    python3 -I docs/reviews/theory/105-usable-answers-review-15-check.py [<commit>]

Reads only git objects at <commit> (default ca73635f, the reviewed commit). Writes nothing.
"""
import itertools, json, re, subprocess, sys

ROOT = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True).stdout.strip()
git = lambda *a: subprocess.run(["git", *a], cwd=ROOT, capture_output=True, text=True).stdout
rev = sys.argv[1] if len(sys.argv) > 1 else "ca73635f"
show = lambda p: git("show", f"{rev}:{p}")
norm = lambda t: re.sub(r"\s+", " ", t)
has = lambda text, s: s in norm(text)

n105 = show("docs/theory/105-usable-answers-resolution.md")
r6 = n105.split("### R6")[1].split("### R7")[0]
n104 = show("docs/theory/104-ordered-pick-objective-resolution.md")
asks = show("docs/research-asks.md")
claude = show("CLAUDE.md")
rv = lambda i: show(f"docs/reviews/theory/105-usable-answers-review-{i}.md")
DRAFTS = ["carrier-per-act", "lesson-refusal-cap", "pick-fixed-ports", "pick-reading",
          "pick-set-or-ordered", "pick-star-ports", "regime-l-terminal-value"]
draft = lambda s: json.loads(show(f"docs/ask-drafts/{s}.json"))["steps"]

def quote(label, text, s):
    print(f"[{'ok' if has(text, s) else 'MISSING'}] {label}: {s!r}")

def undominated(acts):
    """Weak (Pareto) dominance over the readings; returns the indices of undominated acts."""
    dom = lambda x, y: all(a >= b for a, b in zip(x, y)) and any(a > b for a, b in zip(x, y))
    return [i for i, y in enumerate(acts) if not any(dom(x, y) for x in acts)]

print("# 1. B1: R6 makes every context of the operating point a reading, whatever the objective's text")
quote("R6 reading", r6, "A reading is one context of the operating point (each context the operating-point instance holds")
quote("R6 pairs", r6, "one **dominates** the other (at least as good on every reading and better on at least one)")
quote("R6 why", r6, "Reading \"better\" across contexts is what the stored comparisons do")
quote("A4 second exit", asks, "**The derivation separates the options.** Decide")
quote("CLAUDE.md rule 11", claude, "or if the derivation already decides")
quote("104 evidence row", n104, "ranks templates by their least e under the ranking law")
for s in DRAFTS:
    rows = draft(s)["A2"]["inputs"]
    obj = [r["name"] for r in rows if r["kind"] == "objective"]
    print(f"   {s}: objective rows {obj}")
print("   toy: objective = least e over two contexts (rule 11's form)")
X, Y = (0.5, 0.9), (0.6, 0.6)
print(f"   X={X} Y={Y}: undominated per context {undominated([X, Y])} (both, so 'unseparated');"
      f" least e X={min(X)} Y={min(Y)}: the objective separates them, Y")

print("\n# 2. B2: the second exit with an infinite family")
quote("R6 second exit", r6, "One undominated class with one member: decide it")
quote("R6 families", r6, "An infinite family is compared by a stated argument over its parameter")
print("   toy: two contexts; X=(10,0); family O_L=(0,L), L=1,2,...; each O_L is dominated by O_{L+1}")
for N in (5, 20, 50):
    acts = [(10, 0)] + [(0, L) for L in range(1, N + 1)]
    u = undominated(acts)
    print(f"   truncated at L<={N}: undominated {[acts[i] for i in u]} (the truncation's top member survives only"
          f" because the family stops; in the infinite family it is dominated)")
print("   so R6's undominated classes in the infinite family are {X}: second exit, decide X.")
print(f"   Laplace: X={sum((10, 0)) / 2}; O_L=L/2, above X for every L>10 (O_11={11 / 2}). Hurwicz(0.5) the same."
      " Maximin ties X with every O_L at 0. So X is the unique optimum of no criterion, and Laplace has none.")

print("\n# 3. B3: case 4's end state keeps a dominated status quo")
quote("R6 case 4 end", r6, "the dominated status quo keeps running, and the note states its cost")
quote("R6 case 4 gloss", r6, "Otherwise: two or more undominated classes with the status quo dominated, or more than two undominated classes")
quote("R6 exclusions", r6, "An option that fails a sourced constraint (an input row of kind constraint) is dropped before any comparison")
quote("105 §3 item 2", n105, "An act that another beats on every reading is never chosen")
quote("R6 why", r6, "A strictly dominated act is rejected by every criterion Milnor compares")
quote("review 7", rv(7), "The dominated status quo is never kept, so")
quote("review 10 F2", rv(10), "The dominated status quo then runs with no end stated.")
quote("review 13 E5", rv(13), "Say what runs then (the beaten status quo, with its cost stated)")
lrc = draft("lesson-refusal-cap")
print("   lesson-refusal-cap status quo:", lrc["A1"]["status_quo"][:60], "| A4:",
      lrc["A4"]["evaluations"][lrc["A1"]["status_quo"]]["value"][:80])
# every 3-act table on 2-3 readings, values 0..2, with S (act 0) dominated by X (act 1):
# which criteria ever pick S at all, and which pick S uniquely
def crit(acts):
    n = len(acts[0])
    best = [max(a[j] for a in acts) for j in range(n)]
    return {"laplace": [sum(a) for a in acts], "maximin": [min(a) for a in acts],
            "hurwicz.5": [min(a) + max(a) for a in acts],
            "-maxregret": [-max(best[j] - a[j] for j in range(n)) for a in acts]}
picked = uniq = tables = 0
for n in (2, 3):
    vals = list(itertools.product(range(3), repeat=n))
    for S, Xa, Ya in itertools.product(vals, repeat=3):
        if not (all(a >= b for a, b in zip(Xa, S)) and any(a > b for a, b in zip(Xa, S))):
            continue
        tables += 1
        for c, v in crit([S, Xa, Ya]).items():
            m = max(v)
            if v[0] == m:
                picked += 1
                if v[1] < m and v[2] < m:
                    uniq += 1
print(f"   {tables} tables with S dominated by X: S among a criterion's optima {picked} times"
      f" (always with X), S the unique optimum {uniq} times")

print("\n# 4. E1: rule 7(a) is an objective row in note 104's drafts, not a constraint row")
quote("R6 exclusion example", r6, "`pick-fixed-ports`'s (S) under rule 7(a)")
for s in ("pick-set-or-ordered", "pick-fixed-ports", "pick-star-ports"):
    rows = draft(s)["A2"]["inputs"]
    k7 = [(r["name"], r["kind"]) for r in rows if "7(a)" in r.get("value", "")]
    print(f"   {s}: rows quoting 7(a): {k7}")
quote("R6 on the cases", r6, "`pick-set-or-ordered` (S dominated, one undominated option) is the second exit")

print("\n# 5. E2: the Why's description of reviews 13 and 14's checks")
quote("R6 why", r6, "reviews 13 and 14 checked 20,000 and 21,384 random tables")
quote("review 14 method", rv(14), "checks by brute force, over all payoff tables with 2 or 3 states")

print("\n# 6. E3: §7's route for a pair that needs several quantities")
quote("§7", n105, "a pair that needs several quantities is split by R5 (c) into components, whose mixed settings give more than two undominated classes")
quote("A5", asks, "\"Exists, is finite and is attained\" is three")
quote("R4 indicator", n105, "An indicator names one proposition P")
quote("R5 (a)", n105, "the separate things that land")

print("\n# 7. Earlier findings")
quote("rev 13 B1 / 14 B1: weak dominance dropped", r6, "drops every dominated option")
quote("rev 13 B2: a kind with the winner", r6, "each pair's kind (dominates, with the winner; ties; unseparated)")
quote("rev 14 B2: families", r6, "A finite family enters as its members")
quote("rev 13 E2 / 14 E3: learner range", r6, "A range of a quantity describing learners is not a reading")
quote("rev 13 E2 / 14 E3: brief 5", n105, "that no learner range was entered as readings")
quote("rev 13 E3 / 14 E4", n105, "points the decision's **Governs:** line and note 95's status line at the commit that holds the draft")
quote("rev 13 E4 / 14 E5", n105, "A6's \"With several unknowns, the rows follow A5's order\" struck")
quote("rev 14 E1: first case that applies", r6, "Then, taking the first case that applies")
quote("rev 14 E6: refusals save", r6, "A refusal is an exit under R7")
quote("104 §5 hand-on", n104, "It is handed on to the research-asks construction (review 5 S5), which is being amended by note 105.")
quote("R6 first exit names it", r6, "as in an infinite family with no best member, note 104 §5's `*` ports")
print("   round 8 commit files:", git("show", "--stat", "--format=%s", rev).strip().splitlines())
