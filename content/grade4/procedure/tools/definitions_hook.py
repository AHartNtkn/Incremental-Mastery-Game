"""Grade 4's addition to the skill definitions (procedure/definitions.py; procedure/tasks.md §3).

A step posed alone is laid out as the chart of the trace it was written from, cut to the step's column
(note 79 §2.1): the problem side needs which family that trace belongs to and the step's key there, under
each kind of chart keys (note 101 Rule K), and never the trace itself. This runs on the skill side, where
the bank is, and hands over only the family's id and the keys.
"""
import json
import re

import chart as CH


def _walk(steps, out):
    for s in steps:
        if s.get("kind") == "call":
            _walk(s.get("expansion") or [], out)
        elif s.get("rule"):
            out.append(s)


def step_extra(anchor, proc):
    m = re.search(r"the inputs of (\S+) step (\S+?)\)?$", anchor.get("numbers", ""))
    if not m:
        return {}
    src = proc / "bank" / f"{m.group(1)}.json"
    if not src.exists():
        return {}
    sq = json.loads(src.read_text())
    rule = anchor["traces"][0]["steps"][0]["rule"]
    traces = []
    for t in sq.get("traces") or []:
        ss = []
        _walk(t["steps"], ss)
        traces.append(ss)
    keys = {}
    for kind in CH.KINDS:
        for st, ks in zip(traces, CH.place_of(traces, kind)):
            if any(x["id"] == m.group(2) and x["rule"] == rule for x in st) and any(x["rule"] == "pv.compose" for x in st) \
                    and m.group(2) in ks:
                keys[kind] = list(ks[m.group(2)])
                break
    return {"source_family": sq["family"], "source_key": keys} if keys else {}
