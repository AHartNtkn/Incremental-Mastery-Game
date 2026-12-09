"""Which steps of grade 4's worked solutions are in the base (P "Where the graph starts"; step 3).

The base is domain/collect/base.json, written by the collecting job before any skill was found: what every
collected source treats as already known. Each entry says what it takes and gives, within bounds (whole numbers
up to 1,000, one-digit facts, fractions in halves, thirds, fourths, sixths and eighths). Here each entry is
matched to the steps and calls of the solutions that do exactly that, within those bounds. A call whose whole
work is in the base is base, with every step inside it: the base is never broken down further.

`mark(trace)` writes "base": <entry id> on each such step and call, in place.
"""
import json
import pathlib

BASE = {b["id"] for b in json.loads((pathlib.Path(__file__).resolve().parents[1] / "domain" / "collect" / "base.json").read_text())}
SMALL_PARTS = {2, 3, 4, 6, 8}       # fraction_from_parts, fraction_on_number_line, simple_equivalent_fractions, ...

ADD = {"column_add", "column_add_many", "add_any", "add_many", "_plus"}
SUB = {"column_sub", "sub_any", "sub_digits", "sub_many"}
MUL = {"multiply", "partial_products", "fact_or_one", "times_one"}
DIV = {"quotient", "divide"}
CMP = {"compare", "compare_big"}
ROUND = {"round_half", "round_digit"}
PV_NOT = {"pv.tenths_as_hundredths", "pv.hundredths_as_tenths", "pv.wholes_and_rest", "pv.times_pow10", "pv.place_product",
          "pv.div10", "pv.units_in", "pv.place_ratio", "pv.tens_count"}


def _ints(vs):
    out = []
    for v in vs:
        if isinstance(v, bool):
            return None
        if isinstance(v, int):
            out.append(v)
        elif isinstance(v, list) and all(isinstance(x, int) and not isinstance(x, bool) for x in v):
            out.extend(v)
        else:
            return None
    return out


def call_base(c):
    """The base entry a whole call is, or None."""
    name, vs, out = c["name"], c.get("values") or [], c.get("out") or []
    iv, io = _ints(vs), _ints(out)
    if iv is None or io is None:
        if name == "frac_compare" and len(vs) == 4 and all(isinstance(x, int) for x in vs):
            iv = vs
        else:
            return None
    if name in ADD and io and max(io) <= 1000 and min(iv, default=0) >= 0:
        return "add_sub_within_1000"
    if name in SUB and iv and iv[0] <= 1000:
        return "add_sub_within_1000"
    if name in MUL and len(iv) >= 2 and io:
        a, b = iv[0], iv[1]
        if a <= 9 and b <= 9:
            return "one_digit_product"
        if a * b <= 100:
            return "properties_within_100"
    if name in DIV and len(iv) >= 2 and 1 <= iv[1] <= 9 and iv[0] % iv[1] == 0 and iv[0] // iv[1] <= 9:
        return "fact_quotient"
    if name in CMP and len(iv) >= 2 and max(iv[:2]) < 1000:
        return "compare_within_1000"
    if name in ROUND and len(iv) >= 2 and iv[0] <= 1000 and iv[1] in (10, 100):
        return "round_within_1000"
    if name in ("expanded", "chart") and iv and max(iv) < 1000:
        return "place_value_within_1000"
    if name == "frac_compare" and len(iv) == 4:
        a_n, a_d, c_n, c_d = iv
        if a_d in SMALL_PARTS and c_d in SMALL_PARTS and (a_n == c_n or a_d == c_d or a_n * c_d == c_n * a_d):
            return "compare_same_part" if (a_n == c_n or a_d == c_d) else "simple_equivalent_fractions"
    if name == "to_improper" and len(iv) >= 3 and iv[2] in SMALL_PARTS:
        return "whole_numbers_as_fractions"
    return None


def step_base(s, vals):
    """The base entry a single step is, or None. vals: its inputs' values."""
    r = s["rule"]
    iv = _ints(vals)
    res = _ints([s["result"]]) if not isinstance(s["result"], (str, bool)) else None
    if r in ("add.fact", "sub.fact", "sub.self", "cnt.next", "cnt.prev", "add.digit_on", "add.carry", "add.decide_carry",
             "sub.decide_lend_here", "sub.decide_no_regroup", "pv.add_ten") and iv is not None and max(iv, default=0) <= 1000:
        return "add_sub_within_1000"
    if r in ("mul.fact", "mul.one", "mul.zero") and iv is not None and len(iv) >= 2 and max(iv[:2]) <= 9:
        return "one_digit_product"
    if r in ("div.fact", "div.one", "div.self", "div.zero") and iv is not None and len(iv) >= 2 and 1 <= iv[1] <= 9 and iv[0] <= 9 * iv[1]:
        return "fact_quotient"
    if r == "cmp.digits":
        return "compare_within_1000"
    if r.startswith("pv.") and r not in PV_NOT and iv is not None and (res is None or max(res, default=0) < 1000) \
            and max(iv, default=0) < 1000:
        return "place_value_within_1000"
    if r in ("rnd.meth_digit", "rnd.meth_halfway") and iv is not None and iv[0] <= 1000 and iv[1] in (10, 100):
        return "round_within_1000"
    if r == "frac.of_parts" and iv is not None and iv[1] in SMALL_PARTS:
        return "fraction_from_parts"
    if r == "frac.whole_as" and iv is not None and iv[0] in SMALL_PARTS:
        return "whole_numbers_as_fractions"
    return None


def mark(trace, givens):
    """Mark the base steps and calls of one worked solution (its steps and its calls), in place."""
    calls = {c["id"]: c for c in trace.get("calls") or []}
    for c in calls.values():
        b = call_base(c)
        if b:
            assert b in BASE, b
            c["base"] = b
    res, rule, place = {}, {}, {}
    for s in trace["steps"]:
        place[s["id"]] = _place(s, rule, place)
        rule[s["id"]] = s["rule"]
        inside = next((calls[c]["base"] for c in s.get("in") or [] if calls[c].get("base")), None)
        if inside:
            s["base"] = inside
        else:
            vals = [_value(r, givens, res) for r in s["inputs"]]
            b = step_base(s, vals)
            # a column's digits stand for that many of its place: the base adds and subtracts whole numbers up
            # to 1,000, so a column step is base only where what it works on, at its place, is within that
            if b == "add_sub_within_1000" and place[s["id"]]:
                big = _ints(vals + ([s["result"]] if not isinstance(s["result"], (str, bool)) else [])) or []
                if max(big, default=0) * 10 ** place[s["id"]] > 1000:
                    b = None
            if b:
                assert b in BASE, b
                s["base"] = b
        res[s["id"]] = s["result"]


def _place(s, rule, place):
    """The place-value chart place a step works in (0 for ones), from the chart cells it reads: a cell of a
    chart written by pv.split is at its index, what a carry passes on is one place up, and any other step's
    result is at the place of what it worked on."""
    out = 0
    for ref in s.get("inputs") or []:
        r, _, comp = ref.partition("#")
        kind, _, sid = r.partition(":")
        if kind != "step" or sid not in rule:
            continue
        if rule[sid] == "pv.split" and comp.isdigit():
            out = max(out, int(comp))
        elif rule[sid] == "add.carry" and comp == "1":
            out = max(out, place[sid] + 1)
        else:
            out = max(out, place[sid])
    return out


def _value(ref, givens, res):
    base, _, comp = ref.partition("#")
    kind, _, name = base.partition(":")
    v = givens.get(name) if kind == "given" else res.get(name) if kind == "step" else (int(name) if name.isdigit() else name)
    for c in comp.split("#") if comp else []:
        v = v[int(c)] if c.isdigit() and isinstance(v, list) and int(c) < len(v) else v[c] if isinstance(v, dict) and c in v else None
    return v
