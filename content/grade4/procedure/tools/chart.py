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
Keys and counts across worked solutions (note 101): a family's keys are trace keys or instance keys by
Rule K (instance keys when, at every play over Θ, they need no more copy commits, and somewhere fewer);
per column and row, an instance's distinct products take indexes by Rule C″ (the fewest such that
conflicting commits differ), and the count is the most any instance uses over Θ; the
columns are as many as the most any worked solution uses (a final carry's column included);
"given_rows" is the most numbers written in.

pool.py adds each pool instance it solves to a Tally and records `derive`'s result (with the kind of
keys); the item compiler places products by `place_of` with the record's kind of keys.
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


def sigs(steps):
    """{step id: signature} as the item compiler names a commit (compile.ts compileMethod): the rule, its
    input carriers (a given, or the product of an earlier commit, with a component) and its result; a
    repeat of the same commit within one trace is numbered (@2, @3, ...)."""
    sig_of, seen = {}, {}
    for st in steps:
        ins = []
        for ref in st.get("inputs") or []:
            base, _, comp = ref.partition("#")
            kind, _, name = base.partition(":")
            c = ("given:" + name if kind == "given" else "given:" + name[name.index(":") + 1:] if kind == "read"
                 else "product:" + sig_of[name])
            ins.append(c + ("#" + comp if "#" in ref else ""))
        b = f"{st['rule']}({','.join(ins)})={_canon(st['result'])}"
        k = seen.get(b, 0)
        seen[b] = k + 1
        sig_of[st["id"]] = f"{b}@{k + 1}" if k else b
    return sig_of


def _canon(v):
    if isinstance(v, float) and v.is_integer():
        v = int(v)
    if isinstance(v, list):
        return "[" + ",".join(_canon(x) for x in v) + "]"
    return json.dumps(v, separators=(",", ":"), ensure_ascii=False)


def _trace_keys(steps):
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


KINDS = ("trace", "instance")


def place_of(traces, keys="trace", _sigs=None):
    """[{step id: (column, production, ordinal)} per worked solution of one instance], the key each
    product's cell is found by; {} for a trace that writes no chart. Trace keys count a production's
    products in a column within the trace; instance keys count the instance's distinct products of the
    production in the column, first occurrence, traces in stored order (note 101 Rule K). The item
    compiler places products by this same function, with the family's kind of keys from the record."""
    if keys == "anchor":
        # a written anchor of a chart step (tools/split_anchor.py): its layout is the source's chart cut to the
        # step's column, one column and the step's own cell (translate.anchor_source_key; tools/record.py)
        out = []
        for st in traces:
            if len(st) != 1:
                raise ValueError(f"chart keys 'anchor' place a one-step trace, not {len(st)} steps")
            out.append({st[0]["id"]: (0, st[0]["rule"], 0)})
        return out
    per = [_trace_keys(st) for st in traces]
    if keys == "trace":
        return per
    if keys != "instance":
        raise ValueError(f"chart keys are 'trace', 'instance' or 'anchor', not {keys!r}")
    ordn, key_of, out = {}, {}, []
    for st, pk, so in zip(traces, per, _sigs or [sigs(st) for st in traces]):
        d = {}
        for s in st:
            p = pk.get(s["id"])
            if p is None:
                continue
            g = so[s["id"]]
            if g not in key_of:
                key_of[g] = (p[0], p[1], ordn.get((p[0], p[1]), 0))
                ordn[(p[0], p[1])] = ordn.get((p[0], p[1]), 0) + 1
            d[s["id"]] = key_of[g]
        out.append(d)
    return out


def _deps(traces, sl):
    """Per trace its commits (signatures), and each commit's direct dependencies (inputs and `after`)."""
    held, deps = [], {}
    for st, so in zip(traces, sl):
        held.append(frozenset(so.values()))
        for s in st:
            d = {so[r.partition("#")[0][5:]] for r in (s.get("inputs") or []) + (s.get("after") or []) if r.startswith("step:")}
            deps.setdefault(so[s["id"]], set()).update(d)
    return held, deps


def _closure(x, deps):
    out, todo = set(), [x]
    while todo:
        for y in deps.get(todo.pop(), ()):
            if y not in out:
                out.add(y)
                todo.append(y)
    return out


def conflict(x, y, held, deps, memo=None):
    """Two distinct commits that may not share a cell (note 101 Rule C″): one trace holds both, or some
    methods A ∋ x and B ∋ y hold both dependency closures in A ∩ B and neither depends on the other (one
    state can offer both)."""
    memo = {} if memo is None else memo
    cx = memo[x] if x in memo else memo.setdefault(x, _closure(x, deps))
    cy = memo[y] if y in memo else memo.setdefault(y, _closure(y, deps))
    for a in held:
        if x in a and y in a:
            return True
        for b in held:
            if x in a and y in b:
                common = a & b
                if cx <= common and cy <= common and x not in cy and y not in cx:
                    return True
    return False


def least_colours(nodes, adj, lo):
    """The fewest indexes such that adjacent commits differ, at least lo: (count, the lexicographically
    least assignment in the order of nodes)."""
    for k in range(lo, len(nodes) + 1):
        col = {}

        def go(i):
            if i == len(nodes):
                return True
            for c in range(k):
                if all(col.get(m) != c for m in adj[nodes[i]]):
                    col[nodes[i]] = c
                    if go(i + 1):
                        return True
                    del col[nodes[i]]
            return False

        if go(0):
            return k, dict(col)
    return 0, {}


def observe(traces):
    """One instance's chart under both kinds of keys, or None when no worked solution writes a chart:
    (given rows, columns, structure). The structure holds, per kind, each trace's products as (commit,
    key, read by pv.compose), and the conflicting pairs of commits (by first-occurrence index)."""
    if not any(s["rule"] == SPLIT for st in traces for s in st):
        return None
    given = max(sum(1 for s in st if s["rule"] == SPLIT) for st in traces)
    width = max((len(s["result"]) for st in traces for s in st if s["rule"] == SPLIT and isinstance(s["result"], list)), default=0)
    sl = [sigs(st) for st in traces]
    held, deps = _deps(traces, sl)
    order, idx, col_of = [], {}, {}
    per_kind = {}
    for kind in KINDS:
        rows = []
        for st, pk, so in zip(traces, place_of(traces, kind, sl), sl):
            read = {ref.partition(":")[2].partition("#")[0] for s in st if s["rule"] == READS for ref in s.get("inputs") or []}
            t = []
            for s in st:
                k = pk.get(s["id"])
                if k is None:
                    continue
                g = so[s["id"]]
                if g not in idx:
                    idx[g] = len(order)
                    order.append(g)
                    col_of[idx[g]] = k[0]
                t.append((idx[g], k, s["id"] in read))
                width = max(width, k[0] + 1)
            rows.append(tuple(t))
        per_kind[kind] = tuple(rows)
    # only commits of one column can share a cell, so only their conflicts are needed
    memo = {}
    edges = frozenset((i, j) for i in range(len(order)) for j in range(i + 1, len(order))
                      if col_of[i] == col_of[j] and conflict(order[i], order[j], held, deps, memo))
    return given, width, (len(order), per_kind["trace"], per_kind["instance"], edges)


def key_str(k):
    return f"{k[0]}|{k[1]}|{k[2]}"


class Tally:
    """The aggregate over a family's Θ, one instance at a time (note 79 §2.2, note 101): per kind of keys,
    each key's occurrences (per worked solution) and reads by pv.compose; the distinct instance structures;
    the most given rows and columns."""
    def __init__(self):
        self.occ = {k: {} for k in KINDS}
        self.read = {k: {} for k in KINDS}
        self.structs, self.given, self.width = set(), 0, 0

    def add(self, traces):
        o = observe(traces)
        if o is None:
            return
        g, w, struct = o
        self.given, self.width = max(self.given, g), max(self.width, w)
        for kind, per in zip(KINDS, struct[1:3]):
            for t in per:
                for _, k, r in t:
                    self.occ[kind][k] = self.occ[kind].get(k, 0) + 1
                    self.read[kind][k] = self.read[kind].get(k, 0) + (1 if r else 0)
        self.structs.add(struct)

    def merge(self, other):
        for kind in KINDS:
            for k, n in other.occ[kind].items():
                self.occ[kind][k] = self.occ[kind].get(k, 0) + n
                self.read[kind][k] = self.read[kind].get(k, 0) + other.read[kind].get(k, 0)
        self.structs |= other.structs
        self.given, self.width = max(self.given, other.given), max(self.width, other.width)

    def rows(self, kind):
        occ, read = self.occ[kind], self.read[kind]
        return {k: ("answer" if read[k] == occ[k] else FIXED_ROW.get(k[1], "working")) for k in occ}

    @staticmethod
    def _per(struct, kind):
        return struct[1] if kind == "trace" else struct[2]

    def copies(self, struct, kind, rows):
        """Per play (worked solution) of an instance: the products its pv.compose reads directly while they
        sit in the working row, each of which needs a copy commit (note 101 Rule K)."""
        return [sum(1 for _, k, r in t if r and rows[k] == "working") for t in self._per(struct, kind)]

    def keys_kind(self):
        """Rule K: instance keys when, at every play over Θ, they need no more copy commits than trace keys,
        and somewhere fewer; trace keys otherwise."""
        rt, ri = self.rows("trace"), self.rows("instance")
        fewer = False
        for st in self.structs:
            for a, b in zip(self.copies(st, "instance", ri), self.copies(st, "trace", rt)):
                if a > b:
                    return "trace"
                fewer = fewer or a < b
        return "instance" if fewer else "trace"

    def cells(self, kind, rows, struct):
        """{(column, row): indexes} for one instance under Rule C″ (the fewest indexes such that conflicting
        commits differ), and the commits whose worked solutions give them two rows (each sits in the working
        row, since pv.compose does not read it at every occurrence; theory/101 §4)."""
        per = self._per(struct, kind)
        # a commit its traces give different rows sits in the working row (interfaces compile.ts rowOfSig)
        rows_of = {}
        for t in per:
            for i, k, _ in t:
                rows_of.setdefault(i, set()).add(rows[k])
        cr_of, two, first = {}, set(), []
        for t in per:
            for i, k, _ in t:
                if len(rows_of[i]) > 1:
                    two.add(i)
                cr = (k[0], rows[k] if len(rows_of[i]) == 1 else "working")
                if i not in cr_of:
                    cr_of[i] = cr
                    first.append(i)
        adj = {i: set() for i in first}
        for i, j in struct[3]:
            if i in adj and j in adj:
                adj[i].add(j)
                adj[j].add(i)
        out = {}
        for cr in dict.fromkeys(cr_of[i] for i in first):
            nodes = [i for i in first if cr_of[i] == cr]
            sub = {i: adj[i] & set(nodes) for i in nodes}
            lo = max(sum(1 for i, k, _ in t if cr_of[i] == cr) for t in per)
            out[cr] = least_colours(nodes, sub, lo)[0]
        return out, two

    def derive(self, kind=None):
        """The chart record under Rule K's kind of keys (or the given kind), or None when no worked
        solution writes a chart."""
        if not self.structs and not self.given:
            return None
        kind = kind or self.keys_kind()
        rows = self.rows(kind)
        cells, two = {}, 0
        for st in self.structs:
            n, t = self.cells(kind, rows, st)
            two += len(t)
            for ck, v in n.items():
                cells[ck] = max(cells.get(ck, 0), v)
        occ, read = self.occ[kind], self.read[kind]
        return {"keys": kind, "given_rows": self.given, "columns": self.width,
                "rows": {key_str(k): r for k, r in sorted(rows.items())},
                "reads": {key_str(k): [read[k], occ[k]] for k in sorted(occ)},
                "cells": {f"{c}|{r}": v for (c, r), v in sorted(cells.items())},
                **({"two_rows": two} if two else {})}


if __name__ == "__main__":
    import glob, pathlib, sys
    here = pathlib.Path(__file__).resolve().parent.parent
    by = {}
    for f in sorted(glob.glob(str(here / "solved" / "*.json"))):     # the posed problems (procedure/tasks.md)
        d = json.load(open(f))
        for x in d["seeds"]:
            by.setdefault(d["family"], Tally()).add([tr["steps"] for tr in x.get("traces") or []])
    for fid, t in sorted(by.items()):
        d = t.derive()
        if d and (len(sys.argv) < 2 or fid in sys.argv[1:]):
            print(fid, json.dumps({k: d[k] for k in ("keys", "given_rows", "columns", "cells")}))
