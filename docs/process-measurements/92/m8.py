#!/usr/bin/env python3
"""Note 94 §2, measurement M8: which defect kinds a construction could remove,
what an occurrence costs under inspection (c_k), what a comparable past
construction cost (C_k), and the occurrences per artefact (inputs of F̂_k).
Also writes the blinded sample for measurement M7 (note 92).

Hand-written input: m8-kinds.csv, per M5 kind: whether a function can decide
it under note 56 §§3 and 6 (yes / partly / no) with the reason, and for the
decidable kinds the past construction comparable to one that would remove it
(its files, defaulting to the tool's files in owners.json, and the review
series that judged it).

Computed here from m1.py's record, m5-kinds.csv and git:

- recurrence per kind: the share of its defects followed by another of the
  same kind, later in the same artefact or in another one (M5's two columns,
  either);
- c_k: for each review that found defects, the time from its commit to the
  next review of the same artefact (the fix and the full re-review), divided
  by the defects it found; c_k is the mean of that over the kind's
  occurrences. A review with no later review has no cost and is left out;
- C_k: from the first commit of the comparable construction's files to the
  first passing review in its series, or, with none yet, to HEAD's time as a
  lower bound;
- occurrences per artefact for each kind and artefact kind: count / series
  of that artefact kind.

--m7-sample writes m7-sample.csv: 20 theory and 10 content fix windows (a
review to the next review of the same artefact, with commits between) to
which M1 attributes at least one fix-made defect, and 10 windows (theory and
content) with none, drawn with a fixed seed and shuffled. Each row gives the
window's bounds (the review's commit and the next review's commit, with
their times), the fix commits between them, the artefact paths they changed,
the review the fix answers, and the time of the round's full re-review (from
the last fix commit to the next review's commit). M7 judges the window's
whole diff, `git diff <window_diff> -- <artefact_paths>`, not one commit:
window_diff runs from the review's commit (its parent where the review was
committed together with its fix) to the parent of the next review's commit. It does not say which windows made
defects; --m7-key prints that, for after M7's checks.

--m7b-sample writes m7b-sample.csv in the same format: the theory windows
with fix-made defects that existed when m7-sample.csv was drawn and that it
did not take (read from the committed m7-sample.csv, so M7's draw is not
redrawn), shuffled with seed SEED + 1, for a fresh blind checker.
--m7b-key prints which windows made how many defects.

Residual: grade 4 trace reviews 1 to 21 were committed together with their
fix, so a round's time there runs from one review-and-fix commit to the next.

Usage: python3 docs/process-measurements/92/m8.py [--repo PATH] [--m7-sample] [--m7-key] [--m7b-sample] [--m7b-key]
"""
import argparse
import csv
import json
import random
import statistics
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import m1  # noqa: E402

SEED = 9294
# m7-sample.csv was drawn at commit 2a1a078c; windows that close later did not exist then.
M7_DRAWN = datetime(2026, 11, 30, 1, 22, 9, tzinfo=timezone.utc)
NOT_ARTEFACT = lambda p: p in m1.RECORDS or p.endswith("ledger.json")  # noqa: E731


def windows(repo, R):
    """Every fix window: (series, review, next review, commits between)."""
    reviews, by_series, hist = R["reviews"], R["by_series"], R["hist"]
    out = []
    for s, revs in by_series.items():
        if s not in hist:
            hist[s] = m1.changes(repo, reviews[revs[0]]["specs"])
        for x, y in zip(revs, revs[1:]):
            a, b = reviews[x]["at"], reviews[y]["at"]
            cs = [c for c in hist[s] if a <= c[0] < b and any(not NOT_ARTEFACT(p) for p in c[3])]
            out.append(dict(series=s, kind=reviews[x]["kind"], review=x, next=y, start=a, end=b, commits=cs))
    return out


def construction_cost(repo, R, j, head_t):
    """C_k of the past construction m8-kinds.csv names for a kind: from the first
    commit of its files to the first passing review of its series, or to HEAD
    as a lower bound when none has passed."""
    reviews, by_series = R["reviews"], R["by_series"]
    if not j["comparable_tool"]:
        return f"none recorded ({j['comparable_note']})"
    files = [f for f in j["comparable_files"].split(";") if f]
    if not files:
        ow = json.loads(m1.git(repo, "show", "HEAD:procedure/owners.json"))
        files = [f for t in ow["tools"] if t["id"] == j["comparable_tool"] for f in t["files"]]
    hist = m1.changes(repo, [f":(glob){f}" for f in files])
    if not hist:
        return f"{j['comparable_tool']}: no commits found"
    t0 = hist[0][0]
    series = [s for s in j["comparable_series"].split(";") if s]
    passes = sorted((reviews[x]["at"], x) for s in series for x in by_series.get(s, [])
                    if reviews[x]["verdict"] == "pass" and reviews[x]["at"] > t0)
    if passes:
        t1, x = passes[0]
        return (f"{j['comparable_tool']}: {(t1 - t0).total_seconds() / 3600:6.1f} h "
                f"({t0:%m-%d %H:%M} to {x.split('/')[-1]} {t1:%m-%d %H:%M}); {j['comparable_note']}")
    return (f"{j['comparable_tool']}: >= {(head_t - t0).total_seconds() / 3600:6.1f} h "
            f"(since {t0:%m-%d %H:%M}, no passing review); {j['comparable_note']}")


def review_costs(W, defects):
    """Minutes of fix and full re-review per defect, for each review with a later review."""
    per_review = Counter(r["review_file"] for r in defects)
    return {w["review"]: (w["end"] - w["start"]).total_seconds() / 60 / per_review[w["review"]]
            for w in W if per_review[w["review"]]}


def write_sample(path, pick, reviews, prefix):
    """The blinded sample file: window bounds, fix commits, artefact paths and
    the round's full-review time, with nothing on which defects were made."""
    with open(path, "w", newline="") as fh:
        wr = csv.writer(fh, lineterminator="\n")
        wr.writerow(["window", "artefact_kind", "answers_review", "window_start_commit", "window_end_commit",
                     "window_start_time", "window_end_time", "window_diff", "fix_commits", "artefact_paths",
                     "last_fix_time", "full_review_minutes"])
        for i, w in enumerate(pick, 1):
            last = w["commits"][-1]
            paths = sorted({p for c in w["commits"] for p in c[3] if not NOT_ARTEFACT(p)})
            s0, s1 = reviews[w["review"]]["sha"], reviews[w["next"]]["sha"]
            # A review committed together with its fix (grade 4 trace reviews 1 to 21):
            # the window's diff starts at that commit's parent.
            base = f"{s0[:8]}^" if any(c[1] == s0 for c in w["commits"]) else s0[:8]
            wr.writerow([f"{prefix}{i:02d}", w["kind"], w["review"], reviews[w["review"]]["sha"][:8],
                         reviews[w["next"]]["sha"][:8], w["start"].isoformat(timespec="minutes"),
                         w["end"].isoformat(timespec="minutes"), f"{base}..{s1[:8]}^",
                         ";".join(c[1][:8] for c in w["commits"]),
                         ";".join(paths), last[0].isoformat(timespec="minutes"),
                         round((w["end"] - last[0]).total_seconds() / 60, 1)])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=str(HERE.parents[2]))
    ap.add_argument("--m7-sample", action="store_true")
    ap.add_argument("--m7-key", action="store_true")
    ap.add_argument("--m7b-sample", action="store_true")
    ap.add_argument("--m7b-key", action="store_true")
    a = ap.parse_args()
    repo = Path(a.repo)
    R = m1.record(repo)
    rows, reviews, by_series = R["rows"], R["reviews"], R["by_series"]
    kinds = {(k["review_file"], k["label"]): k["kind"] for k in csv.DictReader(open(HERE / "m5-kinds.csv", newline=""))}
    judged = {k["kind"]: k for k in csv.DictReader(open(HERE / "m8-kinds.csv", newline=""))}
    defects = [r for r in rows if r["defect"] == "yes" and r["class"] != "carried"]
    for r in defects:
        r["dk"] = kinds[(r["review_file"], r["label"])]
    missing = {r["dk"] for r in defects} - set(judged)
    if missing:
        sys.exit(f"m8-kinds.csv has no judgment for {sorted(missing)}")
    W = windows(repo, R)
    head_t = m1.m4.ts(m1.git(repo, "show", "-s", "--format=%aI", "HEAD").strip())

    if a.m7b_sample or a.m7b_key:
        # M7b: the theory windows with fix-made defects that M7 did not sample,
        # taken against the committed m7-sample.csv so that M7's draw is not redrawn.
        done = {r["answers_review"] for r in csv.DictReader(open(HERE / "m7-sample.csv", newline=""))}
        for w in W:
            w["made"] = sum(1 for r in defects if r["series"] == w["series"] and r["origin"] == "fix"
                            and r.get("_intro") and w["start"] <= r["_intro"][0] < w["end"])
        rest = sorted((w for w in W if w["commits"] and w["kind"] == "theory" and w["made"]
                       and w["review"] not in done and w["end"] <= M7_DRAWN), key=lambda w: w["review"])
        rng = random.Random(SEED + 1)
        rng.shuffle(rest)
        if a.m7b_key:
            for i, w in enumerate(rest, 1):
                print(f"B{i:02d} {w['series']} {w['review'].split('/')[-1]}: fix-made defects {w['made']}")
            return
        write_sample(HERE / "m7b-sample.csv", rest, reviews, "B")
        print(f"wrote m7b-sample.csv: {len(rest)} theory windows with fix-made defects not in m7-sample.csv; seed {SEED + 1}")
        return

    if a.m7_sample or a.m7_key:
        for w in W:
            w["made"] = sum(1 for r in defects if r["series"] == w["series"] and r["origin"] == "fix"
                            and r.get("_intro") and w["start"] <= r["_intro"][0] < w["end"])
        usable = [w for w in W if w["commits"] and w["kind"] in ("theory", "content") and w["end"] <= M7_DRAWN]
        rng = random.Random(SEED)
        pos_t = sorted((w for w in usable if w["kind"] == "theory" and w["made"]), key=lambda w: w["review"])
        pos_c = sorted((w for w in usable if w["kind"] == "content" and w["made"]), key=lambda w: w["review"])
        neg = sorted((w for w in usable if not w["made"]), key=lambda w: w["review"])
        pick = rng.sample(pos_t, min(20, len(pos_t))) + rng.sample(pos_c, min(10, len(pos_c))) + \
            rng.sample(neg, min(10, len(neg)))
        rng.shuffle(pick)
        if a.m7_key:
            for i, w in enumerate(pick, 1):
                print(f"W{i:02d} {w['series']} {w['review'].split('/')[-1]}: fix-made defects {w['made']}")
            return
        write_sample(HERE / "m7-sample.csv", pick, reviews, "W")
        print(f"wrote m7-sample.csv: {len(pick)} windows (theory with fix-made defects {min(20, len(pos_t))} of "
              f"{len(pos_t)}, content {min(10, len(pos_c))} of {len(pos_c)}, none {min(10, len(neg))} of {len(neg)}; seed {SEED})")
        return

    # Cost per occurrence: the window after the review that found it, over its defects.
    cost = review_costs(W, defects)

    print(f"M8 at {m1.git(repo, 'rev-parse', '--short', 'HEAD').strip()}: {len(defects)} defects in 20 kinds\n")
    print("Per kind: recurrence (later, same or other artefact), whether a function can decide it (note 56 §§3, 6),")
    print("c_k (mean and median minutes of fix and re-review per occurrence, over occurrences with a later review):")
    by_kind = defaultdict(list)
    for r in defects:
        by_kind[r["dk"]].append(r)
    order = sorted(by_kind, key=lambda k: -len(by_kind[k]))
    rec = {}
    for k in order:
        rs = by_kind[k]
        later = 0
        for r in rs:
            t = reviews[r["review_file"]]["at"]
            later += any(x is not r and x["dk"] == k and (reviews[x["review_file"]]["at"] > t) for x in defects)
        rec[k] = later / len(rs)
        cs = [cost[r["review_file"]] for r in rs if r["review_file"] in cost]
        ck = f"{statistics.mean(cs):6.1f} / {statistics.median(cs):5.1f} min over {len(cs):3}" if cs else "   no later review"
        flag = ">50%" if rec[k] > 0.5 else "    "
        print(f"  {k:19} {len(rs):4}  recurs {rec[k]:4.0%} {flag}  decidable {judged[k]['decidable']:7}  c_k {ck}")

    print("\nC_k: a past construction comparable to one that would remove the kind")
    print("(first commit of its files to the first passing review of its series; '>=' when none has passed):")
    for k in order:
        j = judged[k]
        if j["decidable"] == "no" or rec[k] <= 0.5:
            continue
        print(f"  {k:19} {construction_cost(repo, R, j, head_t)}")

    print("\nOccurrences per artefact (count / series of that artefact kind), the per-artefact rate of F̂_k:")
    nser = Counter(reviews[revs[0]]["kind"] for revs in by_series.values())
    print(f"  series: theory {nser['theory']}, tool {nser['tool']}, content {nser['content']}")
    for k in order:
        c = Counter(r["kind"] for r in by_kind[k])
        print(f"  {k:19} theory {c['theory'] / nser['theory']:5.2f}  tool {c['tool'] / nser['tool']:5.2f}  "
              f"content {c['content'] / nser['content']:5.2f}")
    print("\nReasons for each judgment are in m8-kinds.csv.")


if __name__ == "__main__":
    main()
