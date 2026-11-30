#!/usr/bin/env python3
"""Reproduce the quotes and small computations of theory review 20 of note 105 (round 10, reader B).

    python3 -I docs/reviews/theory/105-usable-answers-review-20-check.py [commit]

Reads git objects only (default commit eb466178, round 10 on main). Prints:
  1. R6's case order (case 1 before case 4) and case 4's text; runs R6's classification on a
     three-option table where exactly one single-member class dominates the status quo and the
     two undominated classes are traded off, under round 10's rule and under round 9's (B1);
  2. the stored drafts that reach the first exit with a status quo that is dominated or
     excluded, from their A2 row kinds and A4 values, beside R6 case 1, case 5's "keeps
     running" sentence, note 109's question and its "No stored draft" sentence, and reviews 3
     S5 and 5 S5 (B2);
  3. note 109 section 3's route beside note 105 section 3 items 1 and 2 and A2's objective
     row and exit; and, over every table with 2 or 3 readings, values 0 to 3, and two options
     X1, X2 that both dominate S and are unseparated, how often Milnor's four criteria pick
     different members of D(S) (B3);
  4. R6's three kinds of infinite family on a family with one undominated member that is not a
     best member, beside the mechanism's list of what A4 records (B4);
  5. the editorial items' quotes (E1 to E4).
"""
import itertools, json, re, subprocess, sys

C = sys.argv[1] if len(sys.argv) > 1 else "eb466178"
NOTE = "docs/theory/105-usable-answers-resolution.md"
N109 = "docs/theory/109-held-status-quo-resolution.md"
REV = "docs/reviews/theory/105-usable-answers-review-{}.md"


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True).stdout


def show(path, c=C):
    return git("show", f"{c}:{path}")


def find(text, pat, width=400):
    m = re.search(pat, text, re.S)
    if not m:
        print("    NOT FOUND:", pat)
        return
    s = max(0, m.start() - 10)
    print("    …" + text[s:m.end() + width].replace("\n", " ") + "…")


note = show(NOTE)
n109 = show(N109)
asks = show("docs/research-asks.md")
draft = lambda s: json.loads(show(f"docs/ask-drafts/{s}.json"))["steps"]


# R6 at one reading, Pareto over coordinates (round 10's "At one reading").
def at_reading(x, y):
    ge = all(a >= b for a, b in zip(x, y))
    le = all(a <= b for a, b in zip(x, y))
    if ge and le:
        return "equal"
    if ge:
        return "X"
    if le:
        return "Y"
    return "traded"


def pair_kind(X, Y):
    """X, Y: list over readings of coordinate vectors. Round 10's four pair kinds."""
    ks = [at_reading(x, y) for x, y in zip(X, Y)]
    if "traded" in ks:
        return "traded off"
    if all(k == "equal" for k in ks):
        return "tie"
    if all(k in ("X", "equal") for k in ks):
        return "X dominates"
    if all(k in ("Y", "equal") for k in ks):
        return "Y dominates"
    return "unseparated"


# ---------------------------------------------------------------- 1
print("1. Case 1 comes before case 4 (B1)")
find(note, r"Then, taking the first case that applies:", 40)
find(note, r"1\. \*\*First exit\.\*\*", 420)
find(note, r"4\. \*\*Switch, then restart\.\*\*", 620)
# One reading, two coordinates (two contexts of a per-context row, or two objective rows).
opts = {"S": [(1, 0)], "D": [(2, 1)], "E": [(0, 3)]}
print("   Table (one reading; coordinates c1, c2):", opts)
for a, b in itertools.combinations(opts, 2):
    print(f"     {a} vs {b}: {pair_kind(opts[a], opts[b])}")
print("   Round 10: S is dominated by D only; D and E are undominated and traded off, so case 1")
print("   (\"two undominated classes are traded off\") applies first: the first exit, and S keeps")
print("   running. Case 4's own condition also holds (S feasible, dominated, exactly one undominated")
print("   class dominates it), and its argument lands D.")
# Any criterion monotone in each coordinate ranks D at least as high as S:
import random
random.seed(20)
worse = 0
for _ in range(10000):
    w = [random.random() for _ in range(2)]
    f = lambda v: sum(a * b for a, b in zip(w, v))
    worse += f(opts["D"][0]) < f(opts["S"][0])
print(f"   Random nonnegative weightings of (c1, c2) where S scores above D: {worse} of 10000")
r9 = show(NOTE, "744c0b85")
print("   Round 9's case 4 (the same table had D, E unseparated there, so case 4 landed D):")
find(r9, r"4\. \*\*Switch, then restart\.\*\*", 300)

# ---------------------------------------------------------------- 2
print("\n2. The first exit with the status quo out (B2)")
for s in ("pick-reading", "pick-star-ports", "lesson-refusal-cap"):
    d = draft(s)
    sq = d["A1"]["status_quo"]
    kinds = {r["name"]: r["kind"] for r in d["A2"]["inputs"]}
    print(f"   {s}: verdict {d['A4']['verdict']}; objective rows "
          f"{[k for k, v in kinds.items() if v == 'objective']}")
    print("     status quo:", sq[:90])
    print("     its A4 value:", d["A4"]["evaluations"][sq]["value"][:170])
print("   R6 'On the cases' for these drafts:")
find(note, r"`pick-star-ports`: \(O_L\) is unbounded", 160)
find(note, r"`pick-reading`: it has no", 220)
find(note, r"`lesson-refusal-cap`: its status quo is excluded", 60)
print("   Case 5's statement of what runs (case 1 has none):")
find(note, r"Until the decision is taken, the status quo keeps running", 160)
print("   Note 109's question and scope:")
find(n109, r"Which act should run while the decision is pending", 260)
find(n109, r"\*\*Status:\*\*", 200)
find(n109, r"## 4\. What is decided here", 300)
print("   Note 109 section 1 on note 68:")
find(n109, r"\*\*Note 68\*\*", 120)
print("   Review 3 S5 and review 5 S5:")
find(show(REV.format(3)), r"\*\*S5\.\*\* R6 takes the first exit", 300)
find(show(REV.format(5)), r"\*\*S5\. R6's parenthesis\*\*", 230)

# ---------------------------------------------------------------- 3
print("\n3. Note 109's route when narrowing fails (B3)")
find(n109, r"\*\*When narrowing fails\.\*\*", 560)
print("   Note 105 section 3 items 1 and 2:")
find(note, r"1\. \*\*The clarity test\.\*\*", 330)
find(note, r"And among acts none of which is dominated", 220)
print("   A2's objective row and exit:")
find(asks, r"- the objective, which is the binding one", 60)
find(asks, r"\*\*Exit:\*\* a row with no source is itself a pending decision", 330)

# Over small tables: X1, X2 both dominate S, X1 and X2 unseparated. Do the criteria agree on
# which member of D(S) to take?
def crit(table):
    acts = list(table)
    n = len(table[acts[0]])
    lap = {a: sum(table[a]) / n for a in acts}
    mm = {a: min(table[a]) for a in acts}
    hur = {a: 0.5 * min(table[a]) + 0.5 * max(table[a]) for a in acts}
    best = [max(table[a][i] for a in acts) for i in range(n)]
    reg = {a: -max(best[i] - table[a][i] for i in range(n)) for a in acts}
    out = {}
    for name, sc in (("Laplace", lap), ("maximin", mm), ("Hurwicz", hur), ("regret", reg)):
        top = max(sc.values())
        out[name] = frozenset(a for a in acts if sc[a] == top)
    return out


def dom(x, y):
    return all(a >= b for a, b in zip(x, y)) and any(a > b for a, b in zip(x, y))


tables = disagree = 0
for n in (2, 3):
    vals = list(itertools.product(range(4), repeat=n))
    for s in vals:
        for x1 in vals:
            if not dom(x1, s):
                continue
            for x2 in vals:
                if not dom(x2, s) or dom(x1, x2) or dom(x2, x1) or x1 == x2:
                    continue
                tables += 1
                picks = set(v for v in crit({"S": s, "X1": x1, "X2": x2}).values())
                singles = {p for p in picks if len(p) == 1}
                if len(singles) > 1:
                    disagree += 1
print(f"   Tables (2 or 3 readings, values 0-3, X1 and X2 both dominating S, unseparated): {tables}")
print(f"   ...where two of the four criteria each pick a single, different member of D(S): {disagree}")

# ---------------------------------------------------------------- 4
print("\n4. Infinite families (B4)")
find(note, r"- \*\*Families\.\*\*", 760)
print("   A family over t in [0, 1]: G_t = (t at reading r1, 0 at r2) for t < 1, and G_1 = (0, 1).")
ts = [i / 1000 for i in range(1000)]
G = {t: [(t,), (0,)] for t in ts}
G1 = [(0,), (1,)]
chain_ok = all(pair_kind(G[ts[i + 1]], G[ts[i]]) == "X dominates" for i in range(len(ts) - 1))
print("   each G_t (t < 1) dominated by a later member (on a 1,000-point grid):", chain_ok)
print("   G_1 against G_0:", pair_kind(G1, G[0.0]), "| G_1 against G_0.5:", pair_kind(G1, G[0.5]))
print("   So: G_1 is undominated and is not a best member; the members t < 1 form an unbounded")
print("   chain that G_1 does not dominate; exactly one member is undominated, so the gloss")
print("   'two or more members undominated' is false, but the family is neither best-member nor")
print("   unbounded, so it is a 'frontier' and the tool counts it as at least two classes.")
print("   What A4's artefact records (mechanism):")
find(note, r"\*\*Mechanism\.\*\* A4's artefact lists", 640)
find(note, r"it is not dropped unless an option outside it dominates every member", 10)

# ---------------------------------------------------------------- 5
print("\n5. Editorial")
print("   E1. Operating-point instances:")
find(note, r"each operating-point instance A3 names", 120)
for s in json.loads(json.dumps(sorted(git("ls-tree", "--name-only", C, "docs/ask-drafts/").split()))):
    if not s.endswith(".json"):
        continue
    a3 = json.loads(show(s))["steps"].get("A3")
    if a3:
        ops = [i["name"] for i in a3["instances"] if i.get("operating_point")]
        print(f"     {s.split('/')[-1]}: operating-point instances {ops}")
print("   E2. The Why on a traded-off pair:")
find(note, r"a traded-off pair stays traded off", 120)
find(note, r"they are \*\*traded off\*\*", 140)
print("   E3. A sourced order with a per-context row:")
find(note, r"Where an input row sources an order among objective rows", 160)
print("   E4. The round's two commits (note 103 R3):")
find(git("log", "-1", "--format=%B", "eb466178"), r"Review 17 E2", 80)
find(show("docs/theory/103-rounds-per-note-resolution.md"), r"\*\*R3 \(measurements M14 and M15\)\.\*\*", 260)
