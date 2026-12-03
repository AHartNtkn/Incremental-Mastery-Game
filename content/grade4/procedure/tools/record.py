"""P step 4, Translate (note 15 §7.18): part 2, the build record (rule 14).

Reads each family's posed pool and the evidence over it (tools/pool.py) with the step types of
tools/translate.py, ranks e over R_T where a family's responses leave it (note 78 rule 4, over the pool),
makes the joint selection by procedure/check.py's rule 11, and writes translation.json and bounds.json.
Kept apart from translate.py so that the pool, which imports translate.py's candidates and evidence, does
not depend on the record's code.

Run from content/grade4/procedure:
    python3 tools/record.py                     (writes translation.json, bounds.json)
    python3 tools/record.py --preview FAMILY OUT (one family's record, for pipeline.py preview)
"""
import collections, glob, json, math, pathlib, re, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import translate as TR      # noqa: E402
from translate import (     # noqa: E402
    BOARD,
    CHARTS,
    CONVENTIONS,
    HERE,
    VOCAB,
    _accepted,
    _ints,
    anchor_source_key,
    candidates,
    contexts,
    contexts_of,
    evidence,
    flat_ints,
)
P, CH, _PLACE = TR.P, TR.CH, TR._PLACE

# ---------------------------------------------------------------- the record (rule 14)
def _js(v):
    """A value as the item compiler keys it: JSON.stringify (no spaces, unicode kept)."""
    return json.dumps(v, separators=(",", ":"), ensure_ascii=False)


RELATIONS = ("<", ">", "=")


def _nudge(v):
    """Values near v of the same shape: a whole number moved by one, a numeral in text moved by one,
    another relation sign, a list with one part moved."""
    if isinstance(v, bool):
        return [not v]
    if _ints(v):
        return [v + 1, v - 1, v + 2, 0, 10 * v + 1]
    if v in RELATIONS:                    # a relation sign: the other two signs
        return [w for w in RELATIONS if w != v]
    if isinstance(v, str):
        m = re.search(r"\d+", v)
        if m:
            return [v[:m.start()] + str(int(m.group()) + d) + v[m.end():] for d in (1, 2)]
        return []
    if isinstance(v, list):
        out = [[*v[:i], w, *v[i + 1:]] for i, x in enumerate(v) for w in _nudge(x)]
        return out + ([[v[1], v[0], *v[2:]]] if len(v) > 1 else [])      # two parts in the wrong order
    return []


def _right(rule, s, ins, v):
    pr = P.PRODUCTIONS[rule]
    if "check" in pr:
        try:
            return bool(pr["check"](ins, v))
        except Exception:
            return False
    return _js(v) == _js(s["result"])


# The unit pair: a measure's unit is the length unit or its square. VOCAB names the two options by role
# (they set m = 2 and the option set's carrier); an item lists them as this context's words, each the
# result of one of the pair's productions on the step's inputs, so the right one is listed exactly
# (§7.18 rules 8, 9; decision "A unit step's options are its context's two unit words").
UNIT_PAIR = ("unit.perimeter", "unit.area")


def listed(rule, tpl, s, c, offer=None):
    """The responses an item offers at this commit: every option of a choice or a vocabulary, else the
    right response and wrong ones a player can make with the template (other cards, gaps, places or shown
    values for a drag; a neighbouring value for a field). Each wrong one is refused by the production."""
    ins = c["inputs"]
    if s.get("options"):
        return [_js(o) for o in s["options"]]
    if rule in UNIT_PAIR:                  # the two unit words of this context, as the productions name them
        return [_js(P.PRODUCTIONS[r]["run"](ins)) for r in UNIT_PAIR]
    if rule in VOCAB:
        return [_js(w) for w in VOCAB[rule]]
    pool = []
    if tpl == "card-drop":
        cards = P._card_left(ins) if rule == "card.put" else [x for x in ins if _ints(x)]
        pool = [[x, *s["result"][1:]] if rule == "card.put" else x for x in cards]
    elif tpl in ("gap-drop", "place-drop") and _ints(s["result"]):
        pool = list(range(max(2, s["result"] + 2)))
    elif tpl == "gap-drop" and rule == "name.periods":
        words = str(ins[0]).replace(",", " ").split()
        pool = [[" ".join(words[:k]), " ".join(words[k:])] for k in range(1, len(words))]
    elif tpl == "slot-fill":
        pool = sorted((x for x in c["shown"] if _ints(x)), key=lambda x: (x != s["result"], x))
    if offer is not None:                 # a board's detents or a tray's tiles: a wrong response is one of them
        pool = sorted(offer, key=lambda x: (abs(x - s["result"]), x))
    else:
        pool += _nudge(s["result"])
    out = [_js(s["result"])]
    for w in pool:
        if _js(w) not in out and not _right(rule, s, ins, w):
            out.append(_js(w))
            break
    return out


def _route_bound(occ):
    """{rule: reason} for the check types with whole-number responses whose check accepts more than one value
    at some commit whose product a later step of the same worked solution reads."""
    read = set()
    for f in sorted((HERE / "bank").glob("*.json")):
        q = json.loads(f.read_text())
        for ti, t in enumerate(q.get("traces") or []):
            st = []
            TR.walk(t["steps"], st, q)
            for x, _ in st:
                for ref in x.get("inputs") or []:
                    if ref.startswith("step:"):
                        read.add((q["id"], ti, ref[5:].split("#")[0]))
    out = {}
    for rule, os_ in sorted(occ.items()):
        pr = P.PRODUCTIONS[rule]
        if "check" not in pr or not all(_ints(s["result"]) for s, _ in os_):
            continue
        for s, c in os_:
            n = TR.accepted_in(rule, c["inputs"], 0, 10 ** TR.DIGITS)
            if n > 1 and (c["problem"], c["trace"], s["id"]) in read:
                out[rule] = (f"note 91 §2, note 69 §5: the check accepts {n:,} values at {c['problem']} {s['id']}, but a later step "
                             f"reads the product, so the stored route goes on only from the trace's {s['result']}; an obstruction "
                             "until the item can follow a route from any accepted value")
                break
    return out


def commits(occ, types, R=None, families=None):
    """[problem][trace][step id] -> {size, listed}: the template's number of distinct responses at that
    commit, as the evidence counts it (candidates), and the responses an item lists (§7.18 rules 8, 9)."""
    out = {}
    for rule, rows in occ.items():
        t = types.get(rule)
        if not t:
            continue
        for s, c in rows:
            got = [x for x in candidates(rule, [(s, c)]) if x[1] == t["template"] and len(x) == 3 and x[2]]
            if not got:
                raise SystemExit(f"translate: {c['problem']} {s['id']}: template {t['template']} has no count at {rule}")
            m, _a = got[0][2][0]
            offer = None
            if t["template"] == "number-board" and R is not None:
                offer = R[rule]                               # the detents are R_T (note 78 rule 5)
                if s["result"] not in offer:                  # the right response must be a detent, or the step cannot be made
                    raise SystemExit(f"translate: {c['problem']} {s['id']} ({rule}): its result {s['result']} is not a detent of the board (R_T)")
            elif t["template"] == "tile-to-cell" and families is not None:
                offer = families[c["family"]]["tray"]         # the family's tray (note 79 §2.1)
            if offer is not None:
                m = len(offer)
            ls = listed(rule, t["template"], s, c, offer)
            if len(ls) < 2 or len(ls) > m:
                raise SystemExit(f"translate: {c['problem']} {s['id']} ({rule}, {t['template']}): no wrong response to list, or more listed than m")
            out.setdefault(c["problem"], {}).setdefault(str(c["trace"]), {})[s["id"]] = {"size": m, "listed": ls}
    return out


def _runs(vals):
    out = []
    for v in sorted(vals):
        if out and v == out[-1][1] + 1:
            out[-1][1] = v
        else:
            out.append([v, v])
    return out




TRAY = list(range(10))      # a chart cell's declared language, one digit (note 80 §3; TRANSLATE.md §1)


def _trays(occ, R):
    """Each chart family's tray: the chart cell's language, 0 to 9, in every family where some type can
    take tile-to-cell (note 80 §3, decision "A chart cell's tray offers its digits, ...")."""
    trays = {}
    for r in occ:
        if any(c[1] == "tile-to-cell" for c in candidates(r, occ[r]) if len(c) == 3):
            for _, c in occ[r]:
                trays[c["family"]] = set(TRAY)
    return trays


def _rows(rule, os_, certs, Rt, resp, ins, trays, ranks):
    """The type's candidates with their evidence over every family's Θ. "e" ranks (note 78 rule 4: uniform
    on the template's responses in R_T where |R_T| >= 2); "e_declared" is rule 8's, which decides
    feasibility (a candidate with e_declared <= 0 is ineligible)."""
    rows = []
    many = Rt is not None and len(Rt) >= 2
    for c in candidates(rule, os_):
        tpl = c[1]
        at = [(fid, cert["ineligible"][f"{rule}|{tpl}"]) for fid, cert in sorted(certs.items())
              if f"{rule}|{tpl}" in (cert.get("ineligible") or {})]
        if len(c) == 3 and c[2] is not None and at:
            # the pick law fails at an instance of a family's Θ (rule 7(a); note 104 §6 step 5)
            c = (c[0], tpl, None, f"{at[0][1]['reason']} (in {at[0][0]} at {json.dumps(at[0][1]['givens'], sort_keys=True)})")
        lack = [fid for fid, cert in sorted(certs.items()) if rule in (cert.get("templates") or {}) and tpl not in cert["templates"][rule]]
        if len(c) == 3 and c[2] is not None and lack:
            # the template cannot commit the step at some instance of a family's Θ: one template per step type
            # serves every occurrence (rule 7(d)), over the pool (tools/pool.py "templates")
            c = (c[0], tpl, None, f"rule 7(d): it cannot commit the step at some instance of {', '.join(lack[:3])}'s Θ")
        if len(c) == 4 or c[2] is None:
            rows.append({"mode": c[0], "template": tpl, "e": 0, "ineligible": c[3] if len(c) == 4 else "none"})
            continue
        if tpl == "number-board":
            # note 78 rule 5: one detent per value of R_T at its place-value position in two hundred charts
            if Rt is None:
                rows.append({"mode": c[0], "template": tpl, "e": 0, "ineligible": "the type has no certified whole-number results"})
                continue
            out_ = sorted(v for v in Rt if not 0 <= v < CHARTS * 100)
            if out_:
                rows.append({"mode": c[0], "template": tpl, "e": 0, "ineligible": f"a result in Θ, {out_[-1]:,}, is outside the board's charts 0 to {CHARTS * 100 - 1}"})
                continue
            if len(Rt) == 1:
                rows.append({"mode": c[0], "template": tpl, "e": 0, "ineligible": "R_T has one value: one detent (rule 8: e = 0)"})
                continue
            a = max(_accepted(rule, json.loads(x), Rt) for x in ins) if ins else 1
            e8 = rank = 1 - a / len(Rt)                 # the detents are R_T: both laws are uniform on them
        elif tpl == "tile-to-cell":
            fams_ = {cx["family"] for _, cx in os_}
            if Rt is not None and not Rt <= set(TRAY):
                # rule 7(b): where the product is not a tile, no tile is correct; rule 7(d) then refuses the type
                rows.append({"mode": c[0], "template": tpl, "e": 0, "ineligible": f"a result in Θ, {max(Rt - set(TRAY))}, is not a tile of the tray 0 to 9"})
                continue
            e8 = min(1 - max(_accepted(rule, json.loads(x), trays[f]) for x in ins) / len(trays[f]) for f in fams_)
            rank = (1 - max(_accepted(rule, json.loads(x), Rt) for x in ins) / len(Rt)) if many else e8
        else:
            e8 = evidence(c[2])
            for cert in certs.values():                  # the least over every family's Θ
                e8 = min(e8, cert["least_evidence"].get(f"{rule}|{tpl}", e8))
            rank = e8
            if many and tpl in ("number-field", "answer-field"):
                rank = 1 - max(_accepted(rule, json.loads(x), Rt) for x in ins) / len(Rt)
            elif many and f"{rule}|{tpl}" in resp:
                # responses drawn from the context (note 78 rule 4): in a family whose responses all lie in
                # R_T the declared law is rule 4's law and its least evidence stands; in one with a response
                # outside R_T the record computes the least under the law uniform over the responses in R_T,
                # context by context, over the family's pool (least_at)
                key, rank = f"{rule}|{tpl}", 2
                for fid, cert in certs.items():
                    if key not in (cert.get("responses") or {}):
                        continue
                    if set(cert["responses"][key]) - Rt:
                        if key not in ranks.get(fid, {}):
                            raise SystemExit(f"translate: {fid} {key} offers {sorted(set(cert['responses'][key]) - Rt)[:5]}, "
                                             "outside R_T, and the record has no least for it")
                        rank = min(rank, ranks[fid][key])
                    else:
                        rank = min(rank, cert["least_evidence"].get(key, 2))
                rank = min(rank, 1.0)
        e8, rank = math.floor(e8 * 1e6) / 1e6, math.floor(rank * 1e6) / 1e6    # never rounded up (G14)
        if e8 <= 0:
            rows.append({"mode": c[0], "template": tpl, "e": 0, "e_declared": e8, "ineligible": "e = 0 under rule 8's declared law"})
            continue
        rows.append({"mode": c[0], "template": tpl, "e": rank, "e_declared": e8, "carrier": _carrier(rule, tpl, os_)})
    return rows


def _source_key(q, src, kind):
    """A written anchor's step's key in the problem it was written from, under that family's kind of keys
    (note 101 Rule K): the key its row is read by."""
    sid = q["numbers"].rsplit(" step ", 1)[1].rstrip(")")
    rule = q["traces"][0]["steps"][0]["rule"]
    sq = json.loads((HERE / "bank" / f"{src}.json").read_text())
    traces = []
    for t in sq.get("traces") or []:
        ss = []
        TR.walk(t["steps"], ss, sq)
        traces.append([x for x, _ in ss])
    for st, keys in zip(traces, CH.place_of(traces, kind)):
        if any(x["id"] == sid and x["rule"] == rule for x in st) and any(x["rule"] == "pv.compose" for x in st) and sid in keys:
            return keys[sid]
    return None


def _carrier(rule, tpl, os_):
    """The response carrier a candidate shows, for note 81 rule 7's C (decision "Template selection breaks
    remaining ties by the fewest response carriers in the build"): each board, tray, option set and field
    counted once in the whole build. A board is its type's; the tray is shared; an option set is its
    options; a field is its template; a drag onto the context's own objects (cards, gaps, places, slots)
    shows no response carrier of its own."""
    if tpl == "number-board":
        return f"board:{rule}"
    if tpl == "tile-to-cell":
        return "tray"
    if tpl == "option-drop":
        opts = VOCAB.get(rule) or next((s.get("options") for s, _ in os_ if s.get("options")), [])
        return "options:" + json.dumps(sorted(map(str, opts)))
    if tpl in CONVENTIONS["field_templates"]:
        return f"field:{tpl}"
    return None


def _charted(steps):
    rules = {s.get("rule") for s in steps}
    return "pv.split" in rules and "pv.compose" in rules


def _chart_fams():
    """The families whose bank traces write numbers into the chart and read the answer off it (note 79 §2);
    the record adds those whose pool instances do (chart_pool)."""
    out = set()
    for f in sorted(glob.glob(str(HERE / "bank" / "*.json"))):
        q = json.load(open(f))
        if any(_charted(t["steps"]) for t in q.get("traces") or []):
            out.add(q["family"])
    return out


def chart_pool(certs):
    """Add to CHART_FAMS each family some instance of whose pool writes into the chart: items pose the
    whole pool, so its layout must carry the chart wherever a posed instance needs it."""
    import catalog as C
    import pool as PL
    for fid, cert in certs.items():
        if fid in CHART_FAMS or "pool" not in cert:
            continue
        if any(_charted(t.steps) for g in PL.members(cert["pool"]) for _, t in C.FAMILIES[fid].solve_all(g)):
            CHART_FAMS.add(fid)


CHART_FAMS = _chart_fams()
ANCHOR_CHARTS = {}            # a written anchor's one-column chart (filled by record)


def _chart_record(chart):
    """families[f].chart and .rows from the certificate's chart (note 79 §2.2): every cell drawn at every
    parameter, the given rows first, then per column its working, carry, regroup and answer cells. A
    cell's index is given per instance by note 101's Rule C″ under the family's kind of keys (Rule K)."""
    cells = []
    for c in range(chart["columns"]):
        for i in range(chart["given_rows"]):
            cells.append({"id": f"c{c}-given-{i}", "column": c, "row": "given", "index": i})
        for row in ("working", "carry", "regroup", "answer"):
            for i in range(chart["cells"].get(f"{c}|{row}", 0)):
                cells.append({"id": f"c{c}-{row}-{i}", "column": c, "row": row, "index": i})
    return {"columns": chart["columns"], "given_rows": chart["given_rows"], "cells": cells}, chart["rows"]


def _bounds(q, fam_types, trays, R, types):
    """The bounds table of one item (note 79 §2.2, review 9 EE1): the drag-carried values the item can
    show (its givens' whole numbers, its tray's tiles, its boards' detents) and, per production of a drag
    type the item's traces use, every tuple of those values within the production's bounds with its run.
    A tuple over the pool that is not listed is outside the bounds."""
    import itertools
    pool = set()
    flat_ints(q.get("givens", {}), pool)
    pool = {v for v in pool if _ints(v)}
    pool |= trays.get(q["family"], set())
    for r in fam_types:
        if types.get(r, {}).get("template") == "number-board":
            pool |= R.get(r, set())
    pool = sorted(pool)
    out, skipped = {}, []
    for r in sorted(fam_types):
        t = types.get(r) or {}
        pr = P.PRODUCTIONS[r]
        if t.get("mode") != "drag" or pr.get("role") == "choose" or "in_bounds" not in pr:
            continue
        k = pr.get("arity")
        if not k or len(pool) ** k > 200_000:
            skipped.append(r)
            continue
        rows = []
        for ins in itertools.product(pool, repeat=k):
            v = list(ins)
            try:
                ok = bool(pr["in_bounds"](v))
            except Exception:
                ok = False
            if ok:
                rows.append([v, pr["run"](v) if "run" in pr else None])
        out[r] = rows
    return {"pool": pool, "productions": out, "not_tabulated": skipped}


def _rule6(ct, occ, R, layouts, chk, fams, families):
    """Note 80 rule 6 (decision "A chart cell's tray offers its digits, and a faster drag of equal evidence
    dominates"), for the one pair of drags whose worst-case inspected items the note derives: a type's
    number board against the tray. Both are one drag per commit. In family f the board build's bound
    exceeds the tray build's by n_t + r - 11, with n_t the types the tray serves in f (this type included)
    and r = |R_T|. Where the difference is positive in every family of the type (so at every commit), the
    board is infeasible; where it is negative in every family, the tray is; a tie in any family leaves both.
    n_t depends on what the other types select, so the selection is repeated until nothing changes. Every
    other pair of drags is left to rule 11 (no worst-case count is derived for it)."""
    while True:
        best = chk.joint_best(ct, layouts, sorted(occ), list(fams) + sorted(f for f in families if f.startswith("step:") and f in layouts))
        if not best or best == "too many":
            return
        _, bt, _ = best
        tile_in = {}
        for r, os_ in occ.items():
            if bt[r]["template"] == "tile-to-cell":
                for _, c in os_:
                    tile_in.setdefault(c["family"], set()).add(r)
        changed = False
        for r in sorted(occ):
            rows = {c["template"]: c for c in ct[r]}
            b, t = rows.get("number-board"), rows.get("tile-to-cell")
            if not b or not t or "ineligible" in b or "ineligible" in t:
                continue
            fams_ = {c["family"] for _, c in occ[r]}
            diff = [len(tile_in.get(f, set()) | {r}) + len(R[r]) - 11 for f in fams_]
            if all(d > 0 for d in diff) and t["e"] >= b["e"]:
                b.update(e=0, e_declared=0, ineligible=f"note 80 rule 6: the tray inspects fewer items at every commit (board minus tray {min(diff)} or more)")
                changed = True
            elif all(d < 0 for d in diff) and b["e"] >= t["e"]:
                t.update(e=0, e_declared=0, ineligible=f"note 80 rule 6: the board inspects fewer items at every commit (board minus tray {max(diff)} or less)")
                changed = True
        if not changed:
            return


def least_at(fid, g, keys, R):
    """{type|template: least e over the contexts of instance g} under note 78 rule 4's law (uniform over the
    responses in R_T)."""
    import catalog as C
    cls = C.FAMILIES[fid]
    traces = [{"method": m, "steps": t.steps} for m, t in cls.solve_all(g)]
    occ = contexts_of([{"id": "x", "givens": g, "traces": traces}])
    out = {}
    for key in keys:
        rule, tpl = key.split("|", 1)
        for _, ctx in occ.get(rule, []):
            V = TR.response_values(rule, tpl, ctx)
            if V is None:
                continue
            W = V & R[rule]
            e = 1 - _accepted(rule, ctx["inputs"], W) / len(W) if W else 0.0
            out[key] = min(out.get(key, 2), e)
    return out


def anchor_results(occ, R):
    """Add to R_T the whole-number results a written anchor's posed pool can hold beyond the families'
    certificates: its declared domain's (note 137) and, where the bank's tuples of its step are fewer than a
    pool, the authored fill's (tools/instances.py authored, theory/128 §4). Each is a problem the game poses,
    so its result must be a detent of the board (note 78 rule 5)."""
    import productions as P
    from instances import authored, chosen
    from pool import POOL_PROBLEMS
    for path in sorted((HERE / "bank").glob("anchor-*.json")):
        a = json.loads(path.read_text())
        st = a["traces"][0]["steps"][0]
        rule, pr = st["rule"], P.PRODUCTIONS[st["rule"]]
        if rule not in R:
            continue
        seen = {json.dumps(c["inputs"], ensure_ascii=False) for _, c in occ.get(rule, []) if not c["problem"].startswith("anchor-")}
        seen.add(json.dumps([a["givens"][f"in{i}"] for i in range(len(st["inputs"]))], ensure_ascii=False))
        seen |= {json.dumps(list(t), ensure_ascii=False) for t in a.get("theta") or []}
        res = [pr["run"](json.loads(k)) for k in seen if "run" in pr]
        if len(seen) < POOL_PROBLEMS and not pr.get("domain"):
            # the authored inputs the pool can take: the first ones farthest first, twice what can fill it
            # (instances passes over one it cannot pose), so the board holds every result it may need
            fill = authored(pr, [json.loads(k) for k in seen])
            ok = {**fill, **{k: None for k in seen}}
            for i, k in enumerate(chosen(ok, set(fill), sorted(seen))):
                if i >= 2 * POOL_PROBLEMS:
                    break
                res.append(fill[k])
        R[rule].update(x for x in res if isinstance(x, int) and not isinstance(x, bool))


def record(only=None, out=None):
    """translation.json: the conventions, every type's candidates with their evidence over the whole
    of every family's Θ (the certificates), the selection by procedure/check.py's own joint rule,
    the family layouts and their certificates.

    only: one family, for a preview (decision "A family's items can be previewed without a pipeline
    run"): the record of that family alone, its own types selected jointly over it, written to out."""
    import csv, importlib.util
    spec = importlib.util.spec_from_file_location("check", HERE.parent.parent.parent / "procedure" / "check.py")
    chk = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(chk)
    sys.path.insert(0, str(HERE / "tools"))
    import catalog as C

    with open(HERE / "domain" / "items.csv", newline="") as f:
        fams = sorted({r["family"] for r in csv.DictReader(f) if r["in_scope"] == "yes"})
    if only:
        fams = [only]
    certs = {}
    for fid in fams:
        p = HERE / "pool" / f"{fid}.json"
        if p.exists():
            certs[fid] = json.loads(p.read_text())
    chart_pool(certs)
    occ = contexts() if not only else contexts_of(
        q for q in (json.load(open(f)) for f in sorted(glob.glob(str(HERE / "bank" / "*.json")))) if q["family"] == only)
    # R_T: each type's certified whole-number results, the union over the certificates (note 78 §7.1)
    R = {}
    for cert in certs.values():
        for rule, v in (cert.get("results") or {}).items():
            R.setdefault(rule, set()).update(x for lo, hi in v for x in range(lo, hi + 1))   # stored as runs
    if not only:
        anchor_results(occ, R)
    # the least ranking e where a family's responses leave R_T (note 78 rule 4), over the family's pool
    ranks = {}
    for fid, cert in certs.items():
        keys = [k for k, v in sorted((cert.get("responses") or {}).items())
                if len(R.get(k.split("|")[0], ())) >= 2 and set(v) - R[k.split("|")[0]]]
        if keys:
            import pool as PL
            least = {}
            for g in PL.members(cert["pool"]):
                for k, e in least_at(fid, g, keys, R).items():
                    least[k] = min(least.get(k, 2), e)
            ranks[fid] = {k: math.floor(e * 1e6) / 1e6 for k, e in least.items() if e <= 1}
    resp = {}
    for cert in certs.values():
        for k, v in (cert.get("responses") or {}).items():
            resp.setdefault(k, set()).update(v)
    chk_in = {}
    for rule, os_ in occ.items():
        for _, c in os_:
            chk_in.setdefault(rule, set()).add(json.dumps(c["inputs"], sort_keys=True, default=str))
    for cert in certs.values():
        for rule, ins in (cert.get("check_inputs") or {}).items():
            chk_in.setdefault(rule, set()).update(json.dumps(x, sort_keys=True, default=str) for x in ins)
    trays = _trays(occ, R)
    ct = {}
    for rule in sorted(occ):
        ct[rule] = _rows(rule, occ[rule], certs, R.get(rule), resp, chk_in.get(rule, set()), trays, ranks)
    # note 91 §2 with note 69 §5: a check type that accepts more than one whole number at a commit whose product
    # a later step reads continues a stored route only from the trace's own value, so the item accepts one
    # value where the production accepts several (rule 7(b)); until the item can follow a route from any
    # accepted value (the production evaluator), every template of the type is ineligible
    for rule, why in _route_bound(occ).items():
        for row in ct[rule]:
            row.update(e=0, e_declared=0, ineligible=why)
    layouts, families = {}, {}
    DOMAIN_FAMS = {f["id"]: f for f in json.loads((HERE / "domain" / "families.json").read_text())}
    for fid in fams:
        cls = C.FAMILIES[fid]
        story = "story" in cls.givens
        cert = certs.get(fid)
        ok = bool(cert) and cert["failures"] == 0
        # the stored pool the game poses (tools/pool.py; P §7.3 step 1, §7.18 rule 12)
        support = {"method": "pool", "pool": f"procedure/pool/{fid}.json",
                   "instances": (cert or {}).get("instances")}
        if cert:
            support["bank"] = cert.get("bank")
        if getattr(cls, "restricted", None):
            # a draw that corrects the source family and so loses part of its support (LOG item 82)
            support.update(restricted=True, **cls.restricted)

        status = "certified" if ok else "outstanding"
        charted = fid in CHART_FAMS
        layouts[fid] = [
            ({"id": "rack", "requires": {}, "medium_commits": 0, "sentences": 1, "cert_cost": (cert or {}).get("instances", 0), "auxiliary_families": 0}
             if not charted else
             {"id": "rack", "feasible": False, "why": "the traces write the numbers into the place-value chart and read the answer off it; "
                                                      "an unlabelled place per product drops the chart the method carries forward (rule 10; note 79 §2)"}),
            {"id": "statement-with-fields", "feasible": False, "why": "its givens are tokens of text and every commit a result field (§7.18 rule 13)"},
        ]
        if charted:
            if not (cert or {}).get("chart"):
                raise SystemExit(f"translate: {fid} writes a chart but its certificate records none (run the pool stage)")
            layouts[fid].append({"id": "chart", "requires": {}, "medium_commits": 0, "sentences": 1,
                                 "cert_cost": (cert or {}).get("instances", 0), "auxiliary_families": 0})
        families[fid] = {
            "layout": ("the givens in their public order on a neutral rack: numbers as number-cards, pictures as figures"
                       + (", each clause of the story as a phrase-card holding its numbers as number-cards" if story else "")
                       + "; the goal as one sentence; an empty, unlabelled place for each product"),
            "layout_id": "rack",
            # ✓_G (rule 1): the final response decoded and checked, including the required scored work. The
            # player commits every step (decision 2026-11-24), so the scored work is every step of one
            # stored method; a route succeeds when it completes one, and is irredundant when it contains no
            # other method (LOG item 86).
            "success": f"the final answer accepted by the checker {cls.checker!r}, and every step of one stored method committed",
            # status "certified" is the parameter certificate of rule 12 (§6 items 1-3 and 5); that the
            # admitted routes conform to the stored methods (§6 item 4) is gates G10 and G16, at step 6
            "support": {"status": status, "covers": "rule 12: totality, correctness, evidence and largest results over the posed pool; "
                        "route conformance is gates G10 and G16 (P step 6)", **support},
        }
    # The written anchors (§7.3 step 4; tools/split_anchor.py): family step:<production>, one problem
    # each, the single step with the inputs it had on a sampled trace. Θ is that one instance, so the
    # support is enumerated by the bank's own step-checked trace, and its (type, template) evidence is
    # already in the source family's certificate, which counts the same step on the same inputs.
    for p in ([] if only else sorted((HERE / "bank").glob("anchor-*.json"))):
        q = json.loads(p.read_text())
        fid = q["family"]
        sk = anchor_source_key(q)
        layouts[fid] = [
            ({"id": "rack", "requires": {}, "medium_commits": 0, "sentences": 1, "cert_cost": 1, "auxiliary_families": 0} if not sk else
             {"id": "rack", "feasible": False, "why": "the step's product has a chart cell in the trace it was written from; its layout is "
                                                      "that chart cut to the step's column (rule 10; note 79 §2.1)"}),
            {"id": "statement-with-fields", "feasible": False, "why": "its givens are tokens of text and every commit a result field (§7.18 rule 13)"},
        ]
        if sk:
            src = q["numbers"].split("the inputs of ", 1)[1].split(" step ", 1)[0]
            scert = certs.get(json.loads((HERE / "bank" / f"{src}.json").read_text())["family"]) or {}
            row = (scert.get("chart") or {}).get("rows", {}).get(CH.key_str(_source_key(q, src, (scert.get("chart") or {}).get("keys", "trace")))) \
                or CH.FIXED_ROW.get(sk[1], "working")
            ANCHOR_CHARTS[fid] = ({"given_rows": 1, "columns": 1, "cells": {f"0|{row}": 1}, "rows": {CH.key_str((0, sk[1], 0)): row}},
                                  {CH.key_str((0, sk[1], 0)): row})
            layouts[fid].append({"id": "chart", "requires": {}, "medium_commits": 0, "sentences": 1, "cert_cost": 1, "auxiliary_families": 0})
        families[fid] = {
            "layout": "the givens in their public order on a neutral rack: numbers as number-cards; the goal as one sentence; "
                      "an empty, unlabelled place for the product",
            "layout_id": "rack",
            "success": "the one step committed and accepted by its production",
            "support": {"status": "certified", "method": "enumerated", "instances": 1, "anchor": q["id"],
                        "certificate": f"procedure/bank/{p.name} (its one instance, step-checked when written)",
                        "covers": "rule 12 over a one-instance Θ: the stored trace is step-checked (totality, correctness); "
                                  "its evidence and result occur at the same step of the sampled problem it was written from"},
        }
    # Registry equivalences (note 35 L1: aliases only under declared equivalences), read by procedure/dag.py
    for fid, (canon, why) in ({} if only else getattr(P, "SAME_TASK", {})).items():     # declared in productions.py (kernel)
        families[fid]["same_task"] = canon
        families[fid]["why"] = why
    # rule 7(d): a type with no feasible template is refused, and so is every family whose worked solutions
    # use it (its items cannot be built); the selection is made over the other types and families, and the
    # refused ones are recorded with the reason (an outstanding obligation, which check.py reports by name)
    # a tile-built field is the fallback: where the step's own drag (an option set, board, tray or drop on the
    # item's own objects) is feasible, the field is not offered, or it would tie on guess resistance and win
    # on carriers alone (Anthony 2026-12-01: no typed input; ItemView builds fields from tiles)
    fields = set(CONVENTIONS["field_templates"])
    for r, rows in ct.items():
        if any(c["template"] not in fields and chk.construct._feasible(c) for c in rows):
            ct[r] = [c if c["template"] not in fields else
                     {"mode": c["mode"], "template": c["template"], "e": 0,
                      "ineligible": "a field is offered only where no other drag template is feasible"} for c in rows]
    obstructed = {r: "; ".join(f"{c['template']}: " + str(c.get("ineligible") or f"e = {c.get('e_declared', c.get('e'))} under rule 8's declared law")
                               for c in ct[r])
                  for r in sorted(occ) if not any(chk.construct._feasible(c) for c in ct[r])}
    refused = {}
    for r in obstructed:
        for _, c in occ[r]:
            refused.setdefault(c["family"], set()).add(r)
        for f, cert in certs.items():           # a type its Θ uses at some instance, though no bank problem of it does
            if r in (cert.get("templates") or {}):
                refused.setdefault(f, set()).add(r)
    for f in refused:
        if f in families:
            families[f]["refused"] = f"rule 7(d): its worked solutions use {', '.join(sorted(refused[f]))}, which has no feasible template"
    occ_sel = {r: [(s, c) for s, c in os_ if c["family"] not in refused] for r, os_ in occ.items() if r not in obstructed}
    occ_sel = {r: os_ for r, os_ in occ_sel.items() if os_}
    fams_sel = [f for f in fams if f not in refused]
    lay_sel = {f: v for f, v in layouts.items() if f not in refused}
    rules = sorted(occ_sel)
    _rule6(ct, occ_sel, R, lay_sel, chk, fams_sel, families)
    best = chk.joint_best(ct, lay_sel, rules, list(fams_sel) + sorted(f for f in families if f.startswith("step:") and f not in refused))
    if not best or best == "too many":
        # a construction refuses rather than writing a record without a selection (rule 11)
        none = sorted(r for r in rules if not any(chk.construct._feasible(c) for c in ct[r])) if not best else []
        raise SystemExit(f"record: the joint selection gives {'no feasible build' if not best else 'too many candidates to compare'}"
                         + (f": no feasible template for {', '.join(none)} ({'; '.join(f'{r}: ' + ', '.join(str(c.get('ineligible') or 'e ' + str(c.get('e_declared', c.get('e')))) for c in ct[r]) for r in none)})" if none else "")
                         + "; translation.json is not written")
    types, bounds = {}, {}
    if best:
        _, bt, bl = best
        # min_evidence is rule 8's e (the declared law, which feasibility uses); ranking_evidence is rule 4's,
        # which rule 11 ranks by (note 78 rules 4 and 8)
        types = {r: {"mode": bt[r]["mode"], "template": bt[r]["template"],
                     "min_evidence": bt[r].get("e_declared", bt[r]["e"]), "ranking_evidence": bt[r]["e"]} for r in rules}
        for r, why in obstructed.items():
            types[r] = {"mode": None, "template": None, "refused": f"rule 7(d): no feasible template ({why})"}
        # the selected layout; a chart family's cells, rows and tray (note 79 §§2.1-2.2)
        fam_types = {}
        for r, os_ in occ_sel.items():
            for _, c in os_:
                fam_types.setdefault(c["family"], set()).add(r)
        for f, cert in certs.items():          # the types its whole Θ uses, not only its bank problems' (rule 7(d))
            if f not in refused:
                fam_types.setdefault(f, set()).update(r for r in (cert.get("templates") or {}) if r in types)
        for f, l in bl.items():
            families[f]["layout_id"] = l["id"]
            if l["id"] == "chart" and f in ANCHOR_CHARTS:
                ch, rows_ = ANCHOR_CHARTS[f]
                families[f]["layout"] = "one column of the place-value chart: the step's input written in, and the cell of its product; the family's tray"
                families[f]["chart"], families[f]["rows"] = _chart_record(ch)[0], rows_
                families[f]["keys"] = "anchor"          # one product in one column, the step's own cell (chart.place_of)
                families[f]["tray"] = TRAY if any(types[r]["template"] == "tile-to-cell" for r in fam_types.get(f, ())) else []
            elif l["id"] == "chart":
                families[f]["layout"] = ("the place-value chart: a column per place, the givens written in as rows, a working, carry, "
                                         "regroup and answer cell per column as many as Θ needs, all drawn from the start; the "
                                         "family's tray of tiles; the goal as one sentence")
                families[f]["chart"], families[f]["rows"] = _chart_record(certs[f]["chart"])
                families[f]["keys"] = certs[f]["chart"].get("keys", "trace")     # note 101 Rule K
                families[f]["tray"] = TRAY if any(types[r]["template"] == "tile-to-cell" for r in fam_types.get(f, ())) else []
        # what each family's selected build puts on the canvas, in 44-px cells (review 10 FF3): each board's
        # detents, the chart's cells, the tray's tiles and the option chips of its option-drop types. The
        # givens are not counted (no drawing convention for cards and figures), so this is a lower bound.
        for f in families:
            if f in refused:
                continue
            ts = fam_types.get(f, set())
            boards = {r: len(R.get(r, ())) for r in ts if types[r]["template"] == "number-board"}
            chips = {r: len(VOCAB.get(r) or next((x.get("options") or [] for x, _ in occ[r]), [])) for r in ts
                     if types[r]["template"] == "option-drop"}
            cells = len(families[f].get("chart", {}).get("cells", []))
            need = sum(boards.values()) + cells + len(families[f].get("tray", [])) + sum(chips.values())
            families[f]["canvas"] = {"board_detents": dict(sorted(boards.items())), "chart_cells": cells,
                                     "tray_tiles": len(families[f].get("tray", [])), "option_chips": sum(chips.values()),
                                     "cells_needed_lower_bound": need, "canvas_cells": BOARD,
                                     "uncounted": "the givens' cards and figures (no drawing convention declared)"}
        over = sorted(f for f, v in families.items() if "canvas" in v and v["canvas"]["cells_needed_lower_bound"] > BOARD)
        if over:
            # fitting the declared canvas is part of rule 11's feasibility (rule 10; review 10 FF3): the selected
            # build is infeasible in these families, so the selection must search builds with the fit as a constraint
            raise SystemExit(f"translate: the selected build does not fit the canvas in {over} "
                             f"({[families[f]['canvas']['cells_needed_lower_bound'] for f in over]} cells of {BOARD})")
        trays_sel = {f: set(v.get("tray", [])) for f, v in families.items()}
        for p in sorted((HERE / "bank").glob("*.json")):
            q = json.loads(p.read_text())
            if only and q["family"] != only or q["family"] in refused:
                continue
            bounds[q["id"]] = _bounds(q, fam_types.get(q["family"], set()), trays_sel, R, types)
    # the refusals in one place (resolution of problem 38, Result: a reportable obstruction; its lost source
    # weight is stated, as rule 12's lost scope is): each refused type's reason, each refused family's reason
    # and types, and the in-scope weight (items.csv) of the refused families out of the whole
    with open(HERE / "domain" / "items.csv", newline="") as fh:
        wt = [(r["family"], float(r["weight"] or 0)) for r in csv.DictReader(fh) if r["in_scope"] == "yes"]
    lost = sum(w for f, w in wt if f in refused)
    total = sum(w for _, w in wt)
    refusals = {"types": {r: types[r]["refused"] for r in sorted(obstructed)},
                "families": {f: {"reason": families[f]["refused"], "types": sorted(refused[f])} for f in sorted(refused) if f in families},
                "lost_mass": {"weight": lost, "of": total, "share": round(lost / total, 6) if total else 0.0}}
    rec = {"conventions": CONVENTIONS, "media": [], "types": types, "families": families, "refused": refusals,
           "candidates": {"types": ct, "layouts": layouts}, "columns": {}, "commits": commits(occ_sel, types, R, families),
           # R_T per type, as runs [[lo, hi], ...] (note 78 §7.1)
           "results": {r: _runs(v) for r, v in sorted(R.items())}}
    dest = pathlib.Path(out) if out else HERE
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "translation.json").write_text(json.dumps(rec, indent=1, ensure_ascii=False, default=str) + "\n")
    # the bounds table, per item, beside the record (note 79 §2.2; read by the item compiler and the session)
    (dest / "bounds.json").write_text(json.dumps(bounds, separators=(",", ":")) + "\n")
    entry = sorted(r for r, t in types.items() if t["mode"] == "entry")
    if obstructed:
        print(f"refused (rule 7(d)): {', '.join(obstructed)} and the families {', '.join(sorted(refused))}")
    print(f"{len(types)} types: {len(types) - len(entry)} drag, {len(entry)} entry; "
          f"{sum(1 for f in families.values() if f['support']['status'] == 'certified')} of {len(families)} families certified")
    return rec





def preview(fid, out):
    """One family's record from the current inputs (decision "A family's items can be previewed without a
    pipeline run"): its pool is made first (tools/pool.py), then its record alone is written to
    out/translation.json and out/bounds.json. Run only by `pipeline.py preview`, in a scratch copy, so nothing
    reaches the repository."""
    sys.path.insert(0, str(HERE / "tools"))
    import pool as PL
    rec = PL.evaluate(fid)
    PL.OUT.mkdir(exist_ok=True)
    (PL.OUT / f"{fid}.json").write_text(json.dumps(rec, indent=1, default=str) + "\n")
    if rec["failures"]:
        raise SystemExit(f"preview: {fid}'s pool fails: {rec['failed'][:3]}")
    record(only=fid, out=out)


if __name__ == "__main__" and "--preview" in sys.argv:
    i = sys.argv.index("--preview")
    preview(sys.argv[i + 1], sys.argv[i + 2])


if __name__ == "__main__" and "--preview" not in sys.argv:
    record()
