#!/usr/bin/env python3
"""Note 92 C5, measurement M12: what one thread holds.

For each thread with commits (Claude-Session trailer; m4-waits.json's thread
map, as in m4.py):
- the stages it touched: a commit touches a stage when it changes one of the
  stage's declared outputs (the `outputs` of every pipeline.json at HEAD;
  paths are relative to the pipeline's directory, a leading / is the repo
  root, ! patterns exclude);
- the tools it touched: a commit touches a tool when it changes one of the
  tool's files (procedure/owners.json at HEAD, read by m4.tool_of);
- its hand-offs: the requests in m4-waits.json (read from the thread
  messages, from owners.json's creation to 2026-11-30 00:45 UTC), counted as
  sent (the thread asked another thread's builder for work) and received.

Defects in work that crossed a hand-off against work that did not. The
unit is a commit that changed a tool's files inside m4-waits.json's period.
It crossed a hand-off when it is in a request's `change` list (the builder
made it because another thread asked). A tool defect (m6-blame.csv: the
lines a later review's fix changed, blamed to the commits that wrote them)
counts against every commit that wrote any of its lines, and against the
commit that wrote most of them; a defect of M1's record counts against its
introducing commit. The comparison is also given from 11-27 on, without
the first day, when most tools were written and first reviewed. Rates are defects per commit, with an exact 95%
interval for the share of commits with at least one defect.

Usage: python3 docs/process-measurements/92/m12.py [--repo PATH] [--csv OUT]
"""
import argparse
import csv
import fnmatch
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import m1  # noqa: E402
import m4  # noqa: E402
import m7  # noqa: E402

LATE = m4.ts("2026-11-27T00:00:00Z")  # after the first day, when the tools were new and first reviewed
PIPELINES = ("content/grade4/procedure/pipeline.json", "content/euclid-book1/procedure/pipeline.json",
             "game/pipeline.json", "docs/theory/certificates/pipeline.json")


def stage_globs(repo):
    out = []
    for p in PIPELINES:
        d = json.loads(m4.git(repo, "show", f"HEAD:{p}"))
        base = str(Path(p).parent)
        name = d.get("subject") or base
        for s in d["stages"]:
            inc, exc = [], []
            for o in s.get("outputs", []):
                neg = o.startswith("!")
                o = o.lstrip("!")
                g = o[1:] if o.startswith("/") else f"{base}/{o}"
                (exc if neg else inc).append(g)
            if inc:
                out.append((f"{name}:{s['id']}", inc, exc))
    return out


def stage_of(path, globs):
    return [sid for sid, inc, exc in globs
            if any(fnmatch.fnmatchcase(path, g) or path.startswith(g.rstrip("*")) and g.endswith("/*") for g in inc)
            and not any(fnmatch.fnmatchcase(path, g) for g in exc)]


def short(title):
    return title.split(" (")[0]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=str(HERE.parents[2]))
    ap.add_argument("--csv")
    a = ap.parse_args()
    repo = Path(a.repo)
    data = json.loads((HERE / "m4-waits.json").read_text())
    threads = data["threads"]
    changes = m4.load_changes(repo, "HEAD", threads)
    head_owners = json.loads(m4.git(repo, "show", "HEAD:procedure/owners.json"))
    tglobs = m4.tool_globs(head_owners)
    sglobs = stage_globs(repo)

    per = defaultdict(lambda: dict(commits=0, stages=Counter(), tools=Counter(), sent=Counter(), received=Counter()))
    for at, actor, sha, paths in changes:
        t = per[short(actor)]
        t["commits"] += 1
        for s in {s for p in paths for s in stage_of(p, sglobs)}:
            t["stages"][s] += 1
        for tool in {m4.tool_of(p, tglobs)[0] for p in paths} - {None}:
            t["tools"][tool] += 1
    for c in data["cases"]:
        per[short(c["requester"])]["sent"][c["kind"]] += 1
        per[short(c["builder"])]["received"][c["kind"]] += 1

    head = m1.git(repo, "rev-parse", "--short", "HEAD").strip()
    print(f"M12 at {head}: {len(changes)} commits, {len(per)} threads, {len(data['cases'])} hand-off requests "
          f"({data['measured'] if 'measured' in data else ''})\n")
    print("Per thread: commits, stages touched, tools touched, hand-offs sent / received")
    rows = []
    for name, t in sorted(per.items(), key=lambda kv: -kv[1]["commits"]):
        if not t["commits"] and not t["sent"] and not t["received"]:
            continue
        print(f"  {name[:40]:40} commits {t['commits']:3}  stages {len(t['stages']):2}  tools {len(t['tools']):2}  "
              f"sent {sum(t['sent'].values()):2}  received {sum(t['received'].values()):2}")
        if t["stages"]:
            print(f"      stages: {', '.join(f'{s} {n}' for s, n in t['stages'].most_common())}")
        if t["tools"]:
            print(f"      tools:  {', '.join(f'{s} {n}' for s, n in t['tools'].most_common())}")
        rows.append(dict(thread=name, commits=t["commits"], n_stages=len(t["stages"]), n_tools=len(t["tools"]),
                         stages=";".join(sorted(t["stages"])), tools=";".join(sorted(t["tools"])),
                         sent=sum(t["sent"].values()), received=sum(t["received"].values()),
                         sent_kinds=";".join(f"{k} {n}" for k, n in sorted(t["sent"].items())),
                         received_kinds=";".join(f"{k} {n}" for k, n in sorted(t["received"].items()))))
    ns = sorted(len(t["stages"]) for t in per.values() if t["commits"])
    nt = sorted(len(t["tools"]) for t in per.values() if t["commits"])
    print(f"  threads with commits: {len(ns)}; stages touched median {ns[len(ns) // 2]}, max {ns[-1]}; "
          f"tools touched median {nt[len(nt) // 2]}, max {nt[-1]}")
    via = Counter(c["via"] for c in data["cases"])
    kinds = Counter(c["kind"] for c in data["cases"])
    print(f"  hand-offs: {dict(kinds)}; via {dict(via)}")

    # Defects in work that crossed a hand-off against work that did not.
    lo_t = min(m4.ts(c["request"]["at"]) for c in data["cases"])
    hi_t = m4.ts(data["measured_at"]) if "measured_at" in data and data["measured_at"][:2] == "20" else None
    crossed = {}
    for c in data["cases"]:
        for x in c["change"]:
            crossed[x[:7]] = c
    tool_commits = {}
    for at, actor, sha, paths in changes:
        if at < lo_t or (hi_t and at > hi_t):
            continue
        tools = {m4.tool_of(p, tglobs)[0] for p in paths} - {None}
        if tools:
            tool_commits[sha[:8]] = dict(actor=short(actor), tools=tools, crossed=sha[:7] in crossed, at=at)
    any_hit, maj_hit = defaultdict(set), defaultdict(set)
    for r in csv.DictReader(open(HERE / "m6-blame.csv", newline="")):
        key = f"{r['review_file'].split('/')[-1]} {r['label']}"
        parts = [p.split() for p in r["blamed"].split(";") if p.strip()]
        if not parts:
            continue
        for p in parts:
            any_hit[p[0][:8]].add(key)
        top = max(parts, key=lambda p: int(p[-1]))
        maj_hit[top[0][:8]].add(key)
    R = m1.record(repo)
    m1_hit = defaultdict(set)
    for r in R["rows"]:
        if r["defect"] == "yes" and r["class"] != "carried" and r.get("_intro"):
            m1_hit[r["_intro"][1][:8]].add(f"{r['review_file'].split('/')[-1]} {r['label']}")

    print(f"\nDefects in tool commits {lo_t:%m-%d %H:%M}–{(hi_t or 'HEAD') if not hi_t else f'{hi_t:%m-%d %H:%M}'} UTC: "
          "crossed a hand-off or not")
    for label, src in (("tool defects, any blamed line (m6)", any_hit), ("tool defects, majority of lines (m6)", maj_hit),
                       ("M1 record defects, introducing commit", m1_hit)):
        print(f"  {label}:")
        for side, flag, late in (("crossed a hand-off", True, False), ("did not", False, False),
                                 ("crossed, from 11-27", True, True), ("did not, from 11-27", False, True)):
            cs = [s for s, c in tool_commits.items() if c["crossed"] == flag and (not late or c["at"] >= LATE)]
            hit = [s for s in cs if src.get(s)]
            nd = len({d for s in cs for d in src.get(s, ())})
            lo, hi = m7.clopper_pearson(len(hit), len(cs)) if cs else (float("nan"),) * 2
            print(f"    {side:20} commits {len(cs):3}  with a defect {len(hit):3} = "
                  f"{len(hit) / len(cs) if cs else float('nan'):.3f} [{lo:.3f}, {hi:.3f}]  distinct defects {nd:3}")
    print("  hand-off commits with a defect (any source):")
    for s, c in tool_commits.items():
        if c["crossed"]:
            ds = sorted(any_hit.get(s, set()) | m1_hit.get(s, set()))
            if ds:
                case = crossed[s[:7]]
                print(f"    {s} {case['id']} {case['requester']} → {case['builder']} ({case['tool']}, {case['kind']}): "
                      + ", ".join(ds))
    missing = [x for c in data["cases"] for x in c["change"] if x[:7] not in {s[:7] for s in tool_commits}]
    if missing:
        print(f"  hand-off change commits outside the tool-commit set (no tool file at HEAD's owners, or out of period): "
              f"{', '.join(missing)}")

    if a.csv:
        with open(a.csv, "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(rows)


if __name__ == "__main__":
    main()
