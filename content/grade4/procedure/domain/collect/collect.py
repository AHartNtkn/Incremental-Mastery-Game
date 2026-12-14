"""Grade 4's collected problems (P step 1), built from the collection files in this folder.

    python3 collect.py          # check every problem, write problems.json, collected.json and base.json

forms.py     every form a problem takes: what it gives and asks, in our own words
eureka4/     Eureka Math grade 4 Teacher Edition: every problem it solves in full, with its solution
im4.py       Illustrative Mathematics grade 4, every lesson and practice set
tests.py     the released items of MCAS grade 4 (2018-2026) and NYSTP grade 4 (2023-2026)
ours.py      problems and worked solutions we wrote, for parts the sources teach but solve no problem for
base.py      the base: what every one of those sources treats as already known

A problem is a form and the values of its givens. Places that pose the same form with the same givens are one
problem with every place listed. A given named `note` says where a value came from in the source (such as the
result of an earlier part); it belongs to the place, not to the problem.

Each place has a kind: "worked" (the source's teaching text works it), "solved" (the source sets it and prints a
full solution or sample student work showing one), "ours" (we wrote it and its solution), "exercise" or "review"
(set with no full solution printed). Worked, solved and ours places carry their solutions: each method the place
shows is a solution of its own (P step 1 stores the source's solution; a second method is a second solution).

problems.json   every problem with every place it was found, solved or not: the collecting job's record, which
                also answers job 3's yes/no questions (procedure/lookup.py).
collected.json  every problem that has a solution, with its solutions and nothing that says where it came from,
                as jobs 2 and 3 read it (procedure/solutions.py, procedure/tasks.md).
base.json       the base list without the evidence for it, which names the sources.
"""
import hashlib
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import base  # noqa: E402
import eureka4  # noqa: E402
import forms  # noqa: E402
import im4  # noqa: E402
import ours  # noqa: E402
import tests  # noqa: E402

for _f in sorted((HERE / "eureka4").glob("m*.py")):
    __import__(f"eureka4.{_f.stem}")

KINDS = {"exercise", "review", "worked", "solved", "ours"}
WITH_SOLUTION = {"worked", "solved", "ours"}


def key(form, givens):
    return form + " " + json.dumps(givens, sort_keys=True, ensure_ascii=False)


def digest(*parts):
    return hashlib.sha256(json.dumps(parts, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def places():
    return eureka4.PROBLEMS + im4.PROBLEMS + tests.PROBLEMS + ours.PROBLEMS


def build():
    errs, problems = [f"form {f!r} is defined twice" for f in forms.CLASHES], {}
    seen_refs = set()
    for p in places():
        where = {"source": p["source"], "ref": p["ref"], "kind": p["kind"]}
        givens = dict(p["givens"])
        if "note" in givens:
            where["note"] = givens.pop("note")
        sol = p.get("solution")
        here = f"{p['source']} {p['ref']}"
        if p["form"] not in forms.FORMS:
            errs.append(f"{here}: form {p['form']!r} is not in forms.py")
        if p["kind"] not in KINDS:
            errs.append(f"{here}: kind {p['kind']!r}")
        if (p["kind"] in WITH_SOLUTION) != bool(sol):
            errs.append(f"{here}: kind {p['kind']} {'needs' if p['kind'] in WITH_SOLUTION else 'has no'} solution")
        methods = sol if sol and isinstance(sol[0], list) else [sol] if sol else []
        if not all(isinstance(m, list) and m and all(isinstance(x, str) and x.strip() for x in m) for m in methods):
            errs.append(f"{here}: a solution is a list of its lines (or a list of methods, each such a list)")
        if methods:
            where["solutions"] = methods
        if not givens:
            errs.append(f"{here}: no givens")
        if (p["source"], p["ref"]) in seen_refs:
            errs.append(f"{here}: the same place twice")
        seen_refs.add((p["source"], p["ref"]))
        k = key(p["form"], givens)
        if k not in problems:
            gives, asks = forms.FORMS.get(p["form"], ("", ""))
            problems[k] = {"id": p["form"] + "-" + digest(k)[:8], "form": p["form"], "gives": gives, "asks": asks,
                           "givens": givens, "found": []}
        problems[k]["found"].append(where)
    for ref in im4.COVERAGE:
        if ("IM4", ref) in seen_refs:
            errs.append(f"IM4 {ref}: both a problem and a coverage entry")
    ids = [p["id"] for p in problems.values()]
    if len(ids) != len(set(ids)):
        errs.append("two problems share an id")
    used = {p["form"] for p in problems.values()}
    for f in forms.FORMS:
        if f not in used:
            errs.append(f"form {f!r} has no problem")
    return sorted(problems.values(), key=lambda p: p["id"]), errs


def blind(out):
    """collected.json: solved problems only, each solution once, nothing naming a source, a place or its kind.

    A solution's id is made from its place (source and ref), and job 2's divisions and job 3's labels are filed
    under it, so a place's ref is never reworded once written."""
    res = []
    for p in out:
        sols, texts = [], set()
        for w in p["found"]:
            for i, m in enumerate(w.get("solutions", [])):
                text = "\n".join(m)
                if text in texts:
                    continue
                texts.add(text)
                key = (w["source"], w["ref"]) if i == 0 else (w["source"], w["ref"], i)
                sols.append({"id": "s" + digest(*key)[:8], "ours": w["kind"] == "ours", "text": text})
        if sols:
            sols.sort(key=lambda s: s["id"])
            res.append({"id": "q" + digest(p["id"])[:10], "form": p["form"], "gives_what": p["gives"],
                        "asks": p["asks"], "gives": p["givens"], "solutions": sols})
    res.sort(key=lambda p: p["id"])
    assert len({b["id"] for b in res}) == len(res)
    return res


def main():
    out, errs = build()
    if errs:
        print("\n".join(errs))
        sys.exit(1)
    (HERE / "problems.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
    col = blind(out)
    (HERE / "collected.json").write_text(json.dumps(col, indent=1, ensure_ascii=False) + "\n")
    (HERE / "base.json").write_text(json.dumps([{"id": b["id"], "takes": b["takes"], "gives": b["gives"]}
                                                for b in base.BASE], indent=1, ensure_ascii=False) + "\n")
    by = {}
    for p in out:
        for w in p["found"]:
            by[(w["source"], w["kind"])] = by.get((w["source"], w["kind"]), 0) + 1
    nsol = sum(len(c["solutions"]) for c in col)
    print(f"{len(out)} problems of {len(forms.FORMS)} forms; {len(col)} collected with {nsol} solutions "
          f"({sum(1 for c in col for s in c['solutions'] if s['ours'])} ours); places: "
          + ", ".join(f"{s} {k} {v}" for (s, k), v in sorted(by.items())) + f"; {len(base.BASE)} base entries")


if __name__ == "__main__":
    main()
