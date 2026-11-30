#!/usr/bin/env python3
"""Note 92 §2.4, measurement M4: collisions and waits between threads.

Prints the summary of two measurements, both read from sources and computed
here, nothing typed:

1. Collisions, from git history (main): how often two threads changed the same
   file within an hour (and within 15 min and 4 h, so a later ask can take
   its own cut), which files they were, how many merges had to resolve a file
   by hand, and how many changes to a tool's files were made by a thread that
   was not that tool's builder at the time (procedure/owners.json as of the
   commit's parent).
2. Waits, from m4-waits.json (requests read from the thread messages): for
   every request to a tool's builder, the time from the request to the commit
   that made the change and to the builder's reply.

A thread is identified by the Claude-Session trailer of its commits (one
session per thread). Commits with no trailer are attributed to their author
name. Merge commits are not changes; they are counted separately.

Usage: python3 docs/process-measurements/92/m4.py [--repo PATH] [--rev REV]
"""
import argparse
import bisect
import fnmatch
import json
import statistics
import subprocess
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
WINDOWS_MIN = (15, 60, 240)
SHARED_RECORDS = ("docs/decisions.md", "docs/theory/README.md", "CLAUDE.md",
                  "docs/status.md", "procedure/owners.json")
# Files the pipeline tool writes for every thread as records (procedure/verify.py
# RECORDS: kernel.json by `pipeline.py bless`, tool-reviews.json by `review-tool`;
# each ledger.json by `pipeline.py run`). They are listed under the pipeline tool
# in owners.json, but no thread can avoid writing them.
TOOL_RECORDS = ("procedure/kernel.json", "procedure/tool-reviews.json")
# Both builder threads stopped at a usage limit in this span (thread logs:
# "I've hit my usage limit", 2026-11-27 01:17 and 02:48; resumed 2026-11-29 23:0x).
STOP = (datetime(2026, 11, 27, 2, 0, tzinfo=timezone.utc),
        datetime(2026, 11, 29, 22, 0, tzinfo=timezone.utc))


def git(repo, *args):
    return subprocess.run(["git", "-C", str(repo), *args], check=True,
                          capture_output=True, text=True).stdout


def ts(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00")).astimezone(timezone.utc)


def minutes(a, b):
    return (b - a).total_seconds() / 60


def load_changes(repo, rev, threads):
    out = git(repo, "log", rev, "--no-merges", "--no-renames", "--name-only",
              "--format=@@%H|%aI|%an|%(trailers:key=Claude-Session,valueonly,separator=;)")
    changes = []  # (time, actor, sha, [paths])
    cur = None
    for line in out.splitlines():
        if line.startswith("@@"):
            sha, at, author, trailer = line[2:].split("|", 3)
            sess = trailer.strip().rsplit("session_", 1)[-1] if trailer.strip() else ""
            actor = threads.get(sess, f"session {sess}") if sess else f"{author} (no session)"
            cur = [ts(at), actor, sha, []]
            changes.append(cur)
        elif line.strip() and cur is not None:
            cur[3].append(line.strip())
    return changes


def tool_globs(owners):
    return [(t["id"], t.get("builder"), t.get("files", [])) for t in owners.get("tools", [])]


def tool_of(path, globs):
    for tid, builder, pats in globs:
        if any(fnmatch.fnmatchcase(path, p) for p in pats):
            return tid, builder
    return None, None


def file_class(path, globs):
    if path in SHARED_RECORDS:
        return "shared record"
    if path in TOOL_RECORDS or path.endswith("ledger.json"):
        return "pipeline record"
    if tool_of(path, globs)[0]:
        return "tool file"
    if path.startswith("docs/reviews/"):
        return "review"
    if path.startswith("docs/theory/"):
        return "theory note"
    if path.startswith("content/"):
        return "content"
    return "other"


def collisions(changes, head_owners):
    globs = tool_globs(head_owners)
    by_file = defaultdict(list)
    for t, actor, sha, paths in changes:
        for p in paths:
            by_file[p].append((t, actor, sha))
    pairs = []  # consecutive changes of one file by two different threads
    same_actor_pairs = 0
    for p, ev in by_file.items():
        ev.sort()
        for (t1, a1, s1), (t2, a2, s2) in zip(ev, ev[1:]):
            if a1 == a2:
                same_actor_pairs += 1
                continue
            pairs.append((p, minutes(t1, t2), a1, a2, s1, s2, t2))
    return by_file, pairs, same_actor_pairs, globs


def merges(repo, rev):
    out = git(repo, "log", rev, "--merges", "--format=%H|%aI")
    rows = []
    for line in out.splitlines():
        sha, at = line.split("|")
        # Files changed on both sides since the merge base (result differs from every parent).
        both = [f for f in git(repo, "diff-tree", "--cc", "--name-only", "--no-commit-id", sha).splitlines() if f.strip()]
        # Files with a hunk that matches neither side: a conflict resolved by hand.
        hand = [l[len("diff --cc "):] for l in git(repo, "diff-tree", "--cc", "--no-commit-id", sha).splitlines()
                if l.startswith("diff --cc ")]
        rows.append((ts(at), sha, hand, both))
    return rows


def owners_at(repo, sha, cache):
    try:
        blob = git(repo, "rev-parse", f"{sha}^:procedure/owners.json").strip()
    except subprocess.CalledProcessError:
        return None
    if blob not in cache:
        cache[blob] = json.loads(git(repo, "cat-file", "-p", blob))
    return cache[blob]


def builder_compliance(repo, changes, threads):
    """Changes to a tool's files, against the builder named at the commit's parent."""
    title_of = {}
    for label in threads.values():
        if "(" in label:
            title_of[label.split(" (", 1)[1].rstrip(")")] = label
    cache, rows = {}, []
    for t, actor, sha, paths in changes:
        ow = None
        for p in paths:
            if ow is None:
                ow = owners_at(repo, sha, cache) or {}
            tid, builder = tool_of(p, tool_globs(ow))
            if not tid or p in TOOL_RECORDS or p.endswith("ledger.json"):
                continue
            btitle = (builder or "").split(" (cmsg_")[0]
            blabel = title_of.get(btitle, btitle or "none")
            rows.append((t, sha, p, tid, actor, blabel, actor == blabel))
    return rows


def pct(xs, q):
    xs = sorted(xs)
    if not xs:
        return float("nan")
    k = (len(xs) - 1) * q
    lo, hi = int(k), min(int(k) + 1, len(xs) - 1)
    return xs[lo] + (xs[hi] - xs[lo]) * (k - lo)


def fmt(x):
    return "—" if x != x else (f"{x:.1f}" if x < 100 else f"{x:.0f}")


def describe(xs):
    if not xs:
        return "n 0"
    return (f"n {len(xs)}, median {fmt(statistics.median(xs))}, "
            f"p75 {fmt(pct(xs, .75))}, mean {fmt(statistics.mean(xs))}, max {fmt(max(xs))} min")


def waits(repo, data, now):
    rows = []
    for c in data["cases"]:
        req = ts(c["request"]["at"])
        times = []
        for sha in c["change"]:
            times.append(ts(git(repo, "log", "-1", "--format=%aI", sha).strip()))
        change = min(times) if times else None
        reply = ts(c["reply"]["at"]) if c.get("reply") else None
        end = reply if c["kind"] == "permission" else change
        rows.append(dict(c, _req=req, _change=change, _reply=reply,
                         to_change=minutes(req, change) if change else None,
                         to_reply=minutes(req, reply) if reply else None,
                         to_end=minutes(req, end) if end else None,
                         age_open=minutes(req, now) if c["outcome"] == "open" else None,
                         spans_stop=bool(end and req < STOP[0] and end > STOP[1])))
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=str(HERE.parents[2]))
    ap.add_argument("--rev", default="HEAD")
    a = ap.parse_args()
    repo = Path(a.repo)
    data = json.loads((HERE / "m4-waits.json").read_text())
    threads = data["threads"]
    head = git(repo, "rev-parse", "--short", a.rev).strip()
    head_owners = json.loads(git(repo, "show", f"{a.rev}:procedure/owners.json"))
    now = ts(data["measured_at"]) if "measured_at" in data else datetime.now(timezone.utc)

    changes = load_changes(repo, a.rev, threads)
    by_file, pairs, same_pairs, globs = collisions(changes, head_owners)
    actors = Counter(c[1] for c in changes)
    t0, t1 = min(c[0] for c in changes), max(c[0] for c in changes)

    print(f"# M4: collisions and waits between threads (main at {head})\n")
    print("## 1. Same file, two threads\n")
    print(f"Non-merge commits: {len(changes)}, from {t0:%Y-%m-%d %H:%M} to {t1:%Y-%m-%d %H:%M} UTC, "
          f"by {len(actors)} actors (threads by session trailer; commits without one by author).")
    print(f"Files ever changed: {len(by_file)}. Consecutive changes of one file: "
          f"{same_pairs + len(pairs)}, of which {len(pairs)} by two different threads.\n")
    print("| Window | Pairs by two threads within it | Files | Thread pairs | Share of all two-thread pairs |")
    print("|---|---|---|---|---|")
    for w in WINDOWS_MIN:
        sel = [p for p in pairs if p[1] <= w]
        print(f"| {w} min | {len(sel)} | {len({p[0] for p in sel})} | "
              f"{len({frozenset((p[2], p[3])) for p in sel})} | {len(sel) / max(1, len(pairs)):.2f} |")
    hour = [p for p in pairs if p[1] <= 60]
    print("\nWithin one hour, by kind of file (file kinds from owners.json at HEAD):\n")
    print("| Kind | Pairs | Files |")
    print("|---|---|---|")
    kinds = defaultdict(list)
    for p in hour:
        kinds[file_class(p[0], globs)].append(p)
    for k, v in sorted(kinds.items(), key=lambda kv: -len(kv[1])):
        print(f"| {k} | {len(v)} | {len({p[0] for p in v})} |")
    print("\nFiles with the most two-thread changes within one hour:\n")
    for f, n in Counter(p[0] for p in hour).most_common(12):
        print(f"- `{f}`: {n}")
    per_day = Counter(p[6].strftime("%Y-%m-%d") for p in hour)
    print("\nWithin one hour, per day: " + ", ".join(f"{d} {n}" for d, n in sorted(per_day.items())))
    w8 = ts(git(repo, "log", "--diff-filter=A", "--format=%aI", a.rev, "--", "procedure/owners.json").split()[-1])
    print(f"\nBefore and after one builder per tool (owners.json created {w8:%Y-%m-%d %H:%M} UTC), within one hour:\n")
    print("| Kind | Before: pairs | Before: files | After: pairs | After: files |")
    print("|---|---|---|---|---|")
    for k in sorted({file_class(p[0], globs) for p in hour}):
        b = [p for p in hour if file_class(p[0], globs) == k and p[6] < w8]
        f = [p for p in hour if file_class(p[0], globs) == k and p[6] >= w8]
        print(f"| {k} | {len(b)} | {len({p[0] for p in b})} | {len(f)} | {len({p[0] for p in f})} |")
    tool_hour = [p for p in hour if file_class(p[0], globs) == "tool file" and p[6] >= w8]
    print(f"\nTool files (not pipeline records) changed by two threads within one hour after owners.json: "
          f"{len(tool_hour)} pairs on {len({p[0] for p in tool_hour})} files.")
    for p in sorted(tool_hour, key=lambda p: p[6]):
        print(f"- {p[6]:%m-%d %H:%M} `{p[0]}`: {p[2].split(' (')[0]} then {p[3].split(' (')[0]}, "
              f"{p[1]:.1f} min apart ({p[4][:8]}, {p[5][:8]})")

    m = merges(repo, a.rev)
    resolved = [r for r in m if r[2]]
    rf = Counter(f for r in resolved for f in r[2])
    print("\n## 2. Merges\n")
    both = [r for r in m if r[3]]
    print(f"Merge commits on main: {len(m)} (each is a push that met another thread's push first). "
          f"Merges where both sides changed a file: {len(both)}, on {len({f for r in both for f in r[3]})} files. "
          f"Merges with a hunk matching neither side (a conflict resolved by hand): "
          f"{len(resolved)}, touching {len(rf)} files:")
    for f, n in rf.most_common(12):
        print(f"- `{f}`: {n}")

    comp = builder_compliance(repo, changes, threads)
    after = [r for r in comp]
    other = [r for r in after if not r[6]]
    print("\n## 3. Who changed tool files\n")
    print("Pipeline records (kernel.json, tool-reviews.json, ledgers) are left out: every thread writes them through pipeline.py.")
    print(f"File changes to a tool's files while owners.json existed: {len(after)}; by the builder "
          f"named at the commit's parent: {len(after) - len(other)}; by another thread: {len(other)}.")
    oc = Counter((r[3], r[4].split(' (')[0], r[5].split(' (')[0]) for r in other)
    for (tid, actor, b), n in oc.most_common(20):
        print(f"- {tid}: {n} by {actor} (builder {b})")

    rows = waits(repo, data, now)
    print("\n## 4. Waits on a tool's builder\n")
    print(f"Requests read from thread messages: {len(rows)} "
          f"(kinds: {dict(Counter(r['kind'] for r in rows))}; outcomes: {dict(Counter(r['outcome'] for r in rows))}).")
    print("Times in minutes from the request to the change's commit (author time), or to the reply for a "
          "permission. A change committed before the request was under way already.\n")
    done = [r for r in rows if r["to_end"] is not None]
    for label, sel in [
        ("all done", done),
        ("done, not across the usage-limit stop", [r for r in done if not r["spans_stop"]]),
        ("kind change, blocked yes", [r for r in done if r["kind"] == "change" and r["blocked"] == "yes" and not r["spans_stop"]]),
        ("kind change, blocked partial or no", [r for r in done if r["kind"] == "change" and r["blocked"] != "yes" and not r["spans_stop"]]),
        ("kind brief", [r for r in done if r["kind"] == "brief" and not r["spans_stop"]]),
        ("kind finding", [r for r in done if r["kind"] == "finding" and not r["spans_stop"]]),
        ("kind permission (to reply)", [r for r in done if r["kind"] == "permission"]),
        ("via the coordinator", [r for r in done if r["via"] == "coordinator"]),
    ]:
        print(f"- {label}: {describe([r['to_end'] for r in sel])}")
    pre = [r for r in done if r["to_end"] is not None and r["to_end"] < 0]
    print(f"\nChanges committed before their request: {len(pre)}.")
    blocked = [r for r in done if r["blocked"] == "yes" and not r["spans_stop"]]
    print(f"Minutes a requester waited with its work stopped (blocked yes, done, not across the stop, permissions included): "
          f"{sum(max(0, r['to_end']) for r in blocked):.0f} over {len(blocked)} requests.")
    print("\nAcross the usage-limit stop (2026-11-27 to 2026-11-29):")
    for r in [r for r in done if r["spans_stop"]]:
        print(f"- {r['id']} {r['requester']} → {r['builder']} ({r['tool']}): {r['to_end'] / 60:.1f} h")
    print("\nOpen at measurement:")
    for r in [r for r in rows if r["outcome"] == "open"]:
        print(f"- {r['id']} {r['requester']} → {r['builder']} ({r['tool']}), blocked {r['blocked']}: "
              f"open {r['age_open'] / 60:.1f} h. {r['note']}")
    print("\n| Id | Requester → builder | Tool | Kind | Blocked | To change | To reply |")
    print("|---|---|---|---|---|---|---|")
    for r in rows:
        tc = fmt(r["to_change"]) if r["to_change"] is not None else ("open" if r["outcome"] == "open" else "—")
        tr = fmt(r["to_reply"]) if r["to_reply"] is not None else "—"
        print(f"| {r['id']} | {r['requester'].split(' (')[0]} → {r['builder']} | {r['tool']} | {r['kind']} | "
              f"{r['blocked']} | {tc} | {tr} |")


if __name__ == "__main__":
    main()
