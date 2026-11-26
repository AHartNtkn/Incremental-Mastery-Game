"""The place-value chart of a column method (note 79 §§1, 2.2; decision "Column digits are committed at
their chart cell; acts after a wrong commit are graded on their actual inputs").

A step's column is computed from its stored inputs, never from its reason (note 79 §1): `pv.split`
writes a number into the chart, so its component k (`step:sX#k`) is column k; a step whose inputs
all have one column has that column, and `pv.tens` (the carry) has the column one up. A product is a
whole-number result of a step with a column, other than `pv.split` (the numbers written in) and
`pv.compose` (the answer read off). Each product is keyed by (column, production, its ordinal among
that production's products in the column), so a column sum and the sum with its carry are told apart.

Rows (note 79 §2.2), in the note's order:
  - "answer" if `pv.compose` reads the key at every occurrence over Θ;
  - "carry" for `pv.tens`; "regroup" for `pv.add_ten` and `sub.lend`;
  - "working" otherwise.
Counts: per column and row, the most products that land there in one worked solution over Θ (so a
cell's index, its product's rank in the column and row in trace order, is below the count); the
columns are as many as the most any worked solution uses (a final carry's column included);
"given_rows" is the most numbers written in.

certify.py aggregates a Tally over the instances it solves and records `derive`'s result; prove.py
checks a proof's stated chart against its replays with the same functions; the item compiler places
products by `place_of`.
"""
import json

READS = "pv.compose"
SPLIT = "pv.split"
FIXED_ROW = {"pv.tens": "carry", "pv.add_ten": "regroup", "sub.lend": "regroup"}


def _ints(x):
    return isinstance(x, int) and not isinstance(x, bool)


def columns(steps):
    """{step id: column} for the steps whose inputs place them (note 79 §1)."""
    col = {}
    for s in steps:
        if s["rule"] == SPLIT:
            continue
        places = set()
        for ref in s.get("inputs") or []:
            kind, _, name = ref.partition(":")
            if kind != "step":
                places.add(None)
                continue
            sid, _, comp = name.partition("#")
            src = next((t for t in steps if t["id"] == sid), None)
            if src is not None and src["rule"] == SPLIT and comp:
                places.add(int(comp))
            else:
                places.add(col.get(sid))
        if len(places) == 1 and None not in places:
            c = places.pop()
            col[s["id"]] = c + 1 if s["rule"] == "pv.tens" else c
    return col


def place_of(steps):
    """{step id: (column, production, ordinal)} for every product of a chart trace (the key its cell is
    found by), in trace order; {} when the trace writes no chart. The item compiler places products by
    this same function."""
    if not any(s["rule"] == SPLIT for s in steps):
        return {}
    col, seen, out = columns(steps), {}, {}
    for s in steps:
        if s["id"] not in col or s["rule"] in (SPLIT, READS) or not _ints(s["result"]):
            continue
        c = col[s["id"]]
        out[s["id"]] = (c, s["rule"], seen.setdefault((c, s["rule"]), 0))
        seen[(c, s["rule"])] += 1
    return out


def observe(steps):
    """One worked solution's chart: (given rows, number of columns, {key: read by pv.compose}), or None
    when the trace writes no chart."""
    if not any(s["rule"] == SPLIT for s in steps):
        return None
    read = {ref.partition(":")[2].partition("#")[0] for s in steps if s["rule"] == READS for ref in s.get("inputs") or []}
    width = max((len(s["result"]) for s in steps if s["rule"] == SPLIT and isinstance(s["result"], list)), default=0)
    keys = {}
    for sid, k in place_of(steps).items():
        keys[k] = sid in read
        width = max(width, k[0] + 1)
    return sum(1 for s in steps if s["rule"] == SPLIT), width, keys


def key_str(k):
    return f"{k[0]}|{k[1]}|{k[2]}"


class Tally:
    """The aggregate over a family's Θ: per key, occurrences and reads; the distinct key sets; the most
    given rows and columns."""
    def __init__(self):
        self.occ, self.read, self.sets, self.given, self.width = {}, {}, set(), 0, 0

    def add(self, steps):
        o = observe(steps)
        if o is None:
            return
        g, w, keys = o
        self.given, self.width = max(self.given, g), max(self.width, w)
        for k, r in keys.items():
            self.occ[k] = self.occ.get(k, 0) + 1
            self.read[k] = self.read.get(k, 0) + (1 if r else 0)
        self.sets.add(frozenset(keys))

    def merge(self, other):
        for k, n in other.occ.items():
            self.occ[k] = self.occ.get(k, 0) + n
            self.read[k] = self.read.get(k, 0) + other.read.get(k, 0)
        self.sets |= other.sets
        self.given, self.width = max(self.given, other.given), max(self.width, other.width)

    def rows(self):
        return {k: ("answer" if self.read[k] == self.occ[k] else FIXED_ROW.get(k[1], "working")) for k in self.occ}

    def derive(self):
        """The chart record, or None when no worked solution writes a chart."""
        if not self.occ and not self.given:
            return None
        rows = self.rows()
        cells = {}
        for ks in self.sets:
            n = {}
            for k in ks:
                n[(k[0], rows[k])] = n.get((k[0], rows[k]), 0) + 1
            for ck, v in n.items():
                cells[ck] = max(cells.get(ck, 0), v)
        return {"given_rows": self.given, "columns": self.width,
                "rows": {key_str(k): r for k, r in sorted(rows.items())},
                "reads": {key_str(k): [self.read[k], self.occ[k]] for k in sorted(self.occ)},
                "cells": {f"{c}|{r}": v for (c, r), v in sorted(cells.items())}}


if __name__ == "__main__":
    import glob, pathlib, sys
    here = pathlib.Path(__file__).resolve().parent.parent
    by = {}
    for f in sorted(glob.glob(str(here / "bank" / "*.json"))):
        q = json.load(open(f))
        for tr in q.get("traces") or []:
            by.setdefault(q["family"], Tally()).add(tr["steps"])
    for fid, t in sorted(by.items()):
        d = t.derive()
        if d and (len(sys.argv) < 2 or fid in sys.argv[1:]):
            print(fid, json.dumps({k: d[k] for k in ("given_rows", "columns", "cells")}))
