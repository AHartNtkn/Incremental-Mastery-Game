"""Screen grade 4's in-scope problems for what each skill's uses read (note 156 §3; note 134 C1, C3).

    python3 content/grade4/procedure/domain/screen.py            (the sample stage)
    python3 content/grade4/procedure/domain/screen.py --choices  (the choice steps' rows only, as note 156 §4 holds them)

Note 156 asks, for each skill B, whether some use of B on a problem of D reads only givens, and otherwise
which units every use involves: E = {(A, B) : A in Inv(q, s) for every use (q, s) of B}. Note 134 C1 says no
sample of the admitted items certifies an "always", so every admitted item is screened; C3 screens by
sketch and traces the witnesses. Grade 4 has gone further than C3 asks: every in-scope item part is a
sampled problem in statements.json, and every sampled problem has a stored, step-checked worked solution
in bank/ (refused below if one is missing). So the screen reads the full traces, and the uses it
intersects are all the uses in D's support, not a sample of them.

Inv(q, s) is computed as procedure/dag.py computes it: the units of the steps whose products s reads,
followed back to the givens, and, for a choice, the step it is made on. Only the methods dag.py keeps
(choose_methods) are read; written anchors and the problems written to extend the bank (extend.json) are
not problems of the admitted items and are left out.

Where the release did not show an item's numbers, its numbers were transcribed from its description
(transcribed.json, LOG item 4). A number can only change which branch of a method runs, not where a
branch's inputs come from, so the screen also intersects over the released items alone and prints any
unit whose answer differs.

Prints one row per unit (choices first): in-scope uses, uses that read only givens, and the units every use involves.
It names units and families only (procedure/tasks.md §2: documents cite sampled problems by id only).
"""
import hashlib
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
PROC = HERE.parent
ROOT = PROC.parents[2]
sys.path.insert(0, str(ROOT / "procedure"))
sys.path.insert(0, str(HERE))
import construct  # noqa: E402
import dag  # noqa: E402
from mapping import MAP  # noqa: E402


def released():
    """{sampled problem id: True when some item part posing it shows its numbers in the release}."""
    tr = json.loads((HERE / "transcribed.json").read_text())
    out = {}
    for key, (fid, g) in MAP.items():
        gv = g if g is not None else tr[key]["givens"]
        pid = f"{fid}.{hashlib.sha256(json.dumps(gv, sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:8]}"
        out[pid] = out.get(pid, False) or g is not None
    return out


def uses():
    """{unit: [(problem id, family, Inv, producers, is a choice)]} over every in-scope problem's kept methods."""
    sampled = {x["id"] for x in json.loads((HERE / "statements.json").read_text())}
    rec = dag.traced_problems(PROC / "bank")
    missing = sorted(sampled - set(rec["items"]))
    if missing:
        sys.exit(f"in-scope problems with no stored worked solution: {missing}")
    P = construct.signature(PROC)
    base = set(P.BASE)
    aof = construct.atom_of(json.loads((PROC / "split.json").read_text()))
    items, _, _ = dag.choose_methods(rec["items"], aof, base)
    out = {}
    for i in sorted(sampled):
        for m in items[i].get("methods") or []:
            rt = dag.route_of(m)
            by = {}
            for sig, r, kind, ins, deps in rt:
                by.setdefault(sig, (r, deps))
            cone = {}

            def back(sig):
                if sig not in cone:
                    cone[sig] = set()
                    acc = set()
                    for d in by.get(sig, (None, []))[1]:
                        rd = by.get(d, (None,))[0]
                        if rd is not None and rd not in base:
                            acc.add(aof[rd])
                        acc |= back(d)
                    cone[sig] = acc
                return cone[sig]
            for sig, r, kind, ins, deps in rt:
                if r in base:
                    continue
                own = sig.split("#")[0]
                acc = set(back(own))
                if own != sig and by.get(own, (None,))[0] not in (None, *base):
                    acc.add(aof[by[own][0]])
                a = aof[r]
                acc.discard(a)
                prod = {aof[by[d][0]] for d in deps if d in by and by[d][0] not in base}
                out.setdefault(a, []).append((i, items[i]["family"], frozenset(acc), frozenset(prod), kind == "decision"))
    return out


def main(choices_only=False):
    rel = released()
    U = uses()
    rows, differ = [], []
    for a in sorted(U, key=lambda a: (not any(u[4] for u in U[a]), a)):
        us = U[a]
        always = frozenset.intersection(*(u[2] for u in us))
        stated = [u for u in us if not u[3] and not u[2]]
        fams = sorted({u[1] for u in us})
        rows.append((a, any(u[4] for u in us), len(us), len({u[0] for u in us}), len(fams), len(stated),
                     sorted({u[1] for u in stated}), sorted(always)))
        relu = [u[2] for u in us if rel.get(u[0])]
        if relu and frozenset.intersection(*relu) != always:
            differ.append((a, sorted(frozenset.intersection(*relu) - always)))
    print("| unit | choice | uses | problems | families | uses on givens only | every use involves |")
    print("|---|---|---|---|---|---|---|")
    for a, ch, n, p, f, s, sf, al in rows:
        if choices_only and not ch:
            continue
        sv = f"{s} ({', '.join(sf)})" if s else "0"
        print(f"| {a} | {'yes' if ch else ''} | {n} | {p} | {f} | {sv} | {', '.join(al) or 'nothing'} |")
    print()
    if choices_only:
        return
    print(f"{len(rows)} units used by in-scope problems; {sum(1 for r in rows if r[1])} of them choices.")
    print("Units whose 'every use involves' grows when only items with released numbers are read "
          "(the transcribed numbers take a branch the released ones do not; the answer above is over all):")
    for a, extra in differ:
        print(f"  {a}: + {', '.join(extra)}")
    if not differ:
        print("  none")


if __name__ == "__main__":
    main(choices_only="--choices" in sys.argv[1:])
