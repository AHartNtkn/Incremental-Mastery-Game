#!/usr/bin/env python3
"""Note 92 C10, measurement M13: why a theory note takes many rounds, on the
two-reviewer-era series (notes 97 from its paired rounds, 98, 99, 100, 101).

Hand-written input, m13-findings.csv: one row per labelled finding of every
review of these series (notes the reviewers mark "not findings" are left out,
since they do not fail a round):
  cls        (a) defect: a defect on the note's declared question (its rule,
             derivation, options or exit), shown under W1; side: a false or
             unshown claim the conclusion and the rule do not rest on (a count,
             a record fact, an effect on grade 4); citation: a citation, label,
             status line, rendering or stale-text issue; off: outside the
             declared question; nondefect: not a defect under W1.
  kind       M5's kind (m5.py KINDS).
  pair       the other reader's finding in the same round that reports the
             same fault (review:label), for (d).
  repeat_of  an earlier finding the review says is still present.
  quote      a phrase of the note that the finding is about, used for (b);
  origin_hand where no phrase locates it: first, before (97: before its
             paired rounds), or fix:k.
  minor      y where the reviewer marks it minor or a nit.

Computed here from git and the review files:
- (b) origin: a finding of round 1 is present at round 1. Otherwise the first
  commit of the note whose text (whitespace, `*` and backticks ignored) holds
  the quote; text present at round 1's reviewed commit is "first", text added
  after round k's reviewed commit and by round k+1's is "fix:k" when the
  adding commit names a review or round, else "added:k".
- (c) whether a finding of the same kind was reported earlier in the note;
- (e) per failed round, the cycle (one round's reviewed commit to the
  next's), the author's resubmit time (from the round's first review commit
  to the next round's reviewed commit; reviews reach the author as messages,
  so it is negative where the revision landed before the review file) and the
  fix diff (lines added + deleted in the note between the two reviewed
  commits);
- per note: λ, findings that are not defects on the question per review per
  round (side + citation + off + nondefect, each reviewer counted); ι, distinct
  fix-made findings per distinct finding fixed (defects only, and all
  classes); D₀, distinct defects present at round 1 found over the series,
  with a Chapman estimate from round 1's two readers; and the share of
  fix-made findings whose kind is one the fix answered (the kinds of the
  findings named in the adding commit's subject, else of the round it
  answered).

Usage: python3 docs/process-measurements/92/m13.py [--repo PATH] [--csv OUT]
  (m13-computed.csv is --csv m13-computed.csv: the findings with origin, (c) and (d).)
"""
import argparse
import csv
import re
import statistics
import subprocess
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
NOTES = {"97": "97-reviewer-focus", "98": "98-ranking-degenerate-contexts",
         "99": "99-ranking-one-result-many-bindings", "100": "100-binding-counts-grade4",
         "101": "101-chart-cells-across-methods"}
# Note 97's reviews 1-4 had one reader each; its paired rounds are reviews 5-10.
ROUND_97 = {5: 1, 6: 1, 7: 2, 8: 2, 9: 3, 10: 3}
NOT_DEFECT = ("side", "citation", "off", "nondefect")


def git(repo, *a):
    return subprocess.run(["git", *a], cwd=repo, capture_output=True, text=True, check=True).stdout


def ts(s):
    return datetime.fromisoformat(s.strip())


def norm(s):
    return re.sub(r"\s+", " ", re.sub(r"[*`]", "", s)).strip()


def reviews(repo, note):
    out = {}
    for f in sorted((repo / "docs/reviews/theory").glob(f"{NOTES[note]}-review-*.md")):
        m = re.match(r".*-review-(\d+)\.md$", f.name)
        if not m:
            continue
        n = int(m.group(1))
        text = f.read_text()
        head = text.splitlines()[0]
        rnd = ROUND_97.get(n) if note == "97" else (int(re.search(r"round (\d+)", head).group(1))
                                                     if re.search(r"round (\d+)", head) else None)
        if rnd is None:
            continue
        at = re.search(r"at\s+`?([0-9a-f]{7,40})", text)
        added = git(repo, "log", "--diff-filter=A", "--format=%aI", "--", str(f.relative_to(repo))).split()
        out[n] = dict(round=rnd, at=at.group(1) if at else None, added=ts(added[-1]) if added else None)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=str(HERE.parents[2]))
    ap.add_argument("--csv")
    a = ap.parse_args()
    repo = Path(a.repo)
    rows = list(csv.DictReader(open(HERE / "m13-findings.csv", newline="")))
    print(f"M13 at {git(repo, 'rev-parse', '--short', 'HEAD').strip()}: {len(rows)} findings, notes "
          + ", ".join(sorted({r['note'] for r in rows}, key=int)) + "\n")
    out_rows = []
    summary = []
    for note in sorted({r["note"] for r in rows}, key=int):
        F = [r for r in rows if r["note"] == note]
        rv = reviews(repo, note)
        for r in F:
            if int(r["review"]) not in rv:
                raise SystemExit(f"note {note} review {r['review']}: no such review file with a round")
        path = f"docs/theory/{NOTES[note]}-resolution.md"
        hist = [l.split(" ", 2) for l in git(repo, "log", "--reverse", "--format=%H %aI %s", "--", path).splitlines()]
        when = {h: ts(t) for h, t, _ in hist}
        subj = {h: s for h, _, s in hist}
        text_cache = {}

        def text_at(h):
            if h not in text_cache:
                text_cache[h] = norm(git(repo, "show", f"{h}:{path}"))
            return text_cache[h]

        def full(sha):
            return git(repo, "rev-parse", sha).strip()

        # Each round's reviewed commit (the later one where the two readers differ) and review times.
        rounds = defaultdict(lambda: dict(at=None, reviews=[], last_review=None, first_review=None))
        for n, v in rv.items():
            R = rounds[v["round"]]
            R["reviews"].append(n)
            if v["at"]:
                h = full(v["at"])
                if R["at"] is None or ts(git(repo, "show", "-s", "--format=%aI", h)) > ts(git(repo, "show", "-s", "--format=%aI", R["at"])):
                    R["at"] = h
            if v["added"] and (R["last_review"] is None or v["added"] > R["last_review"]):
                R["last_review"] = v["added"]
            if v["added"] and (R["first_review"] is None or v["added"] < R["first_review"]):
                R["first_review"] = v["added"]
        rnums = sorted(rounds)
        rtime = {k: ts(git(repo, "show", "-s", "--format=%aI", rounds[k]["at"])) for k in rnums}
        first_round = rnums[0]

        def origin(r):
            if int(r["round"]) == first_round:
                return "first", None
            if r["origin_hand"]:
                return r["origin_hand"], None
            q = norm(r["quote"])
            for h, _, _ in hist:
                if when[h] > rtime[int(r["round"])]:
                    break
                if q in text_at(h):
                    t = when[h]
                    if t <= rtime[first_round]:
                        return "first", h
                    k = max(x for x in rnums if rtime[x] < t)
                    tag = "fix" if re.search(r"review|round|apply", subj[h], re.I) else "added"
                    return f"{tag}:{k}", h
            raise SystemExit(f"note {note} review {r['review']} {r['label']}: quote {r['quote']!r} not found")

        for r in F:
            r["origin"], r["intro"] = origin(r)
        # Distinct findings: union of pairs; repeats fold into what they repeat.
        key = {(r["review"], r["label"]): r for r in F}
        parent = {k: k for k in key}

        def find(k):
            while parent[k] != k:
                parent[k] = parent[parent[k]]
                k = parent[k]
            return k
        for r in F:
            for ref in filter(None, [r["pair"], r["repeat_of"]]):
                rv_, lab = ref.split(":")
                if (rv_, lab) not in key:
                    raise SystemExit(f"note {note}: {ref} names no finding")
                parent[find((r["review"], r["label"]))] = find((rv_, lab))
        groups = defaultdict(list)
        for k, r in key.items():
            groups[find(k)].append(r)
        distinct = []
        for g in groups.values():
            g.sort(key=lambda r: (int(r["round"]), int(r["review"])))
            d = dict(g[0])
            d["readers"] = len({r["review"] for r in g if r["round"] == g[0]["round"]})
            d["repeated"] = len({r["round"] for r in g}) > 1
            distinct.append(d)
        # (c) same kind earlier in the note
        for r in F:
            r["same_kind_earlier"] = "yes" if any(x["kind"] == r["kind"] and int(x["round"]) < int(r["round"])
                                                  for x in F) else "no"
            r["other_reader"] = "yes" if r["pair"] else ("no" if len(rounds[int(r["round"])]["reviews"]) > 1 else "single reader")
            out_rows.append(r)

        # Per round
        print(f"== note {note}: {len(rnums)} reviewed rounds ({rnums[0]}–{rnums[-1]}), {len(rv)} reviews, "
              f"{len(F)} findings, {len(distinct)} distinct")
        print("   round  reviews  findings (defect/side/citation)  distinct  cycle min  resubmit min  fix diff lines")
        n_reads = 0
        res_min, diffs, cycles = [], [], []
        for i, k in enumerate(rnums):
            fr = [r for r in F if int(r["round"]) == k]
            c = Counter(r["cls"] for r in fr)
            dk = [d for d in distinct if int(d["round"]) == k]
            n_reads += len(rounds[k]["reviews"])
            nxt = rnums[i + 1] if i + 1 < len(rnums) else None
            rs = df = cy = ""
            if nxt and fr:
                cyc = (rtime[nxt] - rtime[k]).total_seconds() / 60
                cycles.append(cyc)
                cy = f"{cyc:6.1f}"
                m = (rtime[nxt] - rounds[k]["first_review"]).total_seconds() / 60
                st = git(repo, "diff", "--numstat", rounds[k]["at"], rounds[nxt]["at"], "--", path).split()
                d = int(st[0]) + int(st[1]) if st else 0
                rs, df = f"{m:6.1f}", f"{d:5}"
                res_min.append(m)
                diffs.append(d)
            print(f"   {k:5}  {len(rounds[k]['reviews']):7}  {len(fr):3} ({c['defect']}/{c['side']}/{c['citation']})"
                  f"{'':20}{len(dk):3}    {cy:>8}     {rs:>8}       {df:>6}")
        if res_min:
            print(f"   cycle median {statistics.median(cycles):.1f} min, resubmit median {statistics.median(res_min):.1f} min "
                  f"(negative: the revision landed before the review file), fix diff median {statistics.median(diffs)} lines")

        # λ
        nd = Counter(r["cls"] for r in F if r["cls"] in NOT_DEFECT)
        print(f"   λ (findings not defects on the question, per review per round): {sum(nd.values())}/{n_reads} = "
              f"{sum(nd.values()) / n_reads:.2f}  ({', '.join(f'{k} {v}' for k, v in nd.items())}); "
              f"defects {sum(1 for r in F if r['cls'] == 'defect')}/{n_reads} = "
              f"{sum(1 for r in F if r['cls'] == 'defect') / n_reads:.2f}; minor-marked {sum(1 for r in F if r['minor'])}")
        # ι
        fixed_rounds = [k for k in rnums if any(int(d["round"]) == k for d in distinct) and k != rnums[-1]]
        items = sum(1 for d in distinct if int(d["round"]) in fixed_rounds)
        fm_all = [d for d in distinct if d["origin"].startswith(("fix:", "added:"))]
        fm_def = [d for d in fm_all if d["cls"] == "defect"]
        print(f"   ι: items fixed {items} (distinct findings of rounds followed by a revision); fix-made "
              f"defects {len(fm_def)} → ι {len(fm_def) / items if items else float('nan'):.2f}; "
              f"fix-made findings of any class {len(fm_all)} → {len(fm_all) / items if items else float('nan'):.2f}")
        orig = Counter(d["origin"].split(":")[0] for d in distinct)
        print(f"   origins (distinct): {dict(orig)}")
        two = [d for d in distinct if len(rounds[int(d["round"])]["reviews"]) == 2 and not d.get("repeat_of")]
        both = [d for d in two if d["readers"] == 2]
        print(f"   (d) distinct findings of two-reader rounds reported by both: {len(both)}/{len(two)}"
              f" (defects {sum(d['cls'] == 'defect' for d in both)}/{sum(d['cls'] == 'defect' for d in two)})")
        later = [r for r in F if int(r["round"]) > first_round]
        print(f"   (c) findings after round 1 whose kind was reported earlier in the note: "
              f"{sum(r['same_kind_earlier'] == 'yes' for r in later)}/{len(later)}")
        # D0
        d0 = [d for d in distinct if d["origin"] == "first" and d["cls"] == "defect"]
        r1 = [r for r in F if int(r["round"]) == first_round and r["cls"] == "defect"]
        revs = sorted({r["review"] for r in r1})
        if len(rounds[first_round]["reviews"]) == 2:
            a_, b_ = sorted(rounds[first_round]["reviews"])
            n1 = len({find((r["review"], r["label"])) for r in r1 if int(r["review"]) == a_})
            n2 = len({find((r["review"], r["label"])) for r in r1 if int(r["review"]) == b_})
            m = len({find((r["review"], r["label"])) for r in r1 if int(r["review"]) == a_}
                    & {find((r["review"], r["label"])) for r in r1 if int(r["review"]) == b_})
            ch = (n1 + 1) * (n2 + 1) / (m + 1) - 1
            print(f"   D₀: present-at-round-1 defects found over the series {len(d0)}; round 1 readers "
                  f"{n1} and {n2}, both {m}, Chapman N {ch:.1f}")
        else:
            print(f"   D₀: present-at-round-1 defects found over the series {len(d0)}")
        # same kind as what the fix answered
        same = 0
        rows_same = []
        for d in fm_all:
            k = int(d["origin"].split(":")[1])
            named = []
            if d.get("intro"):
                s_ = subj[d["intro"]]
                for seg in re.findall(r"reviews?\s+([^);]*)", s_):
                    for n, labs in re.findall(r"(\d+)\s+([A-Z]{1,2}\d+(?:\s*[-–,]\s*[A-Z]{0,2}\d+)*)", seg):
                        for x, y in re.findall(r"([A-Z]{1,2}\d+)(?:\s*[-–]\s*[A-Z]{0,2}(\d+))?", labs):
                            pre = re.match(r"[A-Z]+", x).group(0)
                            lo = int(x[len(pre):])
                            for i in range(lo, int(y) + 1 if y else lo + 1):
                                if (n, f"{pre}{i}") in key:
                                    named.append(key[(n, f"{pre}{i}")])
            answered = named or [r for r in F if int(r["round"]) == k]
            ok = d["kind"] in {x["kind"] for x in answered}
            same += ok
            rows_same.append((d, ok, bool(named)))
        if fm_all:
            fd = [x for x in rows_same if x[0]["cls"] == "defect"]
            print(f"   fix-made findings of the kind the fix answered: {same}/{len(fm_all)}"
                  + (f"; defects only {sum(ok for _, ok, _ in fd)}/{len(fd)}" if fd else ""))
        print()
        summary.append(dict(note=note, rounds=len(rnums), reads=n_reads, findings=len(F), distinct=len(distinct),
                            lam=sum(nd.values()) / n_reads, items=items, fm_def=len(fm_def), fm_all=len(fm_all),
                            d0=len(d0), res=res_min, diffs=diffs, cycles=cycles))

    tot = lambda k: sum(s[k] for s in summary)
    allres = [x for s in summary for x in s["res"]]
    alld = [x for s in summary for x in s["diffs"]]
    allc = [x for s in summary for x in s["cycles"]]
    print(f"== pooled: {tot('reads')} reviews, {tot('findings')} findings, λ {sum(s['lam'] * s['reads'] for s in summary) / tot('reads'):.2f}, "
          f"ι defects {tot('fm_def')}/{tot('items')} = {tot('fm_def') / tot('items'):.2f}, any class "
          f"{tot('fm_all')}/{tot('items')} = {tot('fm_all') / tot('items'):.2f}; cycle median {statistics.median(allc):.1f} min; resubmit median "
          f"{statistics.median(allres):.1f} min (IQR {statistics.quantiles(allres, n=4)[0]:.1f}–"
          f"{statistics.quantiles(allres, n=4)[2]:.1f}), fix diff median {statistics.median(alld)} lines")
    if a.csv:
        cols = ["note", "review", "round", "label", "minor", "cls", "kind", "pair", "repeat_of", "origin",
                "same_kind_earlier", "other_reader", "basis"]
        with open(a.csv, "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore", lineterminator="\n")
            w.writeheader()
            w.writerows(out_rows)


if __name__ == "__main__":
    main()
