"""P step 4, Translate (note 15 §7.18): part 2, the build record (rule 14), for Book I.

Reads the step types and their candidates (translation_types.json, written by tools/translate.py in the
types stage), makes the joint selection by procedure/construct.py's rule 11 (construct.select), and
writes translation.json: the published conventions, the selected type per step type (with its free
commits, note 91), each family's layout and parameter support, the refused types and families (rule
7(d), decision 2026-11-30 "A family refused under rule 7(d) is a reported obstruction") with their lost
mass, and the commits the kit reads (TRANSLATE.md §5): per bank problem, trace and step, the listed
responses, the template's number of distinct responses and the right one.

The supports (§7.18 rule 12). A sampled family's support is its stored pool (tools/pool.py, the pool
stage): its sampled problem and the problems chosen farthest first from it, each with step-checked
worked solutions; there is no parameter set to certify. A family with no stored pool yet is
"outstanding", which check.py --stage translate reports by name. A written anchor has no parameters: its
Θ is its one stored, step-checked instance, so it is enumerated.

Run from content/euclid-book1/procedure:
    python3 tools/record.py                       (writes translation.json; the pipeline's translate stage)
    python3 tools/record.py --preview FAMILY DIR  (one family's record to DIR/translation.json)
"""
import collections
import csv
import glob
import json
import multiprocessing
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE / "tools"))
import translate as T  # noqa: E402
C, P, M = T.C, T.P, T.M


def bank():
    return [json.loads(pathlib.Path(f).read_text()) for f in sorted(glob.glob(str(HERE / "bank" / "*.json")))]


def families():
    fams = {f["id"]: f for f in json.loads((HERE / "domain" / "families.json").read_text())}
    anchors = {f["id"]: {**f, "palette": {"full": True, "mask": []}}
               for f in json.loads((HERE / "anchor_families.json").read_text())}
    return fams, anchors


def weights():
    """The in-scope weight of each family (domain/items.csv), the mass rule 12 and the refusals state."""
    w = collections.Counter()
    with open(HERE / "domain" / "items.csv", newline="") as fh:
        for r in csv.DictReader(fh):
            if str(r.get("in_scope", "")).strip().lower() in ("1", "true", "yes", "y"):
                w[r.get("family", "")] += float(r.get("weight") or 0)
    return w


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


def support(fid, fam, anchor):
    if anchor:
        C.enumerated_support({**fam, "id": fid})          # refuses a parameter an anchor should not have
        return {"status": "certified", "method": "enumerated", "thetas": [{}], "instances": 1, "anchor": fid,
                "covers": "rule 12 over a one-instance Θ: the anchor's stored trace, step-checked when written"}
    f = HERE / "pool" / f"{fid}.json"
    if not f.exists():
        return {"status": "outstanding", "method": "pool",
                "covers": "no stored pool (run the pool stage, tools/pool.py): an uncovered obligation, reported, not a pass"}
    p = json.loads(f.read_text())
    return {"status": "certified", "method": "pool", "pool": f"procedure/pool/{fid}.json", "instances": p["problems"],
            "covers": "rule 12 over the stored pool: the sampled problem and the chosen ones, each stored with worked "
                      "solutions step-checked as it was chosen (tools/pool.py); route conformance is the gates'"}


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
    type in `types`. tools/instances.py writes the stored instances' commits by it too. The occurrences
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
    problems = [q for q in bank() if not only or q["family"] == only]
    allf = {**fams, **anchors}
    occ = T.contexts(problems, allf)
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
               "support": support(f, allf[f], a)}
        if f in refused:
            rec["refused"] = f"rule 7(d): its worked solutions use {', '.join(refused[f])}, which has no feasible template"
        out_f[f] = rec

    # the commits the kit reads, for the selected template of every type the build keeps
    commits = commits_of(occ, types)

    w = weights()
    total = sum(w.values())
    lost = sum(w[f] for f in refused)
    rec = {"about": "Book I's build record (note 15 §7.18 rule 14): written by tools/record.py from translation_types.json; "
                    "the selection is construct.select's (rule 11). Each sampled family's support is its stored pool "
                    "(tools/pool.py; §7.18 rule 12).",
           "conventions": conv, "media": [], "types": types, "families": out_f, "option_faces": option_faces(problems),
           "refused": {"types": obstructed,
                       "families": {f: {"reason": out_f[f]["refused"], "types": refused[f]} for f in sorted(refused)},
                       "lost_mass": {"weight": round(lost, 6), "of": round(total, 6),
                                     "share": round(lost / total, 6) if total else 0.0}},
           "candidates": {"types": {r: ct[r] for r in sorted(set().union(*used.values())) if r in ct},
                          "layouts": layouts},
           "columns": {}, "commits": commits}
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
    n = sum(len(s) for q in rec["commits"].values() for s in q.values())
    print(f"record: {len(rec['types'])} step types, {len(rec['families'])} families "
          f"({len(rec['refused']['families'])} refused, {rec['refused']['lost_mass']['share']:.1%} of the in-scope weight), "
          f"{n} commits -> {dest}")


if __name__ == "__main__":
    main()
