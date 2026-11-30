#!/usr/bin/env python3
"""Reproduce the quotes and the computations of theory review 28 of note 105 (round 14, reader B).

    python3 -I docs/reviews/theory/105-usable-answers-review-28-check.py [commit]

Reads git objects only (default commit 42d5460a, round 14 on main). Prints:
  1. brief 5's dominance sentence at round 14, and reviews 25 B1 and 26 B1/B2's examples under it;
  2. B1: the scope the round gives the order (every point, contexts included) beside note 111 §2's
     and the pass texts of reviews 25 and 26, and a one-instance, two-context table on which
     brief 5 and note 111 §2 give different verdicts;
  3. B1's second table: brief 5 finds S dominated, while comparing each row in the order with
     the least value over the contexts (rule 11's own aggregate form) ranks S strictly above X;
  4. the stored drafts: furthest step, A4 verdict, unseparated pairs, operating-point instances;
  5. the editorial items' quotes (E1 to E3) and the handed-on item (H1).
"""
import json, re, subprocess, sys

C = sys.argv[1] if len(sys.argv) > 1 else "42d5460a"
NOTE = "docs/theory/105-usable-answers-resolution.md"
N111 = "docs/theory/111-a4-comparison-exits-resolution.md"
R25 = "docs/reviews/theory/105-usable-answers-review-25.md"
R26 = "docs/reviews/theory/105-usable-answers-review-26.md"


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True).stdout


def show(path, c=C):
    return git("show", f"{c}:{path}")


def find(text, pat, label=""):
    m = re.search(pat, text, re.S)
    print(f"    {label}" + ("NOT FOUND: " + pat if not m else "…" + m.group(0).replace("\n", " ") + "…"))
    return m


note, n111, r25, r26 = show(NOTE), show(N111), show(R25), show(R26)
asks = show("docs/research-asks.md")


def lex_geq(a, b):
    """a at least as good as b in the sourced order (rows in order, a tie passing to the next)."""
    for x, y in zip(a, b):
        if x != y:
            return x > y
    return True


def brief5(X, S):
    """Round 14: at every point (open value, instance, context) X is at least as good in the
    order, and strictly better at one."""
    pts = X.keys()
    return all(lex_geq(X[p], S[p]) for p in pts) and any(X[p] != S[p] and lex_geq(X[p], S[p]) for p in pts)


def rows_first(X, S, agg):
    """Each row aggregated over the points by agg, then the order; returns 'X', 'S' or 'tie'."""
    pts = list(X.keys())
    n = len(X[pts[0]])
    ax = tuple(agg([X[p][k] for p in pts]) for k in range(n))
    as_ = tuple(agg([S[p][k] for p in pts]) for k in range(n))
    return "tie" if ax == as_ else ("X" if lex_geq(ax, as_) else "S")


def n111_at_reading(X, S):
    """Note 111 §2 at one reading: rows in order; a row is compared over its contexts as a whole;
    a row on which the two are traded off across its contexts does not pass."""
    pts = list(X.keys())
    for k in range(len(X[pts[0]])):
        xg = all(X[p][k] >= S[p][k] for p in pts)
        sg = all(S[p][k] >= X[p][k] for p in pts)
        if xg and sg:
            continue
        if xg:
            return "X ahead"
        if sg:
            return "S ahead"
        return "traded off"
    return "equal"


print("1. Brief 5 at round 14, and the round-13 examples")
find(note, r"Another option dominates it when, at every value A4 leaves open.*?No other weighting is used\.",
     label="brief 5: ")
# review 25 B1 (a) / review 26 B1: one row, one instance, open values v1, v2
S = {"v1": (5,), "v2": (5,)}
X = {"v1": (5,), "v2": (6,)}
print(f"    25 B1(a): S={S}, X={X} -> S dominated: {brief5(X, S)} (weak dominance restored)")
# review 26 B2: rows r1 then r2, instances i1, i2, no aggregate
S = {"i1": (1, 5), "i2": (1, 5)}
X = {"i1": (2, 0), "i2": (1, 0)}
print(f"    26 B2: S={S}, X={X} -> S dominated: {brief5(X, S)} (instances first, as 26 B2 asked)")

print("\n2. B1: the order applied at each context; the pass texts of reviews 25 and 26; note 111 §2")
find(note, r"the order is applied at each of those points separately, a tie on one row passing to the next",
     label="brief 5: ")
find(n111, r"Where an input row sources an order among objective rows.*?traded off at that reading\.",
     label="note 111 §2: ")
find(n111, r"Contexts and instances are where the game runs, not states it is uncertain between\.",
     label="note 111 §2: ")
find(r25, r"Then say whether a sourced order is applied at each\s+context and\s+instance.*?say why it\s+differs\.",
     label="review 25 B1: ")
find(r26, r"A row stated per context is compared as a whole.*?Across places, the comparison is Pareto\.",
     label="review 26 B2: ")
m = re.search(r"5\. \*\*Comparisons\.\*\*.*?\n", note, re.S)
print("    brief 5 names note 111 §2 or gives a reason for the contexts: ",
      bool(m and re.search(r"111 §2|because|since", m.group(0))))
# r1 per context over c1, c2; r2 an aggregate (same value at every context); order r1 then r2
S = {"c1": (1, 5), "c2": (1, 5)}
X = {"c1": (2, 0), "c2": (1, 0)}
print(f"    table: S={S}, X={X} (r1 per context, r2 an aggregate)")
print(f"      brief 5 (order at each context): S dominated: {brief5(X, S)}")
print(f"      note 111 §2 (row as a whole): {n111_at_reading(X, S)} -> S dominated")

print("\n3. B1: brief 5 finds S dominated where the least value over contexts ranks S above X")
S = {"c1": (1, 5), "c2": (1, 1)}
X = {"c1": (2, 0), "c2": (1, 1)}
print(f"    table: S={S}, X={X} (r1 and r2 per context, order r1 then r2)")
print(f"      brief 5: S dominated: {brief5(X, S)}")
print(f"      each row by its least value over contexts, then the order: {rows_first(X, S, min)} ranked above")
print(f"      each row by its mean, then the order: {rows_first(X, S, lambda v: sum(v) / len(v))} ranked above")
find(show("docs/theory/15-skill-structure-formulation.md"), r"largest minimum of e_h over required contexts",
     label="rule 11's aggregate form: ")
find(note, r"Wald's maximin", label="§3 item 2 lists: ")

pr = json.loads(show("docs/ask-drafts/pick-reading.json"))["steps"]
ev = pr["A4"]["evaluations"]
s_key = pr["A1"]["status_quo"]
print("    pick-reading: S's A4 value: " + ev[s_key]["value"])
print("    pick-reading: S's A4 value states a least e: ", "least e" in ev[s_key]["value"])
for r in pr["A2"]["inputs"]:
    if r["name"] in ("fidelity", "evidence"):
        print(f"    pick-reading row {r['name']} ({r['kind']}): " + r["value"][:120] + "…")
find(show("docs/theory/15-skill-structure-formulation.md"), r"Feasibility first: rules\s+1–10", label="rule 11: ")

print("\n4. Stored drafts")
names = [l for l in git("ls-tree", "--name-only", C, "docs/ask-drafts/").split() if l.endswith(".json")]
for path in names:
    d = json.loads(show(path))
    st = d["steps"]
    a4 = st.get("A4", {})
    ops = [i for i in st.get("A3", {}).get("instances", []) if isinstance(i, dict) and i.get("operating_point")]
    print(f"    {path.split('/')[-1]:28s} furthest {list(st)[-1]}  A4 {a4.get('verdict', '-'):16s} "
          f"unseparated {len(a4.get('unseparated', []))}  operating-point instances {len(ops)}")

print("\n5. Editorial and handed-on quotes")
find(note, r"this replaces A5's first bullet \"One unknown per unseparated comparison\".*?\(§7\)\.", label="E1 R4: ")
find(note, r"A5's \"three unknowns\" sentence and A6's \"With several unknowns\" sentence struck, and A5's first "
           r"bullet \"One unknown per unseparated comparison\" kept", label="E1 §7: ")
find(note, r"A5's for a second unknown \(R4\)", label="E1 R7: ")
find(asks, r"\| 49 Q2\(b\)[^\n]*", label="E2 research-asks.md history row: ")
find(note, r"rows in \"How the construction meets the history\" for §1's classes", label="E2 §7: ")
print("    E3: files changed by the defect commit 1bc6e527:")
print("     ", git("show", "--stat", "--format=", "1bc6e527").strip().replace("\n", "\n      "))
find(git("show", "-s", "--format=%B", "42d5460a"), r"The defect commit before this also moved.*?here\.",
     label="E3 side commit: ")
find(n111, r"A5's exit for a draft with several unknowns \(note 105 R4\) is reached only through case 7\.",
     label="H1 note 111 §3: ")
