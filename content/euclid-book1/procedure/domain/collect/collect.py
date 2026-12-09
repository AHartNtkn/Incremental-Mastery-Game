"""Book I's collected problems (P step 1), built from the transcripts in found/.

    python3 collect.py          # check every transcript, write problems.json, collected.json and base.json

A transcript found/<source>.<part>.txt holds what one part of one source sets on Book I, one problem
per line, in the source's order:

    @source <source id in sources.json>
    @doc <archive.org identifier of the copy read>
    @kind worked example | exercise | examination
    <number as printed>|<line in the copy's OCR text>|<asks kind>|<gives>|<asks>

<gives> lists what the problem gives, separated by "; ": the points, lines, figures, magnitudes and
relations themselves, never the source's story or wording (P "A source's story is presentation").
<asks> is what it asks for; on a "=" line it may say how the source solves the problem there, where
that differs from the solutions already recorded. The asks kind is one letter:
    R  a relation to be shown to hold
    C  a figure or point to be constructed
    V  a magnitude or number to be found
    P  where a point or figure lies
    L  a locus
    N  how many figures satisfy the requirement
No answer format is kept (P step 1). A line whose gives is "=<problem id>" records that the source sets
a problem already collected from another source, with the same gives and asks; it adds the source to
that problem and makes no new problem. The id may also be that of another "=" line, which stands for
the problem that line names.

Each place a problem was found records whether the source prints a full solution of it there ("solved"):
whether cut.py found one, in solutions.json, which also holds the solution's text.

Each source in sources.json lists under "assumes" what it says the student already knows before
starting, each with its line in the copy read and its words; a source that says nothing lists none.
No source sets problems on earlier work only as review: everything a source sets is on its own
subject, and computing with numbers is outside the domain (DOMAIN.md).

The base (P "Where the graph starts") is what every collected source treats as already known, so it
is every "what" that every source in sources.json lists. A source that lists nothing leaves the base
empty, and then every step of every solution belongs to a skill.

ours.json: solutions of our own, {"<problem id>": {"text": ...}}, for a result that collected solutions cite but no
source solves in full. The problem is the one problems.json already holds, or a new one named ours.<name> with its
gives, asks_kind (a letter above) and asks. Each is written by its own writer, from the problem alone, using
only results inside the domain (DOMAIN.md); its solution's id is fixed by the problem it solves.

Parts taught but solved by no problem (P step 1). Every chapter and section heading of every source's teaching
parts, and of the parts of those sources not collected, was read; a section counts as taught where the source
explains its subject there, not where it only sets exercises. Each such section has at least one problem on its
subject that some source solves in full (a source's sections outside Book I's domain, DOMAIN.md, aside), so no
problem of ours is needed for that. A source added later is checked the same way.

problems.json: every problem with every place it was found. collected.json: the problems some source solves in
full, each with every source's solution, as job 2 reads them (procedure/solutions.py gives the format): no
problem, given or solution says where it came from. A solution's id is fixed by the place that prints it, so ids
stay the same when other solutions are added or dropped. base.json: the base, by name, without the evidence for it, which names the
sources.
"""
import hashlib
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
KINDS = {"R": "relation", "C": "construction", "V": "value", "P": "position", "L": "locus", "N": "count"}
SOURCE_KINDS = {"worked example", "exercise", "examination"}


def pid(source, part, number):
    return f"{source}.{part}.{re.sub(r'[^A-Za-z0-9.]+', '', number)}"


def read(path, sources, errs):
    head, rows = {}, []
    source, part = path.stem.split(".", 1)
    for n, line in enumerate(path.read_text().splitlines(), 1):
        if not line.strip():
            continue
        if line.startswith("@"):
            k, _, v = line[1:].partition(" ")
            head[k] = v.strip()
            continue
        f = line.split("|")
        if len(f) != 5:
            errs.append(f"{path.name}:{n}: {len(f)} fields, not 5")
            continue
        number, at, kind, gives, asks = (x.strip() for x in f)
        if kind not in KINDS:
            errs.append(f"{path.name}:{n}: asks kind {kind!r}")
        if not at.isdigit():
            errs.append(f"{path.name}:{n}: line {at!r} is not a number")
        if not asks and not gives.startswith("="):
            errs.append(f"{path.name}:{n}: nothing asked")
        rows.append((n, number, int(at) if at.isdigit() else 0, kind, gives, asks))
    if head.get("source") != source:
        errs.append(f"{path.name}: @source {head.get('source')!r} is not the file's source {source!r}")
    if source not in sources:
        errs.append(f"{path.name}: source {source!r} is not in sources.json")
    if head.get("kind") not in SOURCE_KINDS:
        errs.append(f"{path.name}: @kind {head.get('kind')!r}")
    if not head.get("doc"):
        errs.append(f"{path.name}: no @doc")
    return source, part, head, rows


def build():
    errs = []
    sources = {s["id"]: s for s in json.loads((HERE / "sources.json").read_text())}
    solutions = json.loads((HERE / "solutions.json").read_text())
    problems, refs, alias = {}, [], {}
    for path in sorted((HERE / "found").glob("*.txt")):
        source, part, head, rows = read(path, sources, errs)
        parts = {q["part"]: q for q in sources.get(source, {}).get("parts", [])}
        if source in sources and part not in parts:
            errs.append(f"{path.name}: part {part!r} is not one of {source}'s parts in sources.json")
        printed = solutions.get(path.stem, {})
        numbers = [r[1] for r in rows]
        for n, number, at, kind, gives, asks in rows:
            key = number if numbers.count(number) == 1 else f"{number}@{at}"
            where = {"source": source, "doc": head.get("doc"), "line": at, "number": number,
                     "kind": head.get("kind"), "solved": key in printed}
            if key in printed:
                where["text"] = printed[key]["text"]   # for collected.json only
                where["solution"] = solution_id(f"{path.stem}.{key}")
            if gives.startswith("="):
                if asks:
                    where["shows"] = asks
                refs.append((path.name, n, gives[1:].strip(), where))
                alias[pid(source, part, number)] = gives[1:].strip()
                continue
            i = pid(source, part, number)
            if i in problems:
                errs.append(f"{path.name}:{n}: problem id {i} twice")
            problems[i] = {"id": i, "gives": [g.strip() for g in gives.split(";") if g.strip()],
                           "asks_kind": KINDS.get(kind, kind), "asks": asks, "found": [where]}
    for name, n, target, where in refs:
        seen = {target}
        while target in alias and target not in problems:   # a "=" place names the problem it holds
            target = alias[target]
            if target in seen:
                break
            seen.add(target)
        if target not in problems:
            errs.append(f"{name}:{n}: =({target}) is no collected problem")
        else:
            problems[target]["found"].append(where)
    ours = json.loads((HERE / "ours.json").read_text()) if (HERE / "ours.json").exists() else {}
    for i, o in ours.items():
        if i not in problems:
            if not (i.startswith("ours.") and o.get("gives") and o.get("asks") and o.get("asks_kind") in KINDS):
                errs.append(f"ours.json {i}: no such problem; a new one is named ours.<name> and needs gives, asks_kind "
                            f"and asks")
                continue
            problems[i] = {"id": i, "gives": o["gives"], "asks_kind": KINDS[o["asks_kind"]], "asks": o["asks"], "found": []}
        if not o.get("text"):
            continue   # written when its writer returns
        problems[i]["found"].append({"source": "ours", "solved": True, "text": o["text"], "ours": True,
                                     "solution": solution_id(f"ours.{i}")})
    for s in sources.values():
        for a in s.get("assumes", []):
            if not (a.get("what") and isinstance(a.get("line"), int) and a.get("says")):
                errs.append(f"sources.json {s['id']}: an assumes entry needs what, line and says")
    return problems, errs


def base(sources):
    """Every "what" that every source lists under assumes."""
    shared = None
    for s in sources:
        own = {a["what"] for a in s.get("assumes", [])}
        shared = own if shared is None else shared & own
    return sorted(shared or ())


def blind_id(problem_id):
    """An id that says nothing of where the problem came from, and holds no dot."""
    return "q" + hashlib.sha256(problem_id.encode()).hexdigest()[:10]


def solution_id(place):
    """A solution's id: fixed by the place that prints it, so it stays the same when other solutions come or go,
    and says nothing of where that is."""
    return "s" + hashlib.sha256(("solution " + place).encode()).hexdigest()[:8]


def main():
    problems, errs = build()
    if errs:
        print("\n".join(errs))
        sys.exit(1)
    out = sorted(problems.values(), key=lambda p: p["id"])
    collected = []
    for p in out:
        texts = [(w.pop("solution"), w.pop("text"), w.pop("ours", False)) for w in p["found"] if "text" in w]
        p["found"] = [w for w in p["found"] if w["source"] != "ours"]
        if texts:
            collected.append({"id": blind_id(p["id"]),
                              "gives": {f"g{i}": g for i, g in enumerate(p["gives"], 1)},
                              "asks": p["asks"],
                              "solutions": [{"id": i, "ours": o, "text": t} for i, t, o in texts]})
    collected.sort(key=lambda p: p["id"])
    (HERE / "problems.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
    (HERE / "collected.json").write_text(json.dumps(collected, indent=1, ensure_ascii=False) + "\n")
    sources = json.loads((HERE / "sources.json").read_text())
    shared = base(sources)
    (HERE / "base.json").write_text(json.dumps([{"id": w} for w in shared], indent=1, ensure_ascii=False) + "\n")
    stating = sum(1 for s in sources if s.get("assumes"))
    by = {}
    for p in out:
        for w in p["found"]:
            by[w["source"]] = by.get(w["source"], 0) + 1
    print(f"{len(out)} problems; found in: " + ", ".join(f"{k} {v}" for k, v in sorted(by.items())))
    print(f"places printing a full solution: {sum(w['solved'] for p in out for w in p['found'])} of "
          f"{sum(len(p['found']) for p in out)}; problems with at least one: "
          f"{sum(any(w['solved'] for w in p['found']) for p in out)} of {len(out)}")
    print(f"collected.json: {len(collected)} problems, {sum(len(p['solutions']) for p in collected)} solutions")
    print(f"base: {len(shared)} entries; {stating} of {len(sources)} sources state what they assume")


if __name__ == "__main__":
    main()
