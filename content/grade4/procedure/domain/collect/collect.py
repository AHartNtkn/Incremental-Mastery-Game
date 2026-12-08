"""Grade 4's collected problems (P step 1), built from the collection files in this folder.

    python3 collect.py          # check every problem, write problems.json, solve_these.json and base.json

forms.py   every form a problem takes: what it gives and asks, in our own words
im4.py     Illustrative Mathematics grade 4, every lesson and practice set
tests.py   the released items of MCAS grade 4 (2018-2026) and NYSTP grade 4 (2023-2026)
base.py    the base: what every one of those sources treats as already known

A problem is a form and the values of its givens. Places that pose the same form with the same givens are one
problem with every place listed. A given named `note` says where a value came from in the source (such as the
result of an earlier part); it belongs to the place, not to the problem.

problems.json: every problem with every place it was found. solve_these.json: the same problems without where
any came from, as the solution-writing job reads them (procedure/tasks.md, job 2). base.json: the base list
without the evidence for it, which names the sources.
"""
import hashlib
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import base  # noqa: E402
import forms  # noqa: E402
import im4  # noqa: E402
import tests  # noqa: E402

KINDS = {"exercise", "worked", "review"}


def key(form, givens):
    return form + " " + json.dumps(givens, sort_keys=True, ensure_ascii=False)


def build():
    errs, problems = [], {}
    seen_refs = set()
    for p in im4.PROBLEMS + tests.PROBLEMS:
        where = {"source": p["source"], "ref": p["ref"], "kind": p["kind"]}
        givens = dict(p["givens"])
        if "note" in givens:
            where["note"] = givens.pop("note")
        if p["form"] not in forms.FORMS:
            errs.append(f"{p['source']} {p['ref']}: form {p['form']!r} is not in forms.py")
        if p["kind"] not in KINDS:
            errs.append(f"{p['source']} {p['ref']}: kind {p['kind']!r}")
        if not givens:
            errs.append(f"{p['source']} {p['ref']}: no givens")
        if (p["source"], p["ref"]) in seen_refs:
            errs.append(f"{p['source']} {p['ref']}: the same place twice")
        seen_refs.add((p["source"], p["ref"]))
        k = key(p["form"], givens)
        if k not in problems:
            i = p["form"] + "." + hashlib.sha256(k.encode()).hexdigest()[:8]
            gives, asks = forms.FORMS.get(p["form"], ("", ""))
            problems[k] = {"id": i, "form": p["form"], "gives": gives, "asks": asks, "givens": givens, "found": []}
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


def main():
    out, errs = build()
    if errs:
        print("\n".join(errs))
        sys.exit(1)
    (HERE / "problems.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
    blind = [{"id": "q" + hashlib.sha256(p["id"].encode()).hexdigest()[:10], "form": p["form"],
              "gives": p["gives"], "asks": p["asks"], "givens": p["givens"]} for p in out]
    blind.sort(key=lambda p: p["id"])
    assert len({b["id"] for b in blind}) == len(blind)
    (HERE / "solve_these.json").write_text(json.dumps(blind, indent=1, ensure_ascii=False) + "\n")
    (HERE / "base.json").write_text(json.dumps([{"id": b["id"], "takes": b["takes"], "gives": b["gives"]}
                                                for b in base.BASE], indent=1, ensure_ascii=False) + "\n")
    by = {}
    for p in out:
        for w in p["found"]:
            by[w["source"]] = by.get(w["source"], 0) + 1
    print(f"{len(out)} problems of {len(forms.FORMS)} forms; places found: "
          + ", ".join(f"{k} {v}" for k, v in sorted(by.items()))
          + f"; {len(base.BASE)} base entries")


if __name__ == "__main__":
    main()
