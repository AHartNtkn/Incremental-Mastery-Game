#!/usr/bin/env python3
"""Note 92 §2.4, measurements M1 and M3: how past reviews performed.

The judgments are written by hand in m1-findings.csv (one row per labelled
finding of every stored review in docs/reviews/theory, docs/reviews/tools and
content/*/reviews): whether the finding is a defect by the measured-defect
test (docs/workflow-correction.md W1, note 87 R1), its class, and whether the
defect was present at the first review or introduced by a fix (`related`
names the finding whose fix introduced it). m3-links.csv lists by hand the
defects of a passed artefact that were found in another artefact's review.

Columns of m1-findings.csv (the judgments):
  defect       yes / no / undetermined, by W1: shown on the stored work, the
               work in flight, or an input ordinary use produces.
  consequence  result (changes an output or a rule's verdict), text (wording,
               a reason, a record), unsplit (grade 4 trace fixes, not split),
               na.
  class        defect (of the reviewed artefact); editorial; process (W3/W10
               listings, records); unmeasured (planted or hypothetical input,
               note 87 R1); other_artefact (real, but in another artefact);
               carried (repeat of an earlier row); rebutted (kept with a reason
               the next review accepted); superseded (artefact deleted or the
               rule reversed); outside_question (a trace review's finding on a
               question its stage does not own, decision 2026-11-26 "A review
               answers its declared question"); open_question (a question put
               to research, not a defect of the work); undetermined.
  origin       first (present at the first review of the artefact, or of the
               change for tools); fix (introduced by the fix of `related`);
               added (text added mid-series for another reason); na.
  basis        what the judgment rests on, kept procedural for Book I
               (CLAUDE.md rule 10).

Everything else is computed here from git and the review files, nothing typed:

- each review's commit, time, round and verdict (parsed from its text);
- for each defect, the commit that introduced it (see ATTRIBUTION) and
  whether that commit's thread was the builder of the tool that owns the
  changed file, per procedure/owners.json at the commit's parent (decision
  C4's quality term; the thread map is m4-waits.json's);
- the summary counts by kind, class, origin and round;
- M3: for every passed review, the defects found later that were already
  present at the pass, the time from the pass to their discovery, and the
  time and commits from discovery to the artefact's next pass.

ATTRIBUTION (a stated approximation, not a blame of the faulted line): a
defect present at the first review is attributed to the last commit that
changed the artefact before that review (for theory notes and content, the
series' first review; for tools, whose reviews each judge a change, this
review). A defect introduced by a fix is attributed to the last commit that
changed the artefact between the review that raised the fixed finding and the
next review. Carried and non-defect rows are not attributed.

Usage: python3 docs/process-measurements/92/m1.py [--repo PATH] [--csv OUT]
  --csv OUT writes the findings table enriched with the computed columns.
"""
import argparse
import csv
import json
import re
import subprocess
import sys
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import m4  # noqa: E402  (git, ts, owners_at, tool_globs, tool_of)

REVIEW_DIRS = ("docs/reviews/theory", "docs/reviews/tools",
               "content/grade4/reviews", "content/euclid-book1/reviews")
# Tool reviews that cover two tools at once.
TOOL_ALIASES = {"dag-builder-and-durations": ["dag-builder", "durations"],
                "item-compiler-and-gates": ["item-compiler", "gates", "session"]}
# Files every thread writes as records (m4.TOOL_RECORDS, the stage ledgers and
# the coverage declarations); a commit that touched only these does not
# introduce a defect in the tool.
RECORDS = set(m4.TOOL_RECORDS) | {"procedure/coverage.json"}
SUBJECT_TOOL = {"grade4": "grade4-tools", "euclid-book1": "book1-tools"}


def git(repo, *a):
    return m4.git(repo, *a)


def series_of(path):
    """(series key, round, kind, artefact pathspecs, default tool id)."""
    p = Path(path)
    name = p.stem
    m = re.match(r"(.+)-review-(\d+)$", name)
    if path.startswith("docs/reviews/theory/"):
        num = name.split("-", 1)[0]
        return f"theory {num}", int(m.group(2)), "theory", [f":(glob)docs/theory/{num}-*.md"], None
    if path.startswith("docs/reviews/tools/") or name.startswith("book1-translate-review"):
        tool = m.group(1)
        return f"tool {tool}", int(m.group(2)), "tool", None, tool
    subj = p.parts[1]
    base = f"content/{subj}/procedure"
    if name.startswith("trace-review"):
        k = int(m.group(2))
        stage = "translate" if subj == "grade4" and k >= 22 else "trace"
        return f"{subj} {stage}", k, "content", [base], SUBJECT_TOOL[subj]
    if name.startswith("domain-review"):
        return f"{subj} domain", int(m.group(2)), "content", [f"{base}/domain", ":(glob)docs/theory/50-*.md"], SUBJECT_TOOL[subj]
    return f"{subj} legacy-dag", 1, "content", [f":(glob)content/{subj}/*.py"], None


def tool_paths(owners, tool):
    ids = TOOL_ALIASES.get(tool, [tool])
    pats = [f for t in owners["tools"] if t["id"] in ids for f in t["files"]]
    return [f":(glob){f}" for f in pats]


VERDICT_FAIL = re.compile(r"\bfail|not (yet )?accepted|does not pass|not pass", re.I)
VERDICT_PASS = re.compile(r"\bpass(es)?\b|\baccepted\b", re.I)


def verdict(text):
    m = re.search(r"verdict|^## Findings:", text, re.I | re.M)
    if not m:
        return "none"
    head = text[m.start():m.start() + 300]
    if VERDICT_FAIL.search(head):
        return "fail"
    return "pass" if VERDICT_PASS.search(head) else "unparsed"


def added_commit(repo, path):
    out = git(repo, "log", "--follow", "--diff-filter=A", "--format=%H|%aI", "--", path).split()
    sha, at = out[-1].split("|")
    return sha, m4.ts(at)


def changes(repo, specs):
    """Commits (oldest first) that changed any of the pathspecs: (time, sha, actor, paths)."""
    out = git(repo, "log", "--no-merges", "--name-only", "--reverse",
              "--format=@@%H|%aI|%an|%(trailers:key=Claude-Session,valueonly,separator=;)",
              "--", *specs)
    rows, cur = [], None
    for line in out.splitlines():
        if line.startswith("@@"):
            sha, at, author, tr = line[2:].split("|", 3)
            cur = [m4.ts(at), sha, (author, tr.strip()), []]
            rows.append(cur)
        elif line.strip() and cur:
            cur[3].append(line.strip())
    return rows


def actor(threads, who):
    author, tr = who
    sess = tr.rsplit("session_", 1)[-1] if tr else ""
    return threads.get(sess, f"session {sess}") if sess else f"{author} (no session)"


def builder_check(repo, cache, threads, commit, default_tool):
    """(tool id, builder thread title, actor, yes/no/na) for an attributed commit."""
    t, sha, who, paths = commit
    act = actor(threads, who)
    ow = m4.owners_at(repo, sha, cache)
    if ow is None:
        return "", "", act, "na (no owners.json)"
    globs = m4.tool_globs(ow)
    tid = builder = None
    for p in paths:
        tid, builder = m4.tool_of(p, globs)
        if tid:
            break
    if not tid and default_tool:
        for t_ in ow["tools"]:
            if t_["id"] in TOOL_ALIASES.get(default_tool, [default_tool]):
                tid, builder = t_["id"], t_.get("builder")
                break
    if not tid:
        return "", "", act, "na (no tool)"
    title = (builder or "").split(" (cmsg_")[0]
    act_title = act.split(" (", 1)[1].rstrip(")") if " (" in act else act
    return tid, title, act, "yes" if title and title == act_title else "no"


def related_round(rel, series_rows, rnd):
    """Round of the finding named in `related`, if it can be resolved."""
    if not rel:
        return None
    m = re.search(r"(?:\bR|DR|review[ -]|-review-)(\d+)", rel)
    if m:
        return int(m.group(1))
    label = rel.split()[0]
    earlier = [r for (r, lab) in series_rows if lab == label and r < rnd]
    return max(earlier) if earlier else None


def fmt_h(hours):
    return "-" if hours is None else (f"{hours:.1f} h" if hours < 48 else f"{hours / 24:.1f} d")


def record(repo):
    """The findings with every computed field, and what was read to compute them."""
    if git(repo, "rev-parse", "--is-shallow-repository").strip() == "true":
        sys.exit("the clone is shallow; run `git fetch --unshallow` first (review and fix times come from history)")
    threads = json.loads((HERE / "m4-waits.json").read_text())["threads"]
    head_owners = json.loads(git(repo, "show", "HEAD:procedure/owners.json"))
    rows = list(csv.DictReader(open(HERE / "m1-findings.csv", newline="")))
    links = list(csv.DictReader(open(HERE / "m3-links.csv", newline="")))

    # Every stored review, its series, round, commit and verdict.
    reviews = {}
    for d in REVIEW_DIRS:
        for f in sorted((repo / d).glob("*.md")):
            rel = f.relative_to(repo).as_posix()
            if "-review" not in f.stem and "review-" not in f.stem:
                continue
            key, rnd, kind, specs, tool = series_of(rel)
            if specs is None:
                specs = tool_paths(head_owners, tool)
            sha, at = added_commit(repo, rel)
            reviews[rel] = dict(series=key, round=rnd, kind=kind, specs=specs, tool=tool,
                                sha=sha, at=at, verdict=verdict(f.read_text()))
    by_series = defaultdict(list)
    for rel, r in reviews.items():
        by_series[r["series"]].append(rel)
    for s in by_series:
        by_series[s].sort(key=lambda x: (reviews[x]["round"], reviews[x]["at"]))
    labels = defaultdict(list)
    for r in rows:
        rv = reviews[r["review_file"]]
        labels[rv["series"]].append((rv["round"], r["label"]))

    # Attribution of each defect.
    hist, cache = {}, {}
    for r in rows:
        rv = reviews[r["review_file"]]
        r.update(series=rv["series"], round=rv["round"], kind=rv["kind"], verdict=rv["verdict"],
                 review_commit=rv["sha"][:8], review_time=rv["at"].isoformat(timespec="minutes"))
        r.update(intro_commit="", intro_time="", intro_thread="", tool="", tool_builder="", by_builder="")
        if r["defect"] != "yes" or r["class"] in ("carried", "rebutted"):
            continue
        s = rv["series"]
        if s not in hist:
            hist[s] = changes(repo, rv["specs"])
        order = by_series[s]
        if r["origin"] == "first":
            stop = reviews[order[0]]["at"] if rv["kind"] != "tool" else rv["at"]
            start = None
        elif r["origin"] in ("fix", "added"):
            rr = related_round(r["related"], labels[s], rv["round"]) if r["origin"] == "fix" else None
            if rr is None:
                prev = [x for x in order if reviews[x]["at"] < rv["at"]]
                start = reviews[prev[-1]]["at"] if prev else None
                stop = rv["at"]
            else:
                at_rr = [x for x in order if reviews[x]["round"] == rr]
                start = reviews[at_rr[-1]]["at"] if at_rr else None
                nxt = [x for x in order if start and reviews[x]["at"] > start]
                stop = reviews[nxt[0]]["at"] if nxt else rv["at"]
        else:
            continue
        cand = [c for c in hist[s] if c[0] < stop and (start is None or c[0] >= start)
                and any(p not in RECORDS and not p.endswith("ledger.json") for p in c[3])]
        if not cand:
            r.update(intro_commit="not found", by_builder="not found")
            continue
        c = cand[-1]
        tid, title, act, ok = builder_check(repo, cache, threads, c, rv["tool"])
        if ok.startswith("na") and hist[s]:
            # No tool owns the artefact at that time (a theory note, or content
            # before owners.json): compare with the thread that created it.
            title = actor(threads, hist[s][0][2])
            ok = "creator-yes" if act == title else "creator-no"
        r.update(intro_commit=c[1][:8], intro_time=c[0].isoformat(timespec="minutes"),
                 intro_thread=act, tool=tid, tool_builder=title, by_builder=ok, _intro=c)
    return dict(rows=rows, links=links, reviews=reviews, by_series=by_series, labels=labels,
                hist=hist, threads=threads, cache=cache)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=str(HERE.parents[2]))
    ap.add_argument("--csv")
    a = ap.parse_args()
    repo = Path(a.repo)
    R = record(repo)
    rows, links, reviews, by_series, labels = R["rows"], R["links"], R["reviews"], R["by_series"], R["labels"]

    # ---- Summary ----
    print(f"M1/M3 review record at {git(repo, 'rev-parse', '--short', 'HEAD').strip()}: "
          f"{len(rows)} labelled findings in {len({r['review_file'] for r in rows})} reviews "
          f"({len(reviews)} stored reviews, {len(by_series)} series)\n")
    kinds = ("theory", "tool", "content")
    print("Findings by kind and defect judgment (W1 / note 87 R1)")
    for k in kinds:
        c = Counter(r["defect"] for r in rows if r["kind"] == k)
        print(f"  {k:8} {sum(c.values()):4}  defect {c['yes']:4}  not {c['no']:3}  undetermined {c['undetermined']:3}")
    print("\nFindings by class")
    for k in kinds:
        c = Counter(r["class"] for r in rows if r["kind"] == k)
        print(f"  {k:8} " + ", ".join(f"{n} {v}" for n, v in c.most_common()))
    print("\nDefects of the reviewed artefact (class defect) by origin")
    for k in kinds:
        c = Counter(r["origin"] for r in rows if r["kind"] == k and r["class"] == "defect")
        print(f"  {k:8} first {c['first']:4}  introduced by a fix {c['fix']:4}  added text {c['added']:3}")

    print("\nBy round (series with more than one review): findings, non-defects (λ), defects first/fix, verdict")
    agg = defaultdict(Counter)
    for r in rows:
        if len(by_series[r["series"]]) < 2 or r["kind"] == "tool":
            continue
        g = agg[(r["kind"], min(r["round"], 6))]
        g["n"] += 1
        g["nd"] += r["defect"] == "no" or r["class"] in ("editorial", "process", "unmeasured", "rebutted", "superseded")
        g["first"] += r["class"] == "defect" and r["origin"] == "first"
        g["fix"] += r["class"] == "defect" and r["origin"] in ("fix", "added")
    rounds = Counter()
    passes = Counter()
    for s, revs in by_series.items():
        if len(revs) < 2 or reviews[revs[0]]["kind"] == "tool":
            continue
        for x in revs:
            key = (reviews[x]["kind"], min(reviews[x]["round"], 6))
            rounds[key] += 1
            passes[key] += reviews[x]["verdict"] == "pass"
    for (k, rd), g in sorted(agg.items()):
        lab = f"{rd}+" if rd == 6 else str(rd)
        print(f"  {k:8} round {lab:2}  reviews {rounds[(k, rd)]:3} (pass {passes[(k, rd)]:2})  findings {g['n']:4}  "
              f"non-defects {g['nd']:3}  first {g['first']:3}  fix {g['fix']:3}")
    print("  (tool series are left out: their reviews each judge a different change)")

    print("\nFix-introduced defects per defect fixed in the previous round (an estimate of ι)")
    for k in kinds:
        fixed = intro = 0
        for s, revs in by_series.items():
            if reviews[revs[0]]["kind"] != k:
                continue
            per = Counter()
            for r in rows:
                if r["series"] == s:
                    if r["class"] == "defect":
                        per[("d", r["round"])] += 1
                    if r["class"] == "defect" and r["origin"] == "fix":
                        per[("f", r["round"])] += 1
            for rd in sorted({rd for (_, rd) in per}):
                if per[("d", rd - 1)] or rd == 1:
                    fixed += per[("d", rd - 1)]
                    intro += per[("f", rd)]
        print(f"  {k:8} {intro} introduced / {fixed} fixed = {intro / fixed:.2f}" if fixed else f"  {k:8} -")

    print("\nDefect attribution (decision C4): was the introducing commit's thread the tool's builder?")
    print("  (where no tool owned the artefact then, the comparison is with the thread that created it)")
    att = [r for r in rows if r["intro_commit"]]
    for k in kinds:
        c = Counter(r["by_builder"] for r in att if r["kind"] == k)
        print(f"  {k:8} attributed {sum(c.values()):4}  builder {c['yes']:4}  other thread {c['no']:3}  "
              f"creator {c['creator-yes']:4}  not the creator {c['creator-no']:3}  not found {c['not found']:2}")
    others = Counter((r["tool"] or r["series"], r["intro_thread"]) for r in att if r["by_builder"] in ("no", "creator-no"))
    for (tid, who), n in others.most_common():
        print(f"    {n:3}  {tid}: {who}")

    print("\nM3: defects present at a pass and found later")
    m3 = []
    for s, revs in by_series.items():
        for i, x in enumerate(revs):
            if reviews[x]["verdict"] != "pass":
                continue
            px = reviews[x]
            for y in revs[i + 1:]:
                ry = reviews[y]
                for r in rows:
                    if r["review_file"] != y or r["class"] != "defect":
                        continue
                    rr = related_round(r["related"], labels[s], r["round"])
                    present = (r["origin"] == "first" and px["kind"] != "tool") or \
                              (r["origin"] == "fix" and rr is not None and rr < px["round"])
                    if present:
                        m3.append((x, y, r["label"], None))
    for l in links:
        m3.append((l["passed_review"], l["found_in"], l["label"], l))
    for x, y, lab, l in m3:
        px, ry = reviews[x], reviews[y]
        s = px["series"]
        if l and l["redone_by"]:
            nxt = [l["redone_by"]]
        else:
            nxt = [z for z in by_series[s] if reviews[z]["at"] > ry["at"] and reviews[z]["verdict"] == "pass"]
        end = reviews[nxt[0]]["at"] if nxt else None
        extra = ";".join(x for x in ((l["built_on"], l["redo_paths"]) if l else ()) if x)
        specs = list(px["specs"]) + [f":(glob){p}" for p in extra.split(";") if p]
        built = redo = 0
        for c in changes(repo, specs):
            built += px["at"] < c[0] < ry["at"]
            redo += ry["at"] < c[0] < (end or datetime.max.replace(tzinfo=c[0].tzinfo))
        to_find = (ry["at"] - px["at"]).total_seconds() / 3600
        to_redo = (end - ry["at"]).total_seconds() / 3600 if end else None
        print(f"  {x.split('/')[-1]} -> {y.split('/')[-1]} {lab}: found after {fmt_h(to_find)}; "
              f"{built} commits built on it meanwhile; redone in {fmt_h(to_redo) if end else 'not yet passed'} "
              f"({redo} commits{(', redone by ' if l else ', next pass ') + nxt[0].split('/')[-1] if nxt else ''})")

    if a.csv:
        cols = ["review_file", "label", "series", "round", "kind", "verdict", "review_commit", "review_time",
                "defect", "consequence", "class", "origin", "related", "intro_commit", "intro_time",
                "intro_thread", "tool", "tool_builder", "by_builder", "basis"]
        with open(a.csv, "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore", lineterminator="\n")
            w.writeheader()
            w.writerows(rows)


if __name__ == "__main__":
    main()
