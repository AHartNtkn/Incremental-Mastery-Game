#!/usr/bin/env python3
"""Note 92 §2.4, measurement M5: defect kinds, their recurrence, and how fixes
that introduce defects were made (the inputs of decisions C3 and C9).

Hand-written input: m5-kinds.csv gives, for every defect row of
m1-findings.csv (defect = yes, not a carried repeat), its kind, meaning the
governing rule it violates (KINDS below), and for fix-introduced defects
whether the review text records that the fix followed the reviewer's own
wording ("yes"; otherwise "not recorded"). Everything else is computed here,
from m1.py's record (git history and the review files):

- per kind: count, artefact kinds, series, origin, and recurrence: whether a
  defect of the same kind is found later in another artefact (a different
  series), and in a later round of the same artefact;
- per fix-introduced defect: the kind of fix that made it, read from the
  files the introducing commit changed in the artefact (text patch: prose
  only; data edit: data files without code; tool recomputation: a tool's code
  changed and its outputs regenerated), and whether that commit's thread was
  the artefact's author (builder, or creator where no tool owned it);
- ι by kind of fix and by author: for each fix window (from a review to the
  next review of the same artefact), the defects the window fixed (the
  review's defects) and the defects the next reviews attribute to that
  window's fix, grouped by the window's kind and its authors.

Residual: a rederivation written in prose cannot be told from a text patch by
the files changed, so prose rederivations count as text patches. The kind of
each defect is a judgment (W9: no function decides it).

Usage: python3 docs/theory/92-measurements/m5.py [--repo PATH] [--csv OUT]
"""
import argparse
import csv
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import m1  # noqa: E402

KINDS = {
    "step-omitted": "a step the learner takes is missing or folded into another (note 15 §7.16 rules 1, 3, 8)",
    "step-not-taken": "a step a learner would not take: redundant, repeated, too fine, a detour (§7.16 rule 2)",
    "choice-untraced": "a decision, method or case neither traced nor refused, not computed, or misplaced (§7.16 rules 10-11, §7.12 item 3)",
    "method-untaught": "the traced method is not the taught one (§7.16 rule 11)",
    "false-text": "a reason, feature, label, answer or record states what is false or more than holds (§7.16 rules 1, 6; §7.18 rule 14)",
    "keying": "one act under several keys, or several acts under one key (§7.15 items 9-10)",
    "production-unsound": "a production or construction accepts a binding it must refuse or grants more than its source",
    "domain-range": "instances, parameters, boxes or certified ranges outside or short of the declared range (note 39 S4, §7.18 rule 12, notes 59-74)",
    "sample-record": "sampling, transcription, classing or provenance of the domain (notes 39, 50)",
    "derivation": "a claim, result or proposition that is false or not derived, or a premise or scope that does not hold (CLAUDE.md rules 1-2; A4)",
    "misread-rule": "a governing text read wrongly or applied beyond its words (CLAUDE.md rule 1)",
    "unsourced": "an input, value, convention or reading not from its source, or presented as derived (CLAUDE.md rules 1-2; A2)",
    "count": "a reported number that does not reproduce (W1; CLAUDE.md rule 3)",
    "two-versions": "stale text, a missing banner, or a superseded rule still in use (repo convention: never two live versions)",
    "unconstructed": "a value typed by hand, a check that certifies its list or cannot fail, or a change without its decision entry (CLAUDE.md rules 12-13, note 56)",
    "check-gap": "a tool or check that crashes, misses a case it claims, or refuses what it should accept (W2; the tool's governing rule)",
    "unreproducible": "an output that does not reproduce from its inputs (CLAUDE.md rule 13, note 66)",
    "player-facing": "what the player sees misleads or cannot be predicted (docs/design.md screen philosophy, vision)",
    "unmigrated": "work in flight not migrated or a residual not stated (W9, W10)",
    "dag-rule": "a DAG built against note 15 §§7.13-7.14 (legacy build)",
}
CODE = (".py", ".ts", ".tsx", ".js", ".jl", ".sh")


def fix_kind(paths):
    if any(p.endswith(CODE) for p in paths):
        return "tool recomputation"
    if any(not p.endswith(".md") for p in paths):
        return "data edit"
    return "text patch"


def author_of(ok):
    return {"yes": "author", "creator-yes": "author", "no": "other thread",
            "creator-no": "other thread"}.get(ok, "unknown")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=str(HERE.parents[2]))
    ap.add_argument("--csv")
    a = ap.parse_args()
    repo = Path(a.repo)
    R = m1.record(repo)
    rows, reviews, by_series, labels, hist = R["rows"], R["reviews"], R["by_series"], R["labels"], R["hist"]
    kinds = {(k["review_file"], k["label"]): k for k in csv.DictReader(open(HERE / "m5-kinds.csv", newline=""))}
    bad = [k["kind"] for k in kinds.values() if k["kind"] not in KINDS]
    if bad:
        sys.exit(f"m5-kinds.csv names kinds outside KINDS: {sorted(set(bad))}")
    defects = [r for r in rows if r["defect"] == "yes" and r["class"] != "carried"]
    missing = [(r["review_file"], r["label"]) for r in defects if (r["review_file"], r["label"]) not in kinds]
    if missing:
        sys.exit(f"{len(missing)} defect rows have no kind in m5-kinds.csv, e.g. {missing[:3]}")
    for r in rows:
        k = kinds.get((r["review_file"], r["label"]))
        r.update(defect_kind=k["kind"] if k else "", reviewer_wording=k["reviewer_wording"] if k else "",
                 fix_kind="", fix_author="", recurs_elsewhere="", recurs_same="")
    for r in defects:
        rv = reviews[r["review_file"]]
        later_other = [x for x in defects if x["defect_kind"] == r["defect_kind"] and x["series"] != r["series"]
                       and reviews[x["review_file"]]["at"] > rv["at"]]
        later_same = [x for x in defects if x["defect_kind"] == r["defect_kind"] and x["series"] == r["series"]
                      and x["round"] > r["round"]]
        r["recurs_elsewhere"] = "yes" if later_other else "no"
        r["recurs_same"] = "yes" if later_same else "no"
        if r["origin"] == "fix" and r.get("_intro"):
            r["fix_kind"] = fix_kind(r["_intro"][3])
            r["fix_author"] = author_of(r["by_builder"])

    print(f"M5 defect kinds at {m1.git(repo, 'rev-parse', '--short', 'HEAD').strip()}: "
          f"{len(defects)} defects (M1 rows judged defects, carried repeats left out)\n")
    print("By kind: defects (theory/tool/content), series, present at first review / made by a fix,")
    print("and recurrence: share found again later in another artefact, and in a later round of the same one")
    by_kind = defaultdict(list)
    for r in defects:
        by_kind[r["defect_kind"]].append(r)
    for kd, rs in sorted(by_kind.items(), key=lambda kv: -len(kv[1])):
        c = Counter(r["kind"] for r in rs)
        o = Counter(r["origin"] for r in rs)
        ser = {r["series"] for r in rs}
        el = sum(r["recurs_elsewhere"] == "yes" for r in rs)
        sm = sum(r["recurs_same"] == "yes" for r in rs)
        print(f"  {kd:19} {len(rs):4} ({c['theory']:3}/{c['tool']:3}/{c['content']:3})  series {len(ser):2}  "
              f"first {o['first']:3} fix {o['fix']:3}  elsewhere later {el / len(rs):4.0%}  same later {sm / len(rs):4.0%}")
    print("\n  Kinds and the rule each violates:")
    for kd, txt in KINDS.items():
        print(f"    {kd}: {txt}")

    print("\nKinds of the defects that fixes made (origin fix), by artefact kind")
    for ak in ("theory", "tool", "content"):
        c = Counter(r["defect_kind"] for r in defects if r["origin"] == "fix" and r["kind"] == ak)
        print(f"  {ak:8} " + ", ".join(f"{k} {n}" for k, n in c.most_common()))

    fixd = [r for r in defects if r["origin"] == "fix" and r["fix_kind"]]
    print(f"\nFix-introduced defects by the kind of fix that made them ({len(fixd)} attributed)")
    for ak in ("theory", "tool", "content"):
        c = Counter((r["fix_kind"], r["fix_author"]) for r in fixd if r["kind"] == ak)
        if c:
            print(f"  {ak:8} " + ", ".join(f"{fk} by {au} {n}" for (fk, au), n in sorted(c.items())))
    rw = Counter(r["reviewer_wording"] for r in defects if r["origin"] == "fix")
    print(f"  the fix followed the reviewer's own wording (recorded in the review): {rw['yes']} of {sum(rw.values())}")

    # ι by window: defects a fix window fixed, and defects later attributed to it.
    print("\nι by kind of fix window and by its authors (defects made / defects fixed)")
    win = Counter()
    for s, revs in by_series.items():
        order = [x for x in revs]
        for i, x in enumerate(order[:-1]):
            fixed = [r for r in defects if r["review_file"] == x and r["class"] == "defect"]
            if not fixed:
                continue
            start, stop = reviews[x]["at"], reviews[order[i + 1]]["at"]
            cs = [c for c in hist.get(s, []) if start <= c[0] < stop
                  and any(p not in m1.RECORDS and not p.endswith("ledger.json") for p in c[3])]
            made = [r for r in defects if r["series"] == s and r["origin"] == "fix" and r.get("_intro")
                    and start <= r["_intro"][0] < stop]
            if not cs:
                continue
            wk = fix_kind([p for c in cs for p in c[3]])
            auth = {author_of(r["by_builder"]) for r in made} or {"author"}
            au = auth.pop() if len(auth) == 1 else "mixed"
            ak = reviews[x]["kind"]
            win[(ak, wk, "n")] += 1
            win[(ak, wk, "fixed")] += len(fixed)
            win[(ak, wk, "made")] += len(made)
            win[(ak, au, "an")] += 1
            win[(ak, au, "afixed")] += len(fixed)
            win[(ak, au, "amade")] += len(made)
    for ak in ("theory", "tool", "content"):
        for wk in ("text patch", "data edit", "tool recomputation"):
            n = win[(ak, wk, "n")]
            if n:
                fx, md = win[(ak, wk, "fixed")], win[(ak, wk, "made")]
                print(f"  {ak:8} {wk:19} windows {n:3}  made {md:4} / fixed {fx:4} = {md / fx:.2f}")
    print("  by the threads that made the attributed defects (a window with none counts as its author's):")
    for ak in ("theory", "tool", "content"):
        for au in ("author", "other thread", "mixed"):
            n = win[(ak, au, "an")]
            if n:
                fx, md = win[(ak, au, "afixed")], win[(ak, au, "amade")]
                print(f"  {ak:8} {au:19} windows {n:3}  made {md:4} / fixed {fx:4} = {md / fx:.2f}")

    if a.csv:
        cols = ["review_file", "label", "series", "round", "kind", "defect", "class", "origin", "related",
                "defect_kind", "recurs_elsewhere", "recurs_same", "intro_commit", "intro_thread", "by_builder",
                "fix_kind", "fix_author", "reviewer_wording"]
        with open(a.csv, "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore", lineterminator="\n")
            w.writeheader()
            w.writerows(defects)


if __name__ == "__main__":
    main()
