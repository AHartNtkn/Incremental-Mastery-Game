"""P step 4, Translate (note 15 §7.18): part 2, the build record (rule 14), for Book I.

Reads the step types and their candidates (translation_types.json, written by tools/translate.py in the
types stage), makes the joint selection by procedure/construct.py's rule 11 (construct.select), and
writes translation.json: the published conventions, the selected type per step type (with its free
commits, note 91), each family's layout and parameter support, the refused types and families (rule
7(d), decision 2026-11-30 "A family refused under rule 7(d) is a reported obstruction") with their lost
mass. The commits the kit reads (TRANSLATE.md §5) are written for every posed problem by the instances
stage (tools/instances.py), by this file's commits_of.

The supports (§7.18 rule 12). A family's support is its skill's problems (tools/problems.py, the problems
stage: solved/<node>.json), each with step-checked worked solutions; there is no parameter set to certify.
It reads the skill side only through the skill definitions (../skills.json) and the posed problems, never
the bank or the domain (procedure/tasks.md).

Run from content/euclid-book1/procedure:
    python3 tools/record.py                       (writes translation.json; the pipeline's translate stage)
    python3 tools/record.py --preview FAMILY DIR  (one family's record to DIR/translation.json)
"""
import collections
import json
import multiprocessing
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE / "tools"))
import translate as T  # noqa: E402
C, P, M = T.C, T.P, T.M
DEFS = T.DEFS


def families():
    """The families (skills.json), and apart the written anchors' (one step posed alone), whose shelf is the
    whole palette."""
    fams = {f: {"id": f, **d} for f, d in DEFS["families"].items() if d.get("kind") != "anchor"}
    anchors = {f: {"id": f, **d, "palette": {"full": True, "mask": []}}
               for f, d in DEFS["families"].items() if d.get("kind") == "anchor"}
    return fams, anchors


def candidates():
    """The types stage's candidates, as construct.select reads them (mode, template, e, carrier, and the
    free commits beside e), with the ineligible ones kept for the refusal's reasons."""
    rec = json.loads((HERE / "translation_types.json").read_text())
    keep = ("mode", "template", "e", "carrier", "free_commits", "ineligible")
    return rec["conventions"], {r: [{k: c[k] for k in keep if k in c} for c in cs] for r, cs in rec["types"].items()}


def feasible(c):
    return not c.get("ineligible") and (c.get("e") is None and c.get("free_commits") or (c.get("e") or 0) > 0)


def rules_of(q):
    return {(("suppose" if st.get("kind") == "suppose" else st["rule"])) for t in q["traces"]
            for st, _, _ in M.walk(t["steps"], q["givens"])}


def option_faces(problems):
    """The words a method option's chip shows (book1-translate review 4, R4-2), from the stored traces, never
    typed: a method is described by the reason of the trace that chooses it (its plan step), and an option
    no trace chooses by its clause of the decision's feature ("option: words; ..."). Refuses two
    different descriptions of one option."""
    faces = {}

    def put(opt, words):
        words = words.strip()
        if faces.get(opt, words) != words:
            raise SystemExit(f"record: option {opt!r} is described two ways: {faces[opt]!r} and {words!r}")
        faces[opt] = words
    for q in problems:
        for t in q["traces"]:
            for st, _, _ in M.walk(t["steps"], q["givens"]):
                if st.get("kind") == "decision" and st.get("rule") == "plan":
                    put(str(st["result"]), st["reason"])
    for q in problems:
        for t in q["traces"]:
            for st, _, _ in M.walk(t["steps"], q["givens"]):
                if st.get("kind") == "decision" and st.get("rule") == "plan":
                    for clause in str(st.get("feature") or "").split("; "):
                        opt, sep, words = clause.partition(": ")
                        if sep and opt in map(str, st["options"]) and opt not in faces:
                            put(opt, words)
    return dict(sorted(faces.items()))


def support(fid, problems):
    n = sum(1 for q in problems if q["family"] == fid)
    return {"status": "certified", "method": "pool", "instances": n,
            "covers": "rule 12 over the skill's problems (solved/, tools/problems.py), each stored with worked solutions "
                      "step-checked as it was written; route conformance is the gates'"}


_JOBS = []


def _commits_at(i):
    """One occurrence's commit for its type's selected template (commits_of), or None."""
    rule, st, ctx, tpl = _JOBS[i]
    c = None
    for t, mode, m, a in T.counts(rule, st, ctx):
        if t != tpl or m is None:
            continue
        size = len(st.get("options") or []) if m == "free" else m
        listed, size, right = T.responses(t, rule, st, ctx, size)
        c = {"listed": listed, "size": size, "right": right, **({"free": True} if m == "free" else {})}
    return c


def commits_of(occ, types):
    """The commits the kit reads (TRANSLATE.md §5), per problem, trace and step: the listed responses,
    the template's number of distinct responses and the right one, for the selected template of every
    type in `types`; tools/instances.py writes every posed problem's by it. The occurrences
    are counted in parallel (each is independent), and written in their order."""
    global _JOBS
    _JOBS = [(rule, st, ctx, (types.get(rule) or {}).get("template")) for rule, os_ in sorted(occ.items())
             for st, ctx in os_]
    _JOBS = [j for j in _JOBS if j[3]]
    with multiprocessing.get_context("fork").Pool() as pool:
        got = pool.map(_commits_at, range(len(_JOBS)), chunksize=16)
    commits = {}
    for (rule, st, ctx, _), c in zip(_JOBS, got):
        if c is not None:
            commits.setdefault(ctx["problem"], {}).setdefault(str(ctx["trace"]), {})[ctx["at"]] = c
    _JOBS = []
    return commits


def record(only=None):
    conv, ct = candidates()
    fams, anchors = families()
    problems = [q for q in T.posed() if not only or q["family"] == only]
    used = {q["family"]: rules_of(q) for q in problems}
    fids = sorted(used)

    # rule 7(d): a type with no feasible candidate is refused, and so is every family that uses it
    obstructed = {r: "rule 7(d): no feasible template (" + "; ".join(
        f"{c['template']}: " + str(c.get("ineligible") or f"e = {c.get('e')}") for c in ct.get(r, [])) + ")"
        for r in sorted(set().union(*used.values())) if not any(feasible(c) for c in ct.get(r, []))}
    refused = {f: sorted(rs & set(obstructed)) for f, rs in used.items() if rs & set(obstructed)}
    keep = [f for f in fids if f not in refused]
    rules = sorted(set().union(*(used[f] for f in keep))) if keep else []

    layouts = {f: [{"id": T.LAYOUT["id"], "requires": {}, "medium_commits": 0, "sentences": 1, "cert_cost": 0,
                    "auxiliary_families": 0}] for f in fids}
    sel_t, sel_l = C.select({"types": {r: [c for c in ct[r] if not c.get("ineligible")] for r in rules},
                             "layouts": {f: layouts[f] for f in keep}}, rules, keep) if keep else ({}, {})

    types = dict(sel_t)
    for r, why in obstructed.items():
        types[r] = {"mode": None, "template": None, "refused": why}
    out_f = {}
    for f in fids:
        a = f in anchors
        rec = {"layout": T.LAYOUT["layout"], "layout_id": sel_l.get(f, T.LAYOUT["id"]),
               "success": "the one step committed and accepted by its production" if a
               else "every step of one stored method committed, each accepted by its production",
               "support": support(f, problems)}
        if f in refused:
            rec["refused"] = f"rule 7(d): its worked solutions use {', '.join(refused[f])}, which has no feasible template"
        out_f[f] = rec

    total = DEFS["weight_of"]
    lost = sum(DEFS["families"][f]["weight"] for f in refused if f in DEFS["families"])
    rec = {"about": "Book I's build record (note 15 §7.18 rule 14): written by tools/record.py from translation_types.json; "
                    "the selection is construct.select's (rule 11). Each family's support is its skill's problems "
                    "(tools/problems.py; §7.18 rule 12).",
           "conventions": conv, "media": [], "types": types, "families": out_f, "option_faces": option_faces(problems),
           "refused": {"types": obstructed,
                       "families": {f: {"reason": out_f[f]["refused"], "types": refused[f]} for f in sorted(refused)},
                       "lost_mass": {"weight": round(lost, 6), "of": round(total, 6),
                                     "share": round(lost / total, 6) if total else 0.0}},
           "candidates": {"types": {r: ct[r] for r in sorted(set().union(*used.values())) if r in ct},
                          "layouts": layouts},
           "columns": {}, "commits": {}}
    return rec


def main():
    if "--preview" in sys.argv:
        i = sys.argv.index("--preview")
        fid, out = sys.argv[i + 1], pathlib.Path(sys.argv[i + 2])
        rec = record(only=fid)
        out.mkdir(parents=True, exist_ok=True)
        dest = out / "translation.json"
    else:
        rec = record()
        dest = HERE / "translation.json"
    dest.write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n")
    print(f"record: {len(rec['types'])} step types, {len(rec['families'])} families "
          f"({len(rec['refused']['families'])} refused, {rec['refused']['lost_mass']['share']:.1%} of the in-scope weight), "
          f"-> {dest}")


if __name__ == "__main__":
    main()
