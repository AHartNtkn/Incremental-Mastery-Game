"""Review 1 of note 111 (round 1, reader A): reproduces every quote and computation the review cites.

Reads git objects only. Run from the repository root:
    python3 docs/reviews/theory/111-a4-comparison-exits-review-1-check.py
"""
import json
import subprocess

REV = "cecd2964"   # note 111 round 1 with its small fixes; note 109 as of 48b7096a (unchanged since)
N111 = "docs/theory/111-a4-comparison-exits-resolution.md"
N109 = "docs/theory/109-held-status-quo-resolution.md"


def show(path, rev=REV):
    return subprocess.run(["git", "show", f"{rev}:{path}"], capture_output=True, text=True,
                          check=True).stdout


def norm(s):
    return " ".join(s.split())


def draft(slug):
    return json.loads(show(f"docs/ask-drafts/{slug}.json"))["steps"]


TEXTS = {
    "111": norm(show(N111)),
    "109": norm(show(N109)),
    "68": norm(show("docs/theory/68-lesson-refusal-bound-resolution.md")),
    "dec": norm(show("docs/decisions.md")),
    "107": norm(show("docs/theory/107-review-overhead-and-materiality-resolution.md")),
    "session": norm(show("interfaces/src/engine/session.ts")),
}


def quote(src, label, text):
    ok = norm(text) in TEXTS[src]
    print(f"  [{'ok' if ok else 'MISSING'}] {src} {label}: {text[:110]}{'…' if len(text) > 110 else ''}")
    assert ok, text


# ---------------------------------------------------------------- a small implementation of §2
# An option is a dict reading -> tuple of coordinates. Pareto at a reading; kinds over readings.
def at_reading(x, y):
    ge = all(a >= b for a, b in zip(x, y))
    le = all(a <= b for a, b in zip(x, y))
    if ge and le:
        return "equal"
    if ge:
        return "x"
    if le:
        return "y"
    return "traded"


def kind(X, Y):
    res = [at_reading(X[r], Y[r]) for r in X]
    if "traded" in res:
        return "traded off"
    if all(v == "equal" for v in res):
        return "tie"
    if "y" not in res:
        return "X dominates"
    if "x" not in res:
        return "Y dominates"
    return "unseparated"


def classes(opts):
    names = list(opts)
    dominated = {n for n in names for m in names
                 if m != n and kind(opts[m], opts[n]) == "X dominates"}
    und = [n for n in names if n not in dominated]
    cls = []
    for n in und:
        for c in cls:
            if kind(opts[c[0]], opts[n]) == "tie":
                c.append(n)
                break
        else:
            cls.append([n])
    return cls, dominated


print("Item 1. B1: positions with the status quo out that no sentence names")
quote("111", "case 1", "1. **First exit, infinite.** Every option's value is infinite at the operating point. Restart at A1 with the objective for that regime as the decision.")
quote("111", "case 5", "5. **A2's exit, measure.** Exactly two undominated classes, unseparated, and the readings that flip them differ in a measured input. That input is measured where the project can measure it and the construction restarts;")
quote("111", "summary", "Wherever a case ends with S out and no setting landed (cases 3 with tied members, 4 and 7), what replaces S is note 109's question, and the note that stops the construction says that S runs and why it is out.")
quote("109", "governs", "Governs: what replaces a dominated or excluded status quo wherever note 111 lands no setting (its cases 3 with tied members, 4 and 7).")
quote("107", "R1", "t_p is this project's own process time, so it is measured (M2), not asked. D1 is evaluated again if M2 puts a theory note's t_p below that cut.")
opts = {"S": {"d_low": (0,), "d_high": (0,)},
        "X": {"d_low": (2,), "d_high": (1,)},
        "Y": {"d_low": (1,), "d_high": (2,)}}
cls, dom = classes(opts)
print("  readings differ only in a measured input d; S, X, Y on one objective row")
print("  kinds:", {f"{a}-{b}": kind(opts[a], opts[b]) for a, b in [("X", "S"), ("Y", "S"), ("X", "Y")]})
print("  undominated classes:", cls, " S dominated:", "S" in dom, " C(S) has", len(cls), "classes")
print("  -> cases 1-4 do not apply (C(S) is two classes, no family, no trade-off); case 5 applies with S out")

print("\nItem 2. B2: case 1 across readings, and regime-l-terminal-value")
quote("111", "readings", "a **fact the inputs fix that A4's recorded derivation leaves open**: an underived proposition, or a quantity between bounds A4 computed")
quote("111", "on the case", "**`regime-l-terminal-value`**: every value is infinite at the operating point (its stored A4 says each bias is \"minus infinity unless the planner is gain-optimal, and nothing shows either planner is\"): case 1.")
quote("111", "mechanism", "A4's artefact lists: the exclusions with their constraint rows; each objective row's form (per context or aggregate), the input row of any aggregate across operating-point instances, and the input row of any order among rows; every pair of remaining options with its kind")
r = draft("regime-l-terminal-value")
for k, v in r["A4"]["evaluations"].items():
    print(f"  stored {k[:3]}: finite={v['finite']}; {v['value'][-120:]}")
print("  readings over the open facts (O0 gain-optimal?, O1 gain-optimal?): bias is -inf unless optimal")
NEG = float("-inf")
reg = {"O0": {(a, b): (0.0 if a else NEG,) for a in (0, 1) for b in (0, 1)},
       "O1": {(a, b): (0.0 if b else NEG,) for a in (0, 1) for b in (0, 1)}}
print("  every value infinite at every reading?",
      all(v[0] == NEG for o in reg.values() for v in o.values()),
      "| kind O0-O1 with equal finite biases at (1,1):", kind(reg["O0"], reg["O1"]))
print("  -> not 'every option infinite' at every reading; the pair is unseparated over an open fact (case 6)")

print("\nItem 3. B3: what runs for lesson-refusal-cap")
quote("111", "on the case", "S runs until then, failing the finiteness row.")
quote("109", "§1", "In each, S runs today, as every status quo does until a setting is landed.")
quote("109", "status", "Stored instances: `pick-star-ports`, `pick-reading`, `lesson-refusal-cap` (§1).")
quote("dec", "heading", "## 2026-11-26. A lesson item allows three tries at each commit site")
quote("dec", "why", "separates the options under minimax regret in bias, attained only at three tries per site. Ask construction A4's second exit: decide, no ask sent.")
quote("68", "§5", "**The derivation separates the options.** A4's second exit applies: decide, and record the derivation here. No ask is sent.")
quote("session", "code", "export const REFUSED_PER_SITE = 2;")
lr = draft("lesson-refusal-cap")
print("  draft status quo:", lr["A1"]["status_quo"])
print("  draft encoding-class row:", [x["value"][:90] for x in lr["A2"]["inputs"] if x["name"] == "encoding class"])

print("\nItem 4. B4: family records")
quote("111", "drop", "An unbounded part is dropped only when one option (outside it, or in U) dominates every member of it.")
quote("111", "record", "For each family and each option outside it, A4 records whether the option dominates every member of the unbounded part, and which members of U, if any, dominate the option or are dominated by it.")
quote("111", "why", "**Dropping a dominated option** needs no convention.")
N = 40   # truncation of two endless chains; the argument holds for every n
fam = {f"P{n}": {"r1": (1 - 1 / n,), "r2": (0.0,)} for n in range(2, N)}
fam.update({f"Q{n}": {"r1": (0.0,), "r2": (1 - 1 / n,)} for n in range(2, N)})
A = {"r1": (1.0,), "r2": (0.0,)}
B = {"r1": (0.0,), "r2": (1.0,)}
print("  (a) one objective row, two readings r1, r2 (an open fact); two chains P_n=(1-1/n, 0) and")
print("      Q_n=(0, 1-1/n) over the readings; outside options A=(1, 0) (the status quo) and B=(0, 1)")
print("      each chain strictly rising:", all(kind(fam[f"P{n+1}"], fam[f"P{n}"]) == "X dominates" and
      kind(fam[f"Q{n+1}"], fam[f"Q{n}"]) == "X dominates" for n in range(2, N - 1)), "(U is empty)")
print("      A dominates every P:", all(kind(A, v) == "X dominates" for k, v in fam.items() if k[0] == "P"),
      "| A dominates every Q:", all(kind(A, v) == "X dominates" for k, v in fam.items() if k[0] == "Q"))
print("      every member dominated by A or B:",
      all(kind(A, v) == "X dominates" or kind(B, v) == "X dominates" for v in fam.values()),
      "| some single option dominates every member:",
      any(all(kind(o, v) == "X dominates" for v in fam.values()) for o in (A, B)))
print("      A-B:", kind(A, B), "-> note 111 keeps the part, so case 4 (first exit) fires; dropping each")
print("      dominated member leaves A and B unseparated over an open fact with S = A: case 6, an ask")
S = {"r1": (0.0,), "r2": (0.0,)}
ch = {f"F{n}": {"r1": (1 - 1 / n,), "r2": (1 - 1 / n,)} for n in range(2, N)}
print("  (b) S=(0) against a chain F_n=(1-1/n): every F_n dominates S:",
      all(kind(v, S) == "X dominates" for v in ch.values()),
      "| no finite option or member of U does (U is empty)")

print("\nItem 5. B5: pick-reading's (S) on the evidence row")
quote("111", "on the case", "**`pick-reading`**: its rows are `fidelity` and `evidence` (0.5 for each ordered option, an aggregate), so the ordered options, (O_L) among them, tie, and S, which fails rule 7(a) on `fidelity`, is dominated.")
pr = draft("pick-reading")
print("  objective rows:", [(x["name"]) for x in pr["A2"]["inputs"] if x["kind"] == "objective"])
s_key = [k for k in pr["A4"]["evaluations"] if k.startswith("(S)")][0]
print("  stored value of (S):", pr["A4"]["evaluations"][s_key]["value"])
print("  mentions e or evidence:", any(w in pr["A4"]["evaluations"][s_key]["value"] for w in (" e ", "least e", "evidence")))
print("  a pair at least as good on fidelity and below on evidence is", kind({"r": (1, 0)}, {"r": (0, 1)}))

print("\nItem 6. Editorial quotes")
quote("111", "E1 unbounded part", "the family has an **unbounded part**: the members no element of U dominates.")
quote("111", "E1 drop", "The tool closes \"dominates\" under transitivity, drops every dominated option, and merges tied options into one class.")
quote("111", "E2 landed", "The class is landed and recorded as the second exit is")
quote("111", "E2 tied", "With tied members, the decision narrows to the class, and the choice among its members is the first exit's (the objective does not rank them); S runs until a member is landed.")
quote("111", "E3 terms", "Two readings of what a source says are not readings but A2's exit (R3).")
print("  pick-reading's stored A4 on rule 7(b):",
      "Read instead as coverage" in pr["A4"]["derivation"],
      "| 'or (under the coverage reading) none is admissible':",
      "or (under the coverage reading) none is admissible" in pr["A4"]["derivation"])
quote("109", "E4 case 4", "case 4 (first exit) with S out: an unbounded part remains, classes are traded off, or one tied class is left;")
quote("109", "E4 first position", "what is open there is how to ask over more than two classes.")
quote("111", "E4 case 7", "Claude's research note on the decision looks for sources that exclude or separate options, and the construction restarts at A1 when it finds one.")
quote("109", "E5", "This is a limit of what the project can decide without a source, stated where it occurs, not a choice of S.")
quote("109", "E5 item 1", "Keeping a dominated S is never better than landing a member of C(S)")

print("\nItem 7. Stored drafts under round 1 (by hand, from their stored A1 to A4)")
for slug in ["pick-set-or-ordered", "pick-fixed-ports", "pick-star-ports", "pick-reading",
             "pick-star-size-bound", "lesson-refusal-cap", "regime-l-terminal-value", "carrier-per-act"]:
    d = draft(slug)
    print(f"  {slug}: steps {list(d)}; stored verdict {d.get('A4', {}).get('verdict')}")
