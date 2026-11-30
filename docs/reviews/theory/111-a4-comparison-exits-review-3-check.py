#!/usr/bin/env python3
"""Reproduce the quotes and small computations of theory review 3 of note 111 (round 2, reader A).

    python3 -I docs/reviews/theory/111-a4-comparison-exits-review-3-check.py [commit]

Reads git objects only (default commit 2dde6f69, note 111 and note 109 at round 2). Prints:
  1. B1: `regime-l-terminal-value`'s A2 constraint row `discount`, O0's stored value, the decision
     that later landed O1, and note 111's case on the draft with and without O0 excluded;
  2. B2: whether members of an unbounded part that dominate S are candidates; a table on which
     case 3 lands an option that members of the part trade off with, beside `pick-star-ports`;
  3. editorial items: case 6 with S out on a tied class and an excluded S; note 109's case 5 gap;
     the lines of the round-2 diff that only side items changed;
  4. every stored draft with an A4, rerun by §2's cases from tables entered from the stored text.
"""
import json, re, subprocess, sys

C = sys.argv[1] if len(sys.argv) > 1 else "2dde6f69"
N111 = "docs/theory/111-a4-comparison-exits-resolution.md"
N109 = "docs/theory/109-held-status-quo-resolution.md"
NEG = float("-inf")


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True).stdout


def show(path, c=C):
    return git("show", f"{c}:{path}")


TXT = {"111": show(N111), "109": show(N109), "dec": show("docs/decisions.md"),
       "46": show("docs/theory/46-the-learning-objective.md")}


def quote(src, label, s):
    found = " ".join(s.split()) in " ".join(TXT[src].split())
    print(f"  [{src} {label}] {'FOUND' if found else 'NOT FOUND'}: {s[:220]}")


def draft(slug):
    return json.loads(show(f"docs/ask-drafts/{slug}.json"))["steps"]


# ---- §2 on finite tables: option -> {reading: tuple}; tuples compared Pareto, or
# lexicographically when an input row sources an order among rows (lex=True) ----------------------
def geq(x, y, lex):
    if lex:
        return tuple(x) >= tuple(y)
    return all(a >= b for a, b in zip(x, y))


def kind(X, Y, lex=False):
    rs = list(X)
    if any(not geq(X[r], Y[r], lex) and not geq(Y[r], X[r], lex) for r in rs):
        return "traded"
    xa = any(geq(X[r], Y[r], lex) and X[r] != Y[r] for r in rs)
    ya = any(geq(Y[r], X[r], lex) and X[r] != Y[r] for r in rs)
    return {(False, False): "tie", (True, False): "dom", (False, True): "domd", (True, True): "unsep"}[(xa, ya)]


def run(opts, S, excluded=(), part=(), lex=False, part_in_CS=False):
    """Note 111 §2 cases 1-7. `part`: members of an unbounded part (a truncation of the family);
    they are never dropped for being dominated by another member of the part (round 2's text)."""
    live = {k: v for k, v in opts.items() if k not in excluded}
    # case 1: at every reading every remaining option infinite
    if all(any(x == NEG for x in v[r]) for v in live.values() for r in v):
        return "case 1", None
    dropped = set()
    for x in live:
        for y in live:
            if x == y or kind(live[x], live[y], lex) != "dom":
                continue
            if y in part and x in part:
                continue          # never dropped within the part
            dropped.add(y)
    S_out = S in excluded or S in dropped
    und = [k for k in live if k not in dropped and k not in part]
    classes = []
    for k in und:
        for c in classes:
            if kind(live[k], live[c[0]], lex) == "tie":
                c.append(k)
                break
        else:
            classes.append([k])
    part_left = [k for k in part if k in live and k not in dropped]
    if S in excluded:
        CS = list(classes) + ([[p] for p in part_left] if part_in_CS else [])
    elif S in dropped:
        CS = [c for c in classes if kind(live[c[0]], live[S], lex) == "dom"]
        if part_in_CS:
            CS += [[p] for p in part_left if kind(live[p], live[S], lex) == "dom"]
    else:
        CS = []
    if len(classes) == 1 and len(classes[0]) == 1 and not part_left:
        return "case 2 (decide " + classes[0][0] + ")", CS
    if S_out and len(CS) == 1:
        return "case 3 (" + ("land " + CS[0][0] if len(CS[0]) == 1 else "narrow to tied class") + ")", CS
    pairs = [(a, b) for i, a in enumerate(classes) for b in classes[i + 1:]]
    if part_left or any(kind(live[a[0]], live[b[0]], lex) == "traded" for a, b in pairs) or \
            (len(classes) == 1 and len(classes[0]) > 1):
        return "case 4", CS
    if len(classes) == 2 and kind(live[classes[0][0]], live[classes[1][0]], lex) == "unsep":
        if (not S_out and any(S in c for c in classes)) or (S_out and len(CS) == 2):
            return "case 6 (or 5 if a measured input flips them)", CS
    return "case 7", CS


print("Item 1. B1: regime-l-terminal-value under round 2")
quote("111", "on the case", "Case 1 therefore does not fire: the pair is unseparated on open facts with S = O0 in a class, case 6, and the stored derivation's \"every answer would land in a no-decision row\" is A6's exit, which stops it there.")
quote("111", "exclusions", "An option that fails a sourced constraint (an input row of kind constraint) is out, with the row named, and is compared with nothing.")
quote("111", "terms", "Two readings of what a source says are not readings but A2's exit (R3).")
r = draft("regime-l-terminal-value")
for row in r["A2"]["inputs"]:
    if row["name"] in ("discount", "objective"):
        print(f"  A2 row {row['name']!r} kind={row['kind']}: {row['value']}  [{row['source']}]")
o0 = [k for k in r["A1"]["options"] if k.startswith("O0")][0]
o1 = [k for k in r["A1"]["options"] if k.startswith("O1")][0]
print("  O0 is discounted:", "discounted" in o0, "| O1 is undiscounted:", "undiscounted" in o1)
print("  O0's stored value states a loss bound against the bias criterion:",
      bool(re.search(r"loss bound|bound on (its )?loss", r["A4"]["evaluations"][o0]["value"])),
      "| derivation mentions the discount row:", "discount" in r["A4"]["derivation"].split("**Exit one.**")[0])
quote("46", "§7", "A discounted planner is acceptable only as an approximation of the bias criterion, with a stated bound on its loss against it.")
quote("dec", "note 75's decision", "while the discounted scoring guarantees nothing against it and has no stated loss bound (note 46 §7)")
print("  A6-exit sentence of the stored derivation:",
      re.search(r"\*\*What a question could still separate\.\*\*[^*]*", r["A4"]["derivation"]).group(0).strip())
# readings: (O0 gain-optimal, O1 gain-optimal, which gain is higher when neither is) ; values (gain, bias)
R = {}
for a in (0, 1):
    for b in (0, 1):
        for hi in ("O0", "O1"):
            if a and b and hi == "O1":
                continue
            g0 = 20.0 if a else (19.9 if hi == "O0" else 19.85)
            g1 = 20.0 if b else (19.9 if hi == "O1" else 19.85)
            R[(a, b, hi)] = (g0, 0.0 if a else NEG), (g1, 0.0 if b else NEG)
opts = {"O0": {k: v[0] for k, v in R.items()}, "O1": {k: v[1] for k, v in R.items()}}
print("  readings (O0 optimal?, O1 optimal?, higher gain when not optimal); rows (gain, bias) in the sourced order")
print("  kind O0-O1:", kind(opts["O0"], opts["O1"], lex=True))
print("  no exclusion:          ", run(opts, "O0", lex=True)[0])
print("  O0 out by 'discount':  ", run(opts, "O0", excluded={"O0"}, lex=True)[0])

print("\nItem 2. B2: are members of an unbounded part that dominate S candidates?")
quote("111", "records", "These records also decide whether S is out and which classes are in C(S).")
quote("111", "candidates", "**The candidates** C(S): if S is dominated, the undominated classes that dominate it; if S is excluded, every undominated class.")
quote("111", "classes", "Members of an unbounded part are dropped only as the family records say (by an option outside the part, member by member), never for being dominated within the part.")
quote("111", "case 3", "it is the only candidate, so no choice among candidates is made")
quote("111", "star-ports", "No undominated option is left and C(S) is empty: case 4")
N = 30
opts = {"S": {"r": (0.0, 0.0)}, "X": {"r": (0.0, 1.0)}}
opts.update({f"F{n}": {"r": (1 - 1 / n, 0.0)} for n in range(2, N)})
part = {f"F{n}" for n in range(2, N)}
print("  rows (a, b), one reading; S=(0,0), X=(0,1), unbounded chain F_n=(1-1/n, 0)")
print("  every F_n dominates S:", all(kind(opts[f], opts["S"]) == "dom" for f in part),
      "| X dominates S:", kind(opts["X"], opts["S"]), "| X against every F_n:",
      {kind(opts["X"], opts[f]) for f in part}, "| any outside option dominates an F_n:",
      any(kind(opts[o], opts[f]) == "dom" for o in ("S", "X") for f in part))
for pin in (False, True):
    c, CS = run(opts, "S", part=part, part_in_CS=pin)
    print(f"  part members in C(S)={pin}: |C(S)|={len(CS)} -> {c}")
# pick-star-ports, both readings: (O_L) chain above (H_D) above (H*) ...; S below every ordered option
ps = {"S": {"r": (0, 0)}, "H": {"r": (1, 1)}, "Hs": {"r": (1, 2)}, "HD": {"r": (1, 3)}}
ps.update({f"O{L}": {"r": (1, 3 + L)} for L in range(1, N)})
pp = {f"O{L}" for L in range(1, N)}
for pin in (False, True):
    c, CS = run(ps, "S", part=pp, part_in_CS=pin)
    print(f"  pick-star-ports (rows fidelity, menus), part members in C(S)={pin}: |C(S)|={len(CS)} -> {c}")

print("\nItem 3. Editorial")
quote("111", "E1 case 6", "each determined answer lands a candidate at least as good as S on every reading, so the ask is at least as good as holding at every answer.")
quote("111", "E1 case 6 tied", "Each side of the cut selects a class (a class with tied members is followed by the first exit for the choice within it)")
quote("109", "E1 only", "in case 6, only its not-determined row")
quote("111", "E1 why", "With S out and both classes candidates, every determined answer lands an option better than S")
quote("109", "E2 list", "What is left here are candidates that are traded off, tied, more than two, or none at all beside an unbounded part.")
quote("111", "E2 case 5", "If the project cannot measure it, or a measurement leaves the range across the flip, the decision stays where it is and is evaluated again when a measurement or a source narrows the range (as note 107 R1 does).")
quote("109", "E2 route", "It is the first exit's question: the objective, here a criterion for choosing among candidates that each replace S, is itself the pending decision")
msg = git("show", "-s", "--format=%B", C)
print("  commit body:", [l for l in msg.splitlines() if l.startswith("Side items") or "could not go" in l])
prev = git("rev-parse", C + "~1").strip()


def line_with(text, pat):
    return [l for l in text.splitlines() if pat in l]


for path, old_pat, new_pat, what in (
        (N111, "4. **First exit, the objective does not rank.**", "4. **First exit, the objective does not rank.**",
         "case 4's line (r2 E3)"),
        (N109, "What can supply the source:", "What can supply the source:", "note 109 §3's paragraph (r1 E5)")):
    o, n = line_with(show(path, prev), old_pat)[0], line_with(show(path), new_pat)[0]
    ow, nw = o.split(), n.split()
    i = 0
    while ow[i] == nw[i]:
        i += 1
    j = 0
    while ow[-1 - j] == nw[-1 - j]:
        j += 1
    print(f"  {what}: only change is {' '.join(ow[i:len(ow) - j])!r} -> {' '.join(nw[i:len(nw) - j])!r}")

print("\nItem 4. Stored drafts with an A4, by §2's cases (tables entered from the stored text)")
print("  pick-set-or-ordered: S fails 7(a), ordered decodes all; menus: S counts no alternative")
print("   ->", run({"S": {"r": (0, 0)}, "Ord": {"r": (1, 1)}}, "S")[0])
print("  pick-fixed-ports: (H) contains every option's menu, above each at listed contexts; S fails 7(a)")
print("   ->", run({"S": {"r": (0, 0)}, "H21": {"r": (1, 1)}, "H2": {"r": (1, 2)}, "H3": {"r": (1, 3)},
                   "Hm": {"r": (1, 4)}, "H": {"r": (1, 5)}}, "S")[0])
print("  pick-star-ports: item 2 above (case 4 under either reading)")
print("  pick-reading: S's evidence value not stored -> the pair S-ordered is not derived; form refusal")
for e in (0.4, 0.6):
    pr = {"S": {"r": (0, e)}}
    pr.update({f"O{i}": {"r": (1, 0.5)} for i in range(3)})
    print(f"   if S's least e were {e}:", run(pr, "S")[0])
lr = draft("lesson-refusal-cap")
print("  lesson-refusal-cap: S excluded (", lr["A4"]["evaluations"][lr["A1"]["status_quo"]]["value"][:60], ")")
print("   ->", run({"S": {"r": (NEG,)}, "N1": {"r": (0,)}, "Nk": {"r": (0,)}, "Nks": {"r": (0,)}}, "S",
                  excluded={"S"})[0])
print("  carrier-per-act: equal rank ->", run({"tray": {"r": (1,)}, "board": {"r": (1,)}}, "board")[0])
print("  regime-l-terminal-value: item 1")
for slug in ("pick-mixed-signatures", "carry-learning-cost", "pick-star-size-bound", "puzzle-set-standard"):
    print(f"  {slug}: steps {list(draft(slug))}")
