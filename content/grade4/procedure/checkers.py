"""Grade 4: the sampled families' checkers, one per family (each recomputes the family's answer from its
givens). They sit beside the step library, not in it: the problem side reads productions.py, and nothing
written from a sampled problem crosses to it (note 147 C5; procedure/tasks.md §4). procedure/construct.py
`signature` adds these to the step library's CHECKERS when it loads the subject on the skill side.
"""
import itertools
from productions import _lengths_match, _best_axes, _mirror_pairs, _same_length_pairs, _outline_sides, _sym_lines, _sym_about, _merge, _attrs_ok, _shape_attr, _kind_of_shape, _pairs_seen, _attr, _possible, _rel_seen, _kind, _kind_exact, _deg, _corner, _named_angle, _is_angle, _F, _int, _rel, _isqrt, _dec_w, _dec_read, _read999, _periods, _words999, _leftover_kind, _figure_name, sum_forms, prod_forms


def _round(n, u):
    return (n + u // 2) // u * u

def _dec_h(s):
    n, u = _dec_read(s)
    return n * (100 // u)

def _words(n):
    """n's name as its words, one tile each (catalog.draw)."""
    th, rest = divmod(n, 1000)
    out = (_words999(th).split() + ["thousand"] if th else []) + (_words999(rest).split() if rest else [])
    return out

def _from_words(w):
    th, rest = _periods(w)
    return (_read999(th) * 1000 if th else 0) + (_read999(rest) if rest else 0)

def _mixed(n, d):
    """n/d as a mixed number with the same parts (no step of the method changes the size of the parts); a fraction below 1
    stays a fraction, and whole parts with nothing over are a whole number (review 3 M4). The fraction of a
    mixed number is its own value [n, d], named by `frac.of_parts` (review 12 M-1)."""
    if n >= d and n % d == 0:
        return n // d
    return [n // d, [n % d, d]] if n >= d else [n, d]

def _factors(n):
    return [k for k in range(1, n + 1) if n % k == 0]

def _expanded(n):
    """The nonzero terms, highest first; a number with one nonzero digit is its own expanded form, a
    one-part answer (LOG item 26), so it is the number itself (LOG item 82)."""
    ts = [int(c) * 10 ** i for i, c in reversed(list(enumerate(reversed(str(n))))) if c != "0"]
    return ts[0] if len(ts) == 1 else ts

def _ratio(g):
    return 10 ** (str(g["b"])[::-1].index(str(g["digit"])) - str(g["a"])[::-1].index(str(g["digit"])))

def _mx(w, n, d):
    return _F(w * d + n, d)

def _leftover(story, total, size):
    kind = next(k for k in map(_leftover_kind, story) if k)
    return total // size + (1 if kind == "must_fit" and total % size else 0)

def _cards_ok(g, r):
    if not _int(r) or sorted(str(r)) != sorted("".join(map(str, g["cards"]))) or _round(r, g["unit"]) != g["target"]:
        return False
    if g["want"] == "any":
        return True
    ok = [int("".join(map(str, q))) for q in itertools.permutations(g["cards"]) if q[0] != 0 and _round(int("".join(map(str, q))), g["unit"]) == g["target"]]
    return r == (max(ok) if g["want"] == "greatest" else min(ok))

CHECKERS = {
    "sum": lambda g, p, r: r == g["a"] + g["b"],
    "difference": lambda g, p, r: r == g["a"] - g["b"],
    "missing_addend": lambda g, p, r: r == g["s"] - g["a"],
    "product": lambda g, p, r: r == g["a"] * g["b"],
    "partial_product": lambda g, p, r: r == g["x"] * g["y"],
    "product_test": lambda g, p, r: r == (g["a"] * g["b"] == g["c"]),
    "quotient_remainder": lambda g, p, r: r == [g["a"] // g["b"], g["a"] % g["b"]],
    "quotient": lambda g, p, r: r == g["a"] // g["b"] and g["a"] % g["b"] == 0,
    "remainder_in_context": lambda g, p, r: r == _leftover(g["story"], g["a"], g["b"]),
    "rounded": lambda g, p, r: r == _round(g["n"], g["unit"]),
    "round_test": lambda g, p, r: r == (_round(g["n"], g["unit"]) == g["target"]),
    "expanded": lambda g, p, r: r == _expanded(g["n"]),
    "relation_test": lambda g, p, r: r == (_rel(g["a"], g["b"]) == g["op"]),
    "ascending": lambda g, p, r: r == sorted([g["a"], g["b"], g["c"], g["d"]]),
    "forms_compare": lambda g, p, r: r == [_expanded(g["a"]), _expanded(g["b"]), _rel(g["a"], g["b"])],
    "digit_ratio": lambda g, p, r: r == _ratio(g),
    "digit_ratio_test": lambda g, p, r: r == (_ratio(g) == g["ratio"]),
    "regroup_units": lambda g, p, r: r == g["count"] * g["from_unit"] // g["to_unit"],
    "from_units": lambda g, p, r: r == g["c1"] * g["u1"] + g["c2"] * g["u2"],
    "factors": lambda g, p, r: r == _factors(g["n"]),
    "factor_test": lambda g, p, r: r == (g["n"] % g["k"] == 0),
    "multiple_factor_test": lambda g, p, r: r == ((g["m"] % g["of"] == 0) and ((g["b"] % g["m"] == 0) == g["factor"])),
    "prime_test": lambda g, p, r: r == (len(_factors(g["n"])) == 2),
    "equiv_numerator": lambda g, p, r: r == [g["a_n"] * g["D"] // g["a_d"], g["D"]],
    "equiv_denominator": lambda g, p, r: r == [g["c_n"], g["a_d"] * g["c_n"] // g["a_n"]],
    "equiv_test": lambda g, p, r: r == (_F(g["a_n"], g["a_d"]) == _F(g["c_n"], g["c_d"])),
    "frac_relation": lambda g, p, r: r == _rel(_F(g["a_n"], g["a_d"]), _F(g["c_n"], g["c_d"])),
    "frac_relation_test": lambda g, p, r: r == (_rel(_F(g["a_n"], g["a_d"]), _F(g["c_n"], g["c_d"])) == g["op"]),
    "between_test": lambda g, p, r: r == (_mx(*g["lo"]) < _mx(*g["mid"]) < _mx(*g["hi"])),
    "like_sum": lambda g, p, r: r == [sum(g["nums"]), g["d"]],
    "like_difference": lambda g, p, r: r == [g["a_n"] - g["c_n"], g["d"]],
    "from_whole": lambda g, p, r: r == [g["d"] - sum(g["nums"]), g["d"]],
    "sum_test": lambda g, p, r: r == (sum(g["nums"]) == g["t_n"]),
    "mixed_sum": lambda g, p, r: r == _mixed(g["w1"] * g["d"] + g["n1"] + g["w2"] * g["d"] + g["n2"], g["d"]),
    "mixed_difference": lambda g, p, r: r == _mixed(g["w1"] * g["d"] + g["n1"] - g["w2"] * g["d"] - g["n2"], g["d"]),
    "mixed_add_sub": lambda g, p, r: r == _mixed(g["w1"] * g["d"] + g["n1"] + g["w2"] * g["d"] + g["n2"] - g["w3"] * g["d"] - g["n3"], g["d"]),
    "mixed_missing": lambda g, p, r: r == _mixed(g["w2"] * g["d"] + g["n2"] - g["w1"] * g["d"] - g["n1"], g["d"]),
    "mixed_from_model": lambda g, p, r: r == [sum(1 for s in g["shapes"] if s["shaded"] == s["parts"]), [g["shapes"][-1]["shaded"], g["shapes"][-1]["parts"]]],
    "whole_times": lambda g, p, r: r == [g["k"] * g["a_n"], g["a_d"]],
    "whole_times_mixed": lambda g, p, r: r == _mixed(g["k"] * g["a_n"], g["a_d"]),
    "whole_times_test": lambda g, p, r: r == (g["k"] * _F(g["a_n"], g["a_d"]) == g["m"] * _F(g["c_n"], g["c_d"])),
    "model_product": lambda g, p, r: r == [len(g["shapes"]), [g["shapes"][0]["shaded"], g["shapes"][0]["parts"]]],
    "sum_times": lambda g, p, r: r == _mixed(g["days"] * sum(g["nums"]), g["d"]),
    "th_sum": lambda g, p, r: r == 10 * g["a"] + g["b"],
    "th_missing_tenths": lambda g, p, r: r == (g["t"] - g["b"]) // 10,
    "decimal": lambda g, p, r: r == _dec_w(g["n"], g["d"]),
    "decimal_test": lambda g, p, r: r == (_F(_dec_h(g["x"]), 100) == _F(g["n"], g["d"])),
    "dec_relation": lambda g, p, r: r == _rel(_dec_h(g["x"]), _dec_h(g["y"])),
    "dec_relation_test": lambda g, p, r: r == (_rel(_dec_h(g["x"]), _dec_h(g["y"])) == g["op"]),
    "tick": lambda g, p, r: r == (_dec_h(g["x"]) - _dec_h(g["start"])) * g["line"]["intervals"] // (_dec_h(g["end"]) - _dec_h(g["start"])),
    "converted": lambda g, p, r: r == g["q"] * {("L", "mL"): 1000, ("kg", "g"): 1000, ("km", "m"): 1000, ("m", "cm"): 100, ("cm", "mm"): 10, ("h", "min"): 60, ("min", "s"): 60, ("yd", "ft"): 3}[(g["from"], g["to"])] + g.get("extra", 0),
    "units_ascending": lambda g, p, r: r == sorted(g["units"], key=lambda u: {"mm": 1, "cm": 10, "m": 1000, "km": 1_000_000}[u]),
    "area": lambda g, p, r: r == g["l"] * g["w"],
    "perimeter": lambda g, p, r: r == 2 * (g["l"] + g["w"]),
    "side_from_area": lambda g, p, r: r == g["A"] // g["l"],
    "square_side": lambda g, p, r: r == g["P"] // 4,
    "area_perimeter": lambda g, p, r: r == [g["l"] * g["w"], 2 * (g["l"] + g["w"])],
    "larger_perimeter": lambda g, p, r: r == [2 * (g["A1"] // g["s1"] + g["s1"]), 4 * _isqrt(g["A2"]),
                                              _rel(2 * (g["A1"] // g["s1"] + g["s1"]), 4 * _isqrt(g["A2"]))],
    "model_difference": lambda g, p, r: r == [g["models"][0]["shaded"] - g["models"][1]["shaded"], g["models"][0]["parts"]],
    "model_parts_for": lambda g, p, r: r == g["a_n"] * g["model"]["parts"] // g["a_d"],
    "equiv_test_model": lambda g, p, r: r == (_F(g["a_n"], g["a_d"]) == _F(g["model"]["shaded"], g["model"]["parts"])),
    "angle_missing": lambda g, p, r: r == g["whole"] - sum(g["known"]),
    "angle_sum": lambda g, p, r: r == sum(g["parts"]),
    "angle_measure": lambda g, p, r: r == (g["ray"]["inner"] if g["base"] == "right" else g["ray"]["outer"]),
    "circle_fraction": lambda g, p, r: r == [g["deg"], 360],
    "turn_degrees": lambda g, p, r: r == 360 * g["n"] // g["d"],
    "count_degrees": lambda g, p, r: r == g["n"],
    "straight_test": lambda g, p, r: r == (abs(g["figure"]["rays"][0] - g["figure"]["rays"][1]) == 180),
    "figure_name": lambda g, p, r: r == _figure_name(g["figure"]),
    "from_words": lambda g, p, r: r == _from_words(g["words"]) and _words(r) == g["words"],
    "words_relation_test": lambda g, p, r: r == (_rel(_from_words(g["words"]), g["b"]) == g["op"]),
    "expanded_words_test": lambda g, p, r: r == (sum(c * u for c, u in zip(g["coefs"], g["units"])) == _from_words(g["words"])),
    "other_rectangle": lambda g, p, r: isinstance(r, list) and len(r) == 2 and r[0] * r[1] == g["A"] and sorted(r) != sorted([g["l"], g["A"] // g["l"]]),
    "dec_between": lambda g, p, r: _dec_h(g["x"]) < _dec_h(r) < _dec_h(g["y"]),
    "dec_less": lambda g, p, r: 0 < _dec_h(r) < _dec_h(g["x"]),
    "dec_closest": lambda g, p, r: r in g["cands"] and all(abs(_dec_h(r) - _dec_h(g["x"])) <= abs(_dec_h(c) - _dec_h(g["x"])) for c in g["cands"]),
    "estimate_total": lambda g, p, r: r == sum(_round(n, g["unit"]) for n in g["nums"]),
    "closest_left": lambda g, p, r: r in g["cands"] and all(abs(r - (g["goal"] - g["done1"] - g["done2"])) <= abs(c - (g["goal"] - g["done1"] - g["done2"]))
                                                           for c in g["cands"] if c != r),     # a tie passes either
    "scale_read": lambda g, p, r: r == g["label"] // g["scale"]["intervals"] * g["scale"]["level"],
    "between_units": lambda g, p, r: g["low"] < r < g["q"] * 1000,
    "rounds_to_with_cards": lambda g, p, r: _cards_ok(g, r),
    "plot_tick": lambda g, p, r: r == g["n"] * g["line"]["intervals"] // g["d"] and (g["n"] * g["line"]["intervals"]) % g["d"] == 0,
    "mixed_sum_test": lambda g, p, r: r == (g["wholes"] * g["d"] + sum(g["nums"]) == g["t_w"] * g["d"] + g["t_n"]),
    "more_than_one": lambda g, p, r: r == (g["k"] * g["a_n"] > g["a_d"]),
    "multiple_with_factor": lambda g, p, r: r == (g["m"] % g["of"] == 0 and g["m"] % g["k"] == 0),
    "model_sum": lambda g, p, r: r == [sum(s["shaded"] for s in g["shapes"]), g["shapes"][0]["parts"]],
    "place_quotient_test": lambda g, p, r: r == (g["a"] // g["b"] == g["c"]),
    "chain_mul_div": lambda g, p, r: r == g["a"] * g["b"] // g["c"] and g["a"] * g["b"] % g["c"] == 0,
    "chain_mul_add": lambda g, p, r: r == g["n"] * g["p1"] + g["n"] * g["p2"],
    "chain_mul_group": lambda g, p, r: r == _leftover(g["story"], g["rows"] * g["per_row"], g["size"]),
    "chain_sub_div": lambda g, p, r: r == _leftover(g["story"], g["total"] - g["used"], g["size"]),
    "angle_equation_straight": lambda g, p, r: r in sum_forms(180, g['known'][0], g['letter']),
    "angle_equation": lambda g, p, r: r in sum_forms(g['whole'], g['known'][0], g['letter']),
    "angle_equation_solve": lambda g, p, r: isinstance(r, list) and len(r) == 2 and r[1] == g["whole"] - g["known"][0] and r[0] in sum_forms(g['whole'], g['known'][0], g['letter']),
    "equations_mul_div": lambda g, p, r: isinstance(r, list) and len(r) == 2 and r[0] in prod_forms(g['a'] * g['b'], g['a'], g['b'])
        and r[1] in prod_forms(g['a'] * g['b'], g['c'], g['letter']),
    "frac_relation_model": lambda g, p, r: r == _rel(_F(g["models"][0]["shaded"], g["models"][0]["parts"]), _F(g["models"][1]["shaded"], g["models"][1]["parts"])),
    "fracs_from_models": lambda g, p, r: r == [[g["models"][0]["shaded"], g["models"][0]["parts"]], [g["models"][1]["shaded"], g["models"][1]["parts"]]],
    "frac_relation_model_write": lambda g, p, r: r == [g["models"][0]["shaded"], g["models"][0]["parts"], g["models"][1]["shaded"], g["models"][1]["parts"],
                                                       _rel(_F(g["models"][0]["shaded"], g["models"][0]["parts"]), _F(g["models"][1]["shaded"], g["models"][1]["parts"]))],
    "dec_less_model": lambda g, p, r: 0 < _dec_h(r) < g["model"]["shaded"] * (100 // g["model"]["parts"]),
    "perimeter_units": lambda g, p, r: r == [2 * (g["l"] + g["w"]), g["unit"]],
    "area_units": lambda g, p, r: r == [g["l"] * g["w"], {"square": g["unit"]}],
    "frac_add_equation": lambda g, p, r: r in sum_forms(f"{sum(g['nums'])}/{g['d']}", f"{g['nums'][0]}/{g['d']}", f"{g['nums'][1]}/{g['d']}"),
    "to_whole": lambda g, p, r: r == [g["d"] - g["n"], g["d"]],
    "th_expr": lambda g, p, r: r == [10 * g["a"], g["b"]],
    "th_expr_model": lambda g, p, r: r == [10 * g["models"][0]["shaded"], g["models"][1]["shaded"]],
    "model_product_test": lambda g, p, r: r == (len(g["shapes"]) == g["k"] and all(s == {"parts": g["a_d"], "shaded": g["a_n"]} for s in g["shapes"])),
    "circle_degrees": lambda g, p, r: r == 360,
    "relation": lambda g, p, r: r == _rel(g["a"], g["b"]),
    "chain_times_join_group": lambda g, p, r: r == _leftover(g["story"], g["a"] + g["k"] * g["a"], g["size"]),
    "chain_add_div": lambda g, p, r: r == _leftover(g["story"], g["a"] + g["b"], g["size"]),
    "chain_add_sub": lambda g, p, r: r == sum(g["nums"]) - g["used"],
    "improper": lambda g, p, r: r == [g["w"] * g["d"] + g["n"], g["d"]],
    "to_mixed": lambda g, p, r: r == _mixed(g["n"], g["d"]),
    "hours_minutes": lambda g, p, r: r == g["w"] * 60 + 60 // g["d"] * g["n"],
    "lengths_ascending": lambda g, p, r: r == sorted(q * {"in": 1, "ft": 12, "yd": 36}[u] for q, u in zip(g["qs"], g["units"])),
    "dec_ascending": lambda g, p, r: r == sorted(g["xs"], key=_dec_h),
    "frac_ascending": lambda g, p, r: r == sorted([g["f1"], g["f2"], g["f3"]], key=lambda f: _F(f[0], f[1])),
    "from_expanded": lambda g, p, r: r == sum(g["terms"]),
    "missing_whole_times": lambda g, p, r: r == g["m"] * g["c_n"] // g["a_n"] and (g["m"] * g["c_n"]) % g["a_n"] == 0,
    "equation_total": lambda g, p, r: r in prod_forms(g['letter'], g['k'], g['each']),
    "whole_minus_times": lambda g, p, r: r == _mixed(g["whole"] * g["a_d"] - g["k"] * g["a_n"], g["a_d"]),
    "equation_and_answer": lambda g, p, r: isinstance(r, list) and len(r) == 2 and r[1] == g["total"] // g["each"] and r[0] in prod_forms(g['total'], g['each'], g['letter']),
}


# Families that are one task (note 67 C5: declared, never inferred), each with its reason. They name sampled
# families, so they are kept here with the checkers, off the problem side.
SAME_TASK = {
    "mul_tens_by_ones": ("mul_1digit", "a multiple of ten times a digit is a number times a digit, done by the "
                                       "same partial products: each executes the other's whole contract"),
}


# ---- the collected forms (tools/collected.py): each judges the answer from the givens alone
def _fr(v):
    return _F(v[0], v[1])


def _amt(v):
    """The value of an amount as given ("3/4", "2 1/8", "5", 7) or as answered (n, [n, d], [w, [n, d]], [w, n, d])."""
    from fractions import Fraction
    if isinstance(v, bool) or v is None:
        raise ValueError(v)
    if isinstance(v, int):
        return Fraction(v)
    if isinstance(v, str):
        s = v.replace(",", "").strip()
        if " " in s:
            w, f = s.split(" ")
            return Fraction(int(w)) + _amt(f)
        if "/" in s:
            n, d = s.split("/")
            return Fraction(int(n), int(d))
        return Fraction(s)
    if len(v) == 2 and isinstance(v[1], list):
        return Fraction(v[0]) + _amt(v[1])
    if len(v) == 2:
        return Fraction(v[0], v[1])
    if len(v) == 3:
        return Fraction(v[0]) + Fraction(v[1], v[2])
    raise ValueError(v)


def _val(v):
    """The value of an amount, or of an expression tree [op, left, right] (tools/collected.py parse_expr)."""
    if isinstance(v, list) and v and v[0] in ("+", "−", "×", "÷"):
        a, b = _val(v[1]), _val(v[2])
        return {"+": a + b, "−": a - b, "×": a * b, "÷": a / b if b else None}[v[0]]
    return _amt(v)


def _dv(v):
    from fractions import Fraction
    return _amt(v) if isinstance(v, list) or "/" in str(v) else Fraction(str(v))


_WORD = {"gt": (">",), "above": (">",), "lt": ("<",), "below": ("<",), "at_least": (">", "="), "at_most": ("<", "=")}


def _clue(x, c):
    return _rel(x, _amt(c[1])) in _WORD[c[0]]


def _in_range(g, r):
    xs = [_amt(x) for x in g["xs"]]
    if "between" in g:
        lo, hi = _amt(g["between"][0]), _amt(g["between"][1])
        want = [x for x in xs if lo < x < hi]
    else:
        w = next(k for k in _WORD if k in g)
        want = [x for x in xs if _rel(x, _amt(g[w])) in _WORD[w]]
    got = [] if r == "none" else [_amt(x) for x in (r if isinstance(r, list) and r and isinstance(r[0], list) else [r])]
    return sorted(got) == sorted(want)


def _is(f):
    """A checker that holds when the answer's value is f(givens) (an answer of the wrong shape fails)."""
    def check(g, p, r):
        try:
            return _amt(r) == f(g)
        except (ValueError, TypeError, ZeroDivisionError):
            return False
    return check


def _equiv_other(g, r):
    try:
        return _amt(r) == _amt(g["x"]) and r != _parse_frac(g["x"])
    except (ValueError, TypeError, ZeroDivisionError):
        return False


def _parse_frac(s):
    if isinstance(s, list):
        return list(s)
    n, d = str(s).split("/")
    return [int(n), int(d)]


CHECKERS.update({
    "quotient_ab": lambda g, p, r: r == ([g["a"] // g["b"], g["a"] % g["b"]] if g["a"] % g["b"] else g["a"] // g["b"]),
    "amount_sum": _is(lambda g: sum(_amt(x) for x in g["xs"])),
    "amount_difference": _is(lambda g: _val(g["x"]) - _val(g["y"])),
    "amount_a_minus_b": _is(lambda g: _val(g["a"]) - _val(g["b"])),
    "missing_addend_amount": _is(lambda g: _val(g["s"]) - _val(g["a"] if "a" in g else g["b"])),
    "missing_part_amount": _is(lambda g: _amt(g["whole"]) - _amt(g["part"])),
    "change_end": _is(lambda g: _amt(g["start"]) + _amt(g["change"])),
    "change_start": _is(lambda g: _amt(g["end"]) - _amt(g["change"])),
    "k_times_x": _is(lambda g: g["k"] * _amt(g["x"][0] if isinstance(g["x"], list) and isinstance(g["x"][-1], str) else g["x"])),
    "equal_test_xy": lambda g, p, r: r == (_amt(g["x"]) == _amt(g["y"])),
    "equiv_with_denominator": lambda g, p, r: (r == "none") if (_amt(g["x"]) * g["d"]).denominator != 1
                                   else (r == [int(_amt(g["x"]) * g["d"]), g["d"]] if len(g["x"]) == 2
                                         else r == [g["x"][0], int((_amt(g["x"]) - g["x"][0]) * g["d"]), g["d"]]),
    "equiv_with_numerator": lambda g, p, r: isinstance(r, list) and r[0] == g["n"] and _amt(r) == _amt(g["x"]),
    "equiv_scale": lambda g, p, r: r == [_parse_frac(g["x"])[0] * g["k"], _parse_frac(g["x"])[1] * g["k"]],
    "equiv_reduce": lambda g, p, r: r == [_parse_frac(g["x"])[0] // g["k"], _parse_frac(g["x"])[1] // g["k"]],
    "equiv_other": lambda g, p, r: _equiv_other(g, r),
    "equiv_k_others": lambda g, p, r: isinstance(r, list) and len(r) == g["k"] and len({str(x) for x in r}) == g["k"]
                                      and all(_equiv_other(g, x) for x in r),
    "count_unit_in": _is(lambda g: _amt(g["x"]) / _amt(g["u"])),
    "whole_times_unit": lambda g, p, r: r == [_parse_frac(g["x"])[0], [1, _parse_frac(g["x"])[1]]],
    "expr_equal_test": lambda g, p, r: r == (_val(g["left"]) == _val(g["right"])),
    "expr_relation_lr": lambda g, p, r: r == _rel(_val(g["left"]), _val(g["right"])),
    "expr_relation_ab": lambda g, p, r: r == _rel(_val(g["a"]), _val(g["b"])),
    "expr_value": lambda g, p, r: _is(lambda g: _val(g["expr"]))(g, p, r) or (
        isinstance(r, list) and len(r) == 2 and all(isinstance(x, int) for x in r) and _val(g["expr"]) == r[0] + _amt([r[1], _val(g["expr"][2])])),
    "x_vs_b": lambda g, p, r: r == _rel(_val(g["x"]), _val(g["b"])),
    "frac_greatest": lambda g, p, r: _amt(r) == max(_amt(x) for x in g["xs"]),
    "frac_ascending_xs": lambda g, p, r: [_amt(x) for x in r] == sorted(_amt(x) for x in g["xs"]),
    "frac_in_range": lambda g, p, r: _in_range(g, r),
    "frac_meeting_clues": lambda g, p, r: _amt(r) in [_amt(x) for x in g["xs"] if all(_clue(_amt(x), c) for c in g["clues"])],
    "dec_xy_relation": lambda g, p, r: r == _rel(_dv(g["x"]), _dv(g["y"])),
    "dec_equal_test": lambda g, p, r: r == (_dv(g["x"]) == _dv(g["y"])),
    "dec_extreme": lambda g, p, r: _dv(r) == (max if g["which"] == "greatest" else min)(_dv(x) for x in g["xs"]),
    "dec_ordered": lambda g, p, r: [_dv(x) for x in r] == sorted((_dv(x) for x in g["xs"]),
                                                                 reverse="greatest" in (g.get("order") or g.get("direction"))),
    "rounded_u": lambda g, p, r: r == _round(g["n"], g["u"]),
    "prime_or_composite": lambda g, p, r: r == (len(_factors(g["n"])) == 2),
    "frac_xy_relation": lambda g, p, r: r == _rel(_fr(g["x"]), _fr(g["y"])),
})


# ---------------------------------------------------------------- amounts in units
# each unit's size in the smallest unit of its kind, for judging answers in units
_SIZE = {"mm": 1, "cm": 10, "m": 1000, "km": 1_000_000, "in": 1, "ft": 12, "yd": 36, "mi": 63_360, "g": 1, "kg": 1000,
         "oz": 1, "lb": 16, "mL": 1, "L": 1000, "c": 1, "pt": 2, "qt": 4, "gal": 16, "s": 1, "min": 60, "h": 3600,
         "day": 86_400, "week": 604_800, "penny": 1, "nickel": 5}


def _qv(v):
    """The value of an amount with a unit, or of an expression of them, in the smallest unit of its kind."""
    if isinstance(v, list) and v[:1] == ["qty"]:
        return _dv(v[1]) * _SIZE[v[2]]
    if isinstance(v, list) and v and v[0] in ("+", "−", "×", "÷"):
        a, b = _qv(v[1]), _qv(v[2])
        return {"+": a + b, "−": a - b, "×": a * b, "÷": a / b}[v[0]]
    return _dv(v)


def _q_given(g):
    q = g["q"]
    return q if isinstance(q, list) and q and isinstance(q[0], str) else ["qty", q, g["unit"]]


def _fit(g):
    a, s = _qv(g["A"]), _qv(g["s"])
    q, r = divmod(a, s)
    return int(q) if not r else [int(q), int(r)]


CHECKERS.update({
    "in_unit": lambda g, p, r: _dv(r) * _SIZE[g["to"]] == _qv(_q_given(g)),
    "measure_relation": lambda g, p, r: r == _rel(_qv(g["a"]), _qv(g["b"])),
    "measure_ratio": lambda g, p, r: _dv(r) == _qv(g["a"]) / _qv(g["b"]),
    "unit_ratio": lambda g, p, r: r == _SIZE[g["a"]] // _SIZE[g["b"]],
    "measure_total": lambda g, p, r: _dv(r) * _SIZE[g["unit"]] == sum(_qv(x) for x in g["xs"]),
    "measure_ordered": lambda g, p, r: sorted(r, key=str) == sorted(g["xs"], key=str) and [_qv(x) for x in r] == sorted(
        (_qv(x) for x in g["xs"]), reverse=g["order"] == "descending"),
    "measure_greatest": lambda g, p, r: r in g["xs"] and _qv(r) == max(_qv(x) for x in g["xs"]),
    "fit_count": lambda g, p, r: r == _fit(g),
})


# ---------------------------------------------------------------- number lines and models
def _line_val(L, k):
    (i, a), (j, b) = L[1][0], L[1][1]
    a, b = _dv(a), _dv(b)
    return a + (k - i) * (b - a) / (j - i)


def _line_gap(L):
    (i, a), (j, b) = L[1][0], L[1][1]
    return (_dv(b) - _dv(a)) / (j - i)


def _line_mark(g):
    L = g["line"]
    (i, a) = L[1][0]
    pos = i + (_dv(g["x"]) - _dv(a)) / _line_gap(L)
    return int(pos) if pos.denominator == 1 else [int(pos), int(pos) + 1]


def _names(r, v):
    return isinstance(r, list) and len(r) >= 2 and all(isinstance(x, list) and _dv(x) == v for x in r) \
        and len({tuple(x) for x in r}) == len(r)


def _between_ok(g, r):
    L = g["line"]
    lo, hi = (_line_val(L, k) for k in g["between"])
    near, far = (lo, hi) if g["nearer"] == g["between"][0] else (hi, lo)
    x = _dv(r)
    return lo < x < hi and abs(x - near) < abs(x - far)


def _vs_b(g, r):
    L = g["line"]
    if "between" in g:
        lo, hi = (_line_val(L, k) for k in g["between"])
        b = _dv(g["b"])
        return r == (">" if b <= lo else "<" if b >= hi else None)
    return r == _rel(_line_val(L, L[2]), _dv(g["b"]))


def _mv(m):
    return _F(m["shaded"], m["parts"])


CHECKERS.update({
    "line_value": lambda g, p, r: _dv(r) == _line_val(g["line"], g["line"][2]),
    "line_mark": lambda g, p, r: r == _line_mark(g),
    "line_vs_b": lambda g, p, r: _vs_b(g, r),
    "line_names": lambda g, p, r: _names(r, _line_val(g["line"], g["line"][2])),
    "line_distance": lambda g, p, r: _dv(r) == abs(_line_val(g["line"], g["line"][2]) - _dv(g["b"])),
    "line_jump": lambda g, p, r: _dv(r[0]) == abs(g["jump"][1] - g["jump"][0]) * _line_gap(g["line"])
        and r[1] == (">" if g["jump"][1] > g["jump"][0] else "<"),
    "line_labels": lambda g, p, r: [_dv(x) for x in r] == [_line_val(g["line"], k) for k in range(g["line"][0])],
    "line_between": lambda g, p, r: _between_ok(g, r),
    "line_for_unit": lambda g, p, r: r in g["lines"] and g["x"][1] % r == 0,
    "model_value": lambda g, p, r: _dv(r) == _mv(g["model"]),
    "model_names": lambda g, p, r: _names(r, _mv(g["model"])),
    "model_of": lambda g, p, r: r["parts"] == g["d"] and r["shaded"] == g["n"] and r["wholes"] * g["d"] >= g["n"] > (r["wholes"] - 1) * g["d"] - (1 if r["wholes"] == 1 else 0),
    "model_of_dec": lambda g, p, r: r["parts"] in (10, 100) and _mv(r) == _dv(g["x"]) and r["wholes"] * r["parts"] >= r["shaded"],
    "models_total": lambda g, p, r: _dv(r) == sum(_mv(m) for m in g["models"]),
    "models_equal_to": lambda g, p, r: (r if isinstance(r, list) else [r]) == [i for i, m in enumerate(g["models"]) if _mv(m) == _amt(g["x"])],
    "fracs_equal_to_model": lambda g, p, r: (r if isinstance(r, list) and r and isinstance(r[0], list) else [r]) == [x for x in g["xs"] if _amt(x) == _mv(g["model"])],
    "groups_model_of": lambda g, p, r: r == ({"groups": g["k"], "each": g["x"]} if "k" in g else {"groups": g["expr"][1], "each": g["expr"][2]}),
    "groups_model_value": lambda g, p, r: _dv(r) == g["model"][0]["groups"] * _amt(g["model"][1]),
})


# ---------------------------------------------------------------- whole numbers
def _g_amt(g, key, unit=None):
    v = g[key]
    if isinstance(v, list) and v and v[0] in ("qty", "+", "−", "×", "÷"):
        return _qv(v) / _SIZE[unit or v[2]]
    return _dv(v)


def _units(*vs):
    out = []
    for v in vs:
        if isinstance(v, list) and v[:1] == ["qty"]:
            out.append(v[2])
        elif isinstance(v, list) and v and v[0] in ("+", "−", "×", "÷"):
            out += _units(v[1], v[2])
    return out


def _digit_val(n, g):
    s = str(n)
    assert s.count(str(g)) == 1
    return g * 10 ** (len(s) - 1 - s.index(str(g)))


def _pairs(n):
    return [[a, n // a] for a in range(1, n + 1) if n % a == 0 and a <= n // a]


def _terms(g):
    out, x, i = [], g["start"], 1
    while len(out) < g["k"]:
        if i > (g.get("after") or 0):
            out.append(x)
        x += g["step"]
        i += 1
    return out


def _positions(g):
    u, out = g["unit"], []
    i = 1
    while True:
        if u[(i - 1) % len(u)] == g["item"]:
            if g.get("limit") and i > g["limit"]:
                return out
            out.append(i)
            if g.get("k") and len(out) == g["k"]:
                return out
            if g.get("next") and len([x for x in out if x > g["after"]]) == g["next"]:
                return [x for x in out if x > g["after"]]
        i += 1


def _upto(g):
    if g.get("k") is None:
        out = []
        for k in g["ks"]:
            x = k
            out.append(x)
            while x % g["until_multiple_of"]:
                x += k
                out.append(x)
        return out
    return list(range(g["k"], g["n"] + 1, g["k"]))


def _blocks_for(g):
    m = g["n"] // g["cube"]
    return [m // 1000, m // 100 % 10, m // 10 % 10, m % 10]


def _contains(g):
    d = g["v"] - g["start"]
    if d < 0:
        return False
    return [True, d // g["step"] + 1] if d % g["step"] == 0 else False


def _norm_words(r):
    return " ".join(r) if isinstance(r, list) else str(r)


CHECKERS.update({
    "times_larger": lambda g, p, r: _dv(r) == _dv(g["k"]) * _g_amt(g, "a", g.get("unit")),
    "times_smaller": lambda g, p, r: _dv(r) * g["k"] == _g_amt(g, "b", g.get("unit") or (min(_units(g["b"]), key=_SIZE.get) if _units(g["b"]) else None)),
    "times_smaller_array": lambda g, p, r: r * g["k"] == g["rows"] * g["columns"],
    "times_k": lambda g, p, r: (r == round(_qv(g["b"]) / _qv(g["a"])) if g.get("about") else _dv(r) == _qv(g["b"]) / _qv(g["a"])),
    "times_k_ab": lambda g, p, r: r * g["b"] == g["a"],
    "units_in": lambda g, p, r: r == (g["n"] // g["u"] if g["n"] % g["u"] == 0 else [g["n"] // g["u"], g["n"] % g["u"]]),
    "units_value": lambda g, p, r: r == g["k"] * g["u"],
    "multiples_around": lambda g, p, r: r == [g["n"] // g["u"] * g["u"], (g["n"] // g["u"] + 1) * g["u"]],
    "digit_value": lambda g, p, r: r == _digit_val(g["n"], g["g"]),
    "digit_ratio_g": lambda g, p, r: r == _digit_val(g["b"], g["g"]) // _digit_val(g["a"], g["g"]),
    "relation_ab": lambda g, p, r: r == _rel(g["a"], g["b"]),
    "closer_to": lambda g, p, r: r == (g["a"] if g["n"] - g["a"] < g["b"] - g["n"] else g["b"]),
    "blocks_value": lambda g, p, r: r == g["cube"] * sum(c * 10 ** (len(g["blocks"]) - 1 - i) for i, c in enumerate(g["blocks"])),
    "blocks_for": lambda g, p, r: r == _blocks_for(g),
    "number_words": lambda g, p, r: _norm_words(r) == " ".join(_words(g["n"])),
    "from_words_g": lambda g, p, r: r == _from_words(g["words"]),
    "divides_test": lambda g, p, r: r == (g["n"] % g["k"] == 0),
    "multiple_of": lambda g, p, r: _int(r) and r % g["k"] == 0 and r > g["above"],
    "factor_pairs_n": lambda g, p, r: [r[i:i + 2] for i in range(0, len(r), 2)] == _pairs(g["n"]),
    "factor_pair_count": lambda g, p, r: r == len(_pairs(g["n"])),
    "factor_of": lambda g, p, r: (r == "none" or r is True) if len(_factors(g["n"])) == 2 else (_int(r) and 1 < r < g["n"] and g["n"] % r == 0),
    "which_divide": lambda g, p, r: (r if isinstance(r, list) else [r]) == ([x for s in g["sizes"] if g["n"] % s == 0 for x in (s, g["n"] // s)] or ["none"]),
    "multiples_upto": lambda g, p, r: r == _upto(g),
    "packages_needed": lambda g, p, r: r == -(-int(_val(g["n"])) // g["k"]),
    "packages_spare": lambda g, p, r: r == -(-g["n"] // g["k"]) * g["k"] - g["n"],
    "sum_xs": lambda g, p, r: r == sum(g["xs"]),
    "amount_left": lambda g, p, r: _amt(r) == _amt(g["x"]) - _amt(g["y"]),
    "amount_left_many": lambda g, p, r: _dv(r) * (_SIZE[g.get("unit") or (min(_units(g["x"], *g["ys"]), key=_SIZE.get) if _units(g["x"], *g["ys"]) else "c")] if _units(g["x"], *g["ys"]) else 1)
        == _qv(g["x"]) - sum(_qv(y) for y in g["ys"]),
    "count_by": lambda g, p, r: r == [g["start"] + g["step"] * i for i in range(1, g["k"] + 1)],
    "pattern_terms": lambda g, p, r: r == _terms(g),
    "pattern_term": lambda g, p, r: r == g["start"] + (g["n"] - 1) * g["step"],
    "pattern_contains": lambda g, p, r: r == _contains(g),
    "repeat_nth": lambda g, p, r: r == g["unit"][(g["n"] - 1) % len(g["unit"])],
    "repeat_positions": lambda g, p, r: r == _positions(g),
    "repeat_extend": lambda g, p, r: r == [g["unit"][i % len(g["unit"])] for i in range(g["count"])],
    "repeat_count": lambda g, p, r: r == g["k"] * g["repeats"] + g["extra"],
    "round_among": lambda g, p, r: (r if isinstance(r, list) else [r]) == [x for x in g.get("xs", g.get("ns")) if _round(x, g["u"]) == g["t"]],
})


# ---------------------------------------------------------------- angles and clocks
def _hands(s):
    h, m = map(int, s.split(":"))
    a = abs((h % 12) * 30 + _F(m, 2) - 6 * m)
    return min(a, 360 - a)


def _clock_min(s):
    h, m = map(int, s.split(":"))
    return h * 60 + m


def _protractor(v):
    if isinstance(v[0], int):
        return abs(v[1] - v[0])
    return abs(v[1][0] - v[0][0])


CHECKERS.update({
    "angle_missing_part": lambda g, p, r: r * g["n"] + sum(g["known"]) == g["whole"],
    "angle_sum_parts": lambda g, p, r: r == sum(g["parts"]),
    "angle_kind_parts": lambda g, p, r: r == _kind_exact(sum(g["parts"])),
    "angle_kind_d": lambda g, p, r: r == _kind_exact(g["d"]),
    "angle_units": lambda g, p, r: r == g["k"] * g["u"],
    "angles_fill_turn": lambda g, p, r: r == 360 // g["d"],
    "turn_fraction": lambda g, p, r: _amt(r) == _F(g["d"], 360),
    "turn_degrees_f": lambda g, p, r: r == 360 * _amt(g["f"]),
    "crossing_angles": lambda g, p, r: r == [180 - g["d"], g["d"], 180 - g["d"]],
    "angles_on_ray": lambda g, p, r: r == 2,
    "protractor_read": lambda g, p, r: r == _protractor(g["rays"]),
    "angle_measure_drawn": lambda g, p, r: r == g["angle"]["d"],
    "angle_kind_drawn": lambda g, p, r: r == _kind(_deg(g["angle"]["rays"][0][0], g["angle"]["rays"][0][1], g["angle"]["rays"][1][1])),
    "draw_angle": lambda g, p, r: r == {"angle": g["d"]},
    "draw_angle_between": lambda g, p, r: isinstance(r, dict) and g["lo"] < r["angle"] < g["hi"],
    "is_angle": lambda g, p, r: r == _is_angle(g["figure"]),
    "angles_of_measure": lambda g, p, r: (r if isinstance(r, list) else [r]) == [k for k, v in g["angles"] if v == g["d"]],
    "angles_of_kind": lambda g, p, r: (r if isinstance(r, list) else [r]) == [a for a in g["angles"] if _kind(_named_angle(g["figure"], a)) == g["kind"]],
    "count_corners": lambda g, p, r: r == len(g["shape"]["polygon"]),
    "count_corner_kind": lambda g, p, r: r == sum(_kind(_corner(g["shape"]["polygon"], i)) == g["kind"] for i in range(len(g["shape"]["polygon"]))),
    "minute_turn": lambda g, p, r: _dv(r) == (_dv(g["amount"]) * (360 if g["unit"] == "hours" else 6) if "amount" in g else 6 * (_clock_min(g["end"]) - _clock_min(g["start"]))),
    "hour_turn": lambda g, p, r: r == 30 * (_clock_min(g["end"]) - _clock_min(g["start"])) // 60,
    "minutes_for_turn_d": lambda g, p, r: r * 6 == g["d"],
    "minutes_for_turn_time": lambda g, p, r: _clock_min(r) == _clock_min(g["start"]) + g["d"] // 6,
    "clock_angle": lambda g, p, r: _amt(r) == _hands(g["t"]),
    "clock_angle_compare": lambda g, p, r: r == (g["t1"] if _hands(g["t1"]) > _hands(g["t2"]) else g["t2"]),
})


# ---------------------------------------------------------------- drawn shapes
def _lst(r):
    return r if isinstance(r, list) else [r]


def _kept(r, xs):
    """The things kept from a list: one kept thing is answered as itself, none as "none"."""
    return r == xs[0] if len(xs) == 1 else _lst(r) == (xs or ["none"])


def _sym_same(r, f):
    want = _sym_lines(f)
    if not want:
        return r == "none"
    return r == want


def _whole_symmetric(g, r):
    half, mirror = r
    line = g["half"]["line"]
    return half == g["half"]["polygon"] and _sym_about({"polygons": [half, mirror]}, *line)


def _contains_segs(big, small):
    big = _merge(big)
    for s in _merge(small):
        if not any(_merge([b, s]) == [b] or _merge([b, s]) == _merge([b]) for b in big):
            return False
    return True


CHECKERS.update({
    "shape_is": lambda g, p, r: r == _kind_of_shape(g["shape"]["polygon"], g["of"]),
    "shapes_of_kind": lambda g, p, r: _kept(r, [n for n, s in g["shapes"] if "polygon" in s and _kind_of_shape(s["polygon"], g["of"])]),
    "shapes_with_attributes": lambda g, p, r: _kept(r, [n for n, s in g["shapes"] if all(
        (a == "symmetry_lines" or "polygon" in s) and _attrs_ok_fig(s, {a: c}) for a, c in g["of"])]),
    "shape_meeting_angle_counts": lambda g, p, r: _kept(r, [n for n, s in g["shapes"] if all(_attrs_ok(s["polygon"], {k + "_angles": c}) for k, c in g["counts"])]),
    "has_perpendicular": lambda g, p, r: r == (_pairs_seen(g["shape"]["polygon"], "perpendicular") > 0),
    "has_parallel": lambda g, p, r: r == (_pairs_seen(g["shape"]["polygon"], "parallel") > 0),
    "count_right_angles": lambda g, p, r: r == _attr(g["shape"]["polygon"], "right"),
    "polygon_angle_classify": lambda g, p, r: r == _kind(_corner(g["shape"]["polygon"], g["shape"]["marked"])),
    "triangle_kind_by_angles": lambda g, p, r: r == ("right" if 90 in g["angles"] else "obtuse" if max(g["angles"]) > 90 else "acute") and sum(g["angles"]) == 180,
    "shape_angle_classify": lambda g, p, r: r == {"acute_triangle": "acute", "rectangle": "right", "square": "right"}[g["shape"]],
    "shape_kind_from_attributes": lambda g, p, r: _kept(r, [k for k in g["kinds"] if _possible(k, g["attributes"])]),
    "shape_possible": lambda g, p, r: r == _possible(g["shape"], g["condition"]),
    "lines_relation": lambda g, p, r: r == _rel_seen(*g["lines"]),
    "sides_parallel": lambda g, p, r: r == (_rel_seen(*g["sides"]) == "parallel"),
    "side_pair_describe": lambda g, p, r: r[2] == _rel_seen(g["sides"][g["names"].index(r[0])], g["sides"][g["names"].index(r[1])]),
    "symmetry_lines": lambda g, p, r: _sym_same(r, g["figure"]),
    "symmetry_lines_of_kind": lambda g, p, r: r == {"square": 4, "rectangle": 2, "rhombus": 2}[g["shape"]],
    "symmetry_line_test": lambda g, p, r: r == _sym_about(g["figure"], *g["line"]),
    "symmetry_lines_among": lambda g, p, r: _kept(r, [n for n, f in g["figures"] if _sym_about(f, *f["line"])]),
    "complete_symmetric": lambda g, p, r: _whole_symmetric(g, r),
    "complete_to_symmetry": lambda g, p, r: isinstance(r, dict) and _contains_segs(r["segments"], g["segments"]["segments"])
        and (lambda L: (L if L == "many" else len(L)) == g["k"])(_sym_lines({"segments": _merge(r["segments"])})),
    "draw_shape": lambda g, p, r: isinstance(r, dict) and _kind_of_shape(r["polygon"], g["shape"]),
    "draw_shape_with_attributes": lambda g, p, r: isinstance(r, dict) and len(r["polygon"]) == g["shape"]["sides"]
        and _attrs_ok(r["polygon"], {k: v for k, v in g["shape"].items() if k != "sides"}),
    "draw_perpendicular": lambda g, p, r: r == {"perpendicular_to": g["line"]},
})


def _attrs_ok_fig(f, want):
    """As _attrs_ok, for any drawn figure (lines of symmetry need no polygon)."""
    import operator
    ops = {">": operator.gt, ">=": operator.ge, "<": operator.lt, "<=": operator.le, "=": operator.eq}
    for a, c in want.items():
        x = _shape_attr(f, a)
        op, n = (c[0], c[1]) if isinstance(c, list) else ("=", c)
        if x == "many":
            if op not in (">", ">="):
                return False
            continue
        if not ops[op](x, n):
            return False
    return True


# ---------------------------------------------------------------- area and perimeter
def _rect_ok_ws(g, r):
    half = _F(g["P"], 2)
    if not g["whole"]:
        return _amt(r) == half
    want = [[int(half - w), w] for w in range(1, int(half // 2) + 1)]
    return [r[i:i + 2] for i in range(0, len(r), 2)] == want


def _model_side(v):
    return v if isinstance(v, int) else sum(v)


def _side_lengths(f):
    """Each side's length from its label or a stated fact (as a learner reads the drawing): None where unknown."""
    lab = f["side_labels"]
    got = [None if v in (None, "?") else _amt(v) for v in lab]
    pairs = []
    for line in f.get("lines", []):
        pairs += _mirror_pairs(f, line, loose=True)
    if f.get("symmetry_lines") and not f.get("lines"):
        for line in _best_axes(f, f["symmetry_lines"]):
            pairs += _mirror_pairs(f, line, loose=True)
    if f.get("parallel_pairs") == 2 and len(f.get("polygon", [])) == 4:
        pairs += [[0, 2], [1, 3]]
    pairs += f.get("equal", [])
    if "congruent" in f:
        pairs += _same_length_pairs(f)
    off = 0
    for poly in f.get("polygons", []):
        if len(poly) == 4 and _kind_of_shape(poly, "rectangle"):
            pairs += [[off, off + 2], [off + 1, off + 3]]
        off += len(poly)
    for _ in range(len(got)):
        for i, j in pairs:
            if got[i] is not None and got[j] is None:
                got[j] = got[i]
            if got[j] is not None and got[i] is None:
                got[i] = got[j]
    return got


def _perim_attr(g, r):
    f = g["shape"]
    got = _side_lengths(f)
    use = _outline_sides(f) if "polygons" in f else range(len(got))
    if any(got[i] is None for i in use):
        return r == "cannot"
    return _amt(r) == sum(got[i] for i in use)


def _side_attr(g, r):
    f = g["shape"]
    got = _side_lengths(f)
    unknown = [i for i, x in enumerate(got) if x is None]
    each = (g["P"] - sum(x for x in got if x is not None)) / len(unknown)
    asked = [i for i, v in enumerate(f["side_labels"]) if v == "?"]
    return [_amt(x) for x in _lst(r)] == [got[i] if got[i] is not None else each for i in asked]


CHECKERS.update({
    "rect_area_lw": lambda g, p, r: r * (_SIZE[min(_units(g["l"], g["w"]), key=_SIZE.get)] ** 2 if _units(g["l"], g["w"]) else 1) == _qv(g["l"]) * _qv(g["w"]),
    "rect_area_rc": lambda g, p, r: r == g["r"] * g["c"],
    "square_area": lambda g, p, r: r == g["s"] ** 2,
    "rect_perimeter": lambda g, p, r: r == 2 * (g["l"] + g["w"]),
    "perimeters_compare": lambda g, p, r: r == _rel(sum(g["r1"]), sum(g["r2"])),
    "rect_side_from_area": lambda g, p, r: r * g["side"] == g.get("area", g.get("A")),
    "square_side_from_perimeter": lambda g, p, r: _amt(r) * 4 == g.get("P", g.get("p")),
    "rect_side_from_perimeter": lambda g, p, r: _amt(r) == (_qv(g["P"]) - 2 * _qv(g["l"])) / 2 / (_SIZE[g["P"][2]] if isinstance(g["P"], list) else 1),
    "rect_sides_for_perimeter": lambda g, p, r: _rect_ok_ws(g, r),
    "rect_same_perimeter_less_area": lambda g, p, r: sum(r) == sum(g["r1"]) and r[0] * r[1] < g["r2"][0] * g["r2"][1],
    "rect_from_area_and_difference": lambda g, p, r: r[0] * r[1] == g["A"] and r[0] - r[1] == g["d"] and r[2] == 2 * (r[0] + r[1]),
    "rects_same_area_other_perimeter": lambda g, p, r: _kept(r, [k for k, (a, b) in g["rects"] if a * b == g["r"][0] * g["r"][1] and a + b != sum(g["r"])]),
    "rect_from_product": lambda g, p, r: r == {"polygon": [[0, 0], [g["a"], 0], [g["a"], g["b"]], [0, g["b"]]]},
    "perimeter_of_kind": lambda g, p, r: r == 4 * g["side"],
    "polygon_perimeter_sides": lambda g, p, r: _amt(r) == sum(_amt(x) for x in g["sides"]),
    "polygon_perimeter_units": lambda g, p, r: _dv(r) * _SIZE[g["unit"]] == sum(_qv(x) for x in g["sides"]),
    "rectilinear_area": lambda g, p, r: True and r == (lambda s: s[0] * s[1] + s[4] * s[3])([_qv(x) / _SIZE[g["unit"].rstrip("²")] for x in g["sides"]]),
    "area_model_read": lambda g, p, r: r == [_model_side(g["side"]), _model_side(g["parts"]), _model_side(g["side"]) * _model_side(g["parts"])],
    "perimeter_from_attributes": lambda g, p, r: _perim_attr(g, r),
    "side_from_perimeter_attributes": lambda g, p, r: _side_attr(g, r),
})


def _amp(g):
    side = [g["side"]] if isinstance(g["side"], int) else g["side"]
    n = g["n"] if isinstance(g["n"], int) else None
    parts = []
    for j, v in enumerate(g["parts"]):
        if v is None:
            col = [g["areas"][j]] if isinstance(g["side"], int) else [g["areas"][i][j] for i in range(len(side))]
            i = next((i for i, a in enumerate(col) if a is not None), None)
            v = col[i] // side[i] if i is not None else _expanded(n)[j]
        parts.append(v)
    areas = [s * p for s in side for p in parts]
    return parts + areas + [sum(areas)]


CHECKERS.update({
    "area_model_parts": lambda g, p, r: r == _amp(g),
    "area_from_attributes": lambda g, p, r: r == (lambda lab: (lambda have: next((lab[a] * lab[b] for a in have for b in have
        if a < b and (b - a) % len(lab) in (1, len(lab) - 1)), "cannot"))([i for i, v in enumerate(lab) if v is not None]))(g["figure"]["side_labels"]),
    "symmetric_outline_enough": lambda g, p, r: r == (_qv(g["have"]) / _SIZE[g["have"][2]] >= 2 * sum(_amt(x) for x in g["half"]["side_labels"] if x is not None)),
    "perimeter_expr_match": lambda g, p, r: r == [x for e in g["exprs"] for x in next(([e, k] for k, f in g["shapes"]
        if None not in _side_lengths(f) and _lengths_match(_side_lengths(f), e)), [])],
})


# ---------------------------------------------------------------- fractions and decimals, further forms
def _fracs(r):
    """An answer that is a list of fractions [n, d] (or one fraction): the list, or None for another shape."""
    if isinstance(r, list) and len(r) == 2 and all(isinstance(x, int) for x in r):
        return [r]
    if isinstance(r, list) and all(isinstance(x, list) and len(x) == 2 and all(isinstance(y, int) for y in x) for x in r):
        return r
    return None


def _frac_as_sum(g, r):
    fs = _fracs(r)
    n, d = g["x"]
    return fs is not None and len(fs) >= 2 and (g["k"] is None or len(fs) == g["k"]) and all(f[1] == d and f[0] >= 1 for f in fs) \
        and sum(f[0] for f in fs) == n


def _dec_str(r):
    import re as _r
    return isinstance(r, str) and _r.fullmatch(r"\d+\.\d+", r) is not None


def _whole_times(g, r):
    from fractions import Fraction
    if not isinstance(r, list) or len(r) % 2 or not r:
        return False
    ways = [(r[i], r[i + 1]) for i in range(0, len(r), 2)]
    ok = all(isinstance(w, int) and w >= 1 and _fracs(f) and f[0] >= 2 and w * Fraction(f[0], f[1]) == _amt(g["x"]) for w, f in ways)
    return ok and len({(w, tuple(f)) for w, f in ways}) == len(ways) == (g["ways"] or 1)


def _between(lo, hi, r):
    fs = _fracs(r)
    if fs is None or len(fs) != 1:
        return False
    v = _amt(fs[0])
    return min(lo, hi) < v < max(lo, hi)


def _equiv_pairs(g, r):
    fs = _fracs(r)
    if fs is None or len(fs) != 2 * g["k"]:
        return False
    pairs = [(tuple(fs[i]), tuple(fs[i + 1])) for i in range(0, len(fs), 2)]
    return len(set(pairs)) == g["k"] and all(a[1] == g["d1"] and b[1] == g["d2"] and _amt(list(a)) == _amt(list(b)) for a, b in pairs)


def _meets(g, r):
    fs = _fracs(r)
    if fs is None or len(fs) != 1:
        return False
    n, d = fs[0]
    a, b = g["numerator_pair"]
    return _amt([n, d]) == _amt(g["equal_to"]) and n > g["numerator_above"] and n % g["numerator_factor"] == 0 and n == a * b


def _dec_eq(a, b):
    return _dv(a) == _dv(b)


def _num_val(v):
    return _dv(v) if isinstance(v, list) or "/" in str(v) or "." in str(v) else _amt(v)


CHECKERS.update({
    "frac_as_sum": lambda g, p, r: _frac_as_sum(g, r),
    "to_decimal": lambda g, p, r: _dec_str(r) and _dv(r) == _amt(g["x"]),
    "decimal_to_fraction": lambda g, p, r: _fracs(r) is not None and len(_fracs(r)) == 1 and r[1] in (10, 100) and _amt(r) == _dv(g["x"]),
    "to_mixed_x": lambda g, p, r: isinstance(r, list) and len(r) == 2 and isinstance(r[0], int) and _fracs(r[1]) and 0 < r[1][0] < r[1][1] and _amt(r) == _amt(g["x"]),
    "dec_words": lambda g, p, r: isinstance(r, list) and " ".join(r) == (lambda n, d: _words999(n) + " " + ("tenth" if d == 10 else "hundredth") + ("" if n == 1 else "s"))(*_dec_read(g["x"])),
    "frac_as_whole_times": lambda g, p, r: _whole_times(g, r),
    "times_missing_frac": lambda g, p, r: _fracs(r) is not None and len(_fracs(r)) == 1 and g["k"] * _amt(r) == _amt(g["p"]),
    "times_missing_whole": lambda g, p, r: isinstance(r, int) and r * _amt(g["x"]) == _val(g["p"]),
    "whole_whole_frac": lambda g, p, r: _fracs(r) is not None and len(_fracs(r)) == 1 and _amt(r) == g["a"] * g["b"] * _amt(g["x"]),
    "common_denominator_pair": lambda g, p, r: (lambda fs: fs is not None and len(fs) == 2 and fs[0][1] == fs[1][1] and _amt(fs[0]) == _amt(g["x"]) and _amt(fs[1]) == _amt(g["y"]))(_fracs(r)),
    "equiv_pairs": lambda g, p, r: _equiv_pairs(g, r),
    "frac_meeting_conditions": lambda g, p, r: _meets(g, r),
    "frac_between": lambda g, p, r: _between(_amt(g["x"]), _amt(g["y"]), r),
    "frac_less_than": lambda g, p, r: _fracs(r) is not None and len(_fracs(r)) == 1 and 0 <= _amt(r) < _amt(g["b"]),
    "model_decimal_less": lambda g, p, r: _dec_str(r) and 0 <= _dv(r) < _amt([g["model"]["shaded"], g["model"]["parts"]]),
    "comparison_missing_numerator": lambda g, p, r: _lst(r) == [n for n in range(0, 10 * g["d"] + 1) if _rel(_amt(g["x"]), _amt([n, g["d"]])) == g["sign"]],
    "equiv_among": lambda g, p, r: _kept(r, [y for y in g["ys"] if _amt(y) == _amt(g["x"])]),
    "equiv_pair_among": lambda g, p, r: isinstance(r, list) and len(r) == 2 and all(x in g["xs"] for x in r) and r[0] != r[1] and _amt(r[0]) == _amt(r[1]),
    "dec_equal_among": lambda g, p, r: _kept(r, [y for y in g["xs"] if _num_val(y) == _num_val(g["x"])]),
    "model_decimal_among": lambda g, p, r: _kept(r, [y for y in g["xs"] if _dv(y) == _amt([g["model"]["shaded"], g["model"]["parts"]])]),
    "expr_among_equal": lambda g, p, r: _kept(r, [e for e in g["exprs"] if _val(e) == _val(g["x"])]),
    "expr_among_unequal": lambda g, p, r: _kept(r, [e for e in g["exprs"] if _val(e) != _val(g["x"])]),
    "same_fraction_different_wholes": lambda g, p, r: r == (g["wholes"][0] == g["wholes"][1]),
    "sum_vs": lambda g, p, r: r == _rel(sum(_val(x) for x in g["xs"]), _num_val(g["limit"])),
    "mixed_order": lambda g, p, r: isinstance(r, list) and sorted(map(str, r)) == sorted(map(str, g["xs"])) and [_num_val(x) for x in r] == sorted((_num_val(x) for x in g["xs"]), reverse=g["order"] == "descending"),
    "models_as_hundredths_sum": lambda g, p, r: r == [g["tenths"] * 10 + g["hundredths"], 100],
    "missing_tenths_numerator": lambda g, p, r: isinstance(r, int) and g["a"] + 10 * r == g["s"],
    "frac_sum_model": lambda g, p, r: isinstance(r, dict) and r.get("wholes", 1) == 1 and _amt([r["shaded"], r["parts"]]) == sum(_amt(x) for x in g["xs"]),
    "make_with_units": lambda g, p, r: isinstance(r, list) and len(r) == len(g["units"]) and all(isinstance(c, int) and c >= (1 if g["all_used"] else 0) for c in r)
                                       and sum(c * _amt(u) for c, u in zip(r, g["units"])) == _amt(g["x"]),
})


# ---------------------------------------------------------------- whole numbers, further forms
def _blank_val(s, d):
    return int(s.replace(",", "").replace("_", str(d)))


def _missing_digit(g):
    a, b = g["a"].replace(",", ""), g["b"].replace(",", "")
    lo = 1 if a[0] == "_" or b[0] == "_" else 0
    return [[d, _rel(_blank_val(a, d), _blank_val(b, d))] for d in range(lo, 10)]


def _round_ok(n, t):
    """n rounds to t at some power of ten that t is a multiple of."""
    u = 10
    while t % u == 0 and u <= t:
        if (n + u // 2) // u * u == t:
            return True
        u *= 10
    return False


def _check_claim(g):
    return _val(g["expr"]) == g["claim"]


def _rel_prod_ok(g, r):
    import re as _r
    m = _r.fullmatch(r"\s*(\w+)\s*÷\s*(\w+)\s*=\s*(\w+)\s*", g["eq"])
    a, b, c = m.groups()
    return r in (f"{c} × {b} = {a}", f"{b} × {c} = {a}")


CHECKERS.update({
    "whole_order": lambda g, p, r: r == sorted(g["ns"], reverse=g["order"] == "descending"),
    "nth_in_order": lambda g, p, r: _num_val(r) == sorted(_num_val(x) for x in g["xs"])[g["k"] - 1] and r in g["xs"],
    "words_compare": lambda g, p, r: r == max(_from_words(g["words"]), g["n"]),
    "digit_value_compare": lambda g, p, r: (lambda ns: r == max(ns, key=lambda n: 10 ** str(n)[::-1].index(str(g["g"]))))(g.get("ns") or [g["a"], g["b"]]),
    "share_equally": lambda g, p, r: r == [g["t"] // g["k"], g["t"] % g["k"]],
    "less_by": lambda g, p, r: r == g["n"] - g["d"],
    "start_gain_loss": _is(lambda g: _amt(g["start"]) + _amt(g["gain"]) - _amt(g["loss"])),
    "missing_factor": lambda g, p, r: r * g.get("a", g.get("b")) == g["p"],
    "part_plus_times": lambda g, p, r: r == g["a"] * (1 + g["k"]),
    "times_as_many_model": lambda g, p, r: r == [{"groups": 1, "each": g["a"]}, {"groups": g["k"], "each": g["a"]}],
    "times_as_many_test": lambda g, p, r: r == (g["k"] * g["a"] == g["b"]),
    "groups_count": lambda g, p, r: r == _amt(g["t"]) / _amt(g["x"]),
    "collections_compare": lambda g, p, r: r == _rel(*(sum(c * _amt(s) for c, s in g[k]) for k in ("a", "b"))),
    "tape_compare_parts": lambda g, p, r: (lambda k, v: (lambda one: _lst(r) == [x for key, x in (("A", g["m"] * one), ("B", g["n"] * one), ("A + B", (g["m"] + g["n"]) * one)) if key != k])(
        v // {"A": g["m"], "B": g["n"]}.get(k, g["m"] + g["n"])))(*next(iter(g["given"].items()))),
    "divides_among": lambda g, p, r: _kept(r, [n for n in g["ns"] if n % g["k"] == 0]),
    "common_factor_among": lambda g, p, r: _kept(r, [c for c in (g["candidates"] or range(1, min(g["ns"]) + 1)) if all(n % c == 0 for n in g["ns"])]),
    "round_preimage": lambda g, p, r: r == [g["t"] - g["u"] // 2, g["t"] + g["u"] // 2 - 1],
    "round_riddle": lambda g, p, r: isinstance(r, int) and all(_round_ok(r, v) for v in g["values"]),
    "estimate_difference_vs": lambda g, p, r: r == _rel(g["a"] - g["b"], g["m"]),
    "related_mult_fact": lambda g, p, r: _rel_prod_ok(g, r),
    "answer_check": lambda g, p, r: r == _check_claim(g),
    "missing_digit_compare": lambda g, p, r: r == _missing_digit(g),
})


# ---------------------------------------------------------------- measurement data and line plots
def _data_vals(g):
    if "plot" in g:
        return [_num_val(v) for v, c in g["plot"] for _ in range(c)]
    d = g["data"]
    if d and isinstance(d[0], list) and len(d[0]) == 2 and isinstance(d[0][0], (list, str)) and not isinstance(d[0][1], list) and isinstance(d[0][1], int) and not all(isinstance(x, int) for x in d[0]):
        return [_num_val(v) for v, c in d for _ in range(c)]
    return [_num_val(v) for v in d]


def _plot_ok(g, r):
    from collections import Counter
    try:
        got = Counter({_num_val(v): c for v, c in r})
    except (TypeError, ValueError):
        return False
    return got == Counter(_data_vals(g)) and len(got) == len(r)


def _trim_ok(g, r):
    from collections import Counter
    vals = _data_vals(g)
    out = Counter(_num_val(x) for x in _lst(r))
    if out - Counter(vals):
        return False
    left = list((Counter(vals) - out).elements())
    return len(left) >= g["k"] and max(left) - min(left) <= _amt(g["r"])


def _missing_ok(g, r):
    from collections import Counter
    marks = Counter({_amt(v): c for v, c in g["plot"]})
    want = Counter(_amt(v) for _, v in g["table"])
    names = dict((k, _amt(v)) for k, v in g["table"])
    got = _lst(r)
    if not all(x in names for x in got) or len(set(got)) != len(got):
        return False
    left_out = Counter(names[x] for x in got)
    return all(want[v] - marks.get(v, 0) == left_out.get(v, 0) for v in want)


def _mode(g):
    from collections import Counter
    c = Counter(_data_vals(g)).most_common()
    return c[0][0] if len(c) == 1 or c[0][1] > c[1][1] else None


CHECKERS.update({
    "data_range": lambda g, p, r: _num_val(r) == max(_data_vals(g)) - min(_data_vals(g)),
    "data_min_max": lambda g, p, r: _num_val(r) == (min if g["which"] == "least" else max)(_data_vals(g)),
    "line_plot_make": lambda g, p, r: isinstance(r, list) and _plot_ok(g, r),
    "data_mode": lambda g, p, r: _mode(g) is not None and _num_val(r) == _mode(g),
    "data_total": lambda g, p, r: _num_val(r) == sum(_data_vals(g)),
    "data_sum_at": lambda g, p, r: _num_val(r) == sum(v for v in _data_vals(g) if v == _amt(g["v"])),
    "data_count_at": lambda g, p, r: r == sum(1 for v in _data_vals(g) if v == _amt(g["v"])),
    "data_sum_greatest": lambda g, p, r: _num_val(r) == sum(sorted(_data_vals(g))[-g["k"]:]),
    "data_precision": lambda g, p, r: r == ([1, max(x[-1] for x in g["data"] if isinstance(x, list))] if any(isinstance(x, list) for x in g["data"]) else 1),
    "data_trim_range": lambda g, p, r: _trim_ok(g, r),
    "line_plot_missing": lambda g, p, r: _missing_ok(g, r),
    "equation_shows_times": lambda g, p, r: r == (lambda c, a, b: g["k"] in (a, b))(*_as_product_ck(g["eq"])),
})


def _as_product_ck(s):
    import re as _r
    m = _r.fullmatch(r"\s*([\d,]+)\s*([×÷])\s*([\d,]+)\s*=\s*([\d,]+)\s*", s)
    a, op, b, c = int(m[1].replace(",", "")), m[2], int(m[3].replace(",", "")), int(m[4].replace(",", ""))
    return (c, a, b) if op == "×" else (a, b, c)


# ---------------------------------------------------------------- the long tail
def _gval(n, g):
    s = str(n)[::-1]
    return g * 10 ** s.index(str(g))


def _eq_true(e, name, v):
    def ev(x):
        if x == name:
            return v
        if isinstance(x, list) and x and x[0] in ("+", "−", "×", "÷"):
            a, b = ev(x[1]), ev(x[2])
            return {"+": a + b, "−": a - b, "×": a * b, "÷": a / b if b else None}[x[0]]
        return _amt(x)
    return ev(e[0]) == ev(e[1])


def _subset_ok(g, r):
    from collections import Counter
    got = r if isinstance(r, list) and r and isinstance(r[0], list) else [r]
    try:
        if Counter(map(str, got)) - Counter(map(str, g["sizes"])):
            return False
        return (g["k"] is None or len(got) == g["k"]) and sum(_amt(x) for x in got) == _amt(g["t"])
    except (TypeError, ValueError):
        return False


def _pairs_ok(g, r):
    from collections import Counter
    ns = g["ns"]
    want = Counter(tuple(sorted((ns[i], ns[j]))) for i in range(len(ns)) for j in range(i + 1, len(ns)) if abs(ns[i] - ns[j]) < g["d"])
    if r == "none":
        return not want
    if not isinstance(r, list) or len(r) % 2:
        return False
    return Counter(tuple(sorted((r[i], r[i + 1]))) for i in range(0, len(r), 2)) == want


def _combos(g):
    x = _amt(g["x"])
    us = [_amt(u) for u in g["units"]]

    def ways(rest, k):
        if k == len(us) - 1:
            return 1 if (rest / us[k]).denominator == 1 else 0
        return sum(ways(rest - c * us[k], k + 1) for c in range(int(rest / us[k]) + 1))
    return ways(x, 0)


def _nfac(n):
    return sum(1 for k in range(1, n + 1) if n % k == 0)


def _model_ok(g, m, f):
    return [m["shaded"], m["parts"]] == list(f)


def _same_size(a, b):
    return a["shape"] == b["shape"] and len(a["size"]) == len(b["size"]) and all(abs(x - y) <= 0.03 * max(x, y) for x, y in zip(a["size"], b["size"]))


def _rrp(g, r):
    a_hi, b_lo = g["a"] + g["u"] // 2 - 1, g["b"] - g["u"] // 2
    if b_lo - a_hi > g["d"]:
        return r == "none"
    return isinstance(r, list) and len(r) == 2 and (r[0] + g["u"] // 2) // g["u"] * g["u"] == g["a"] and (r[1] + g["u"] // 2) // g["u"] * g["u"] == g["b"] and abs(r[1] - r[0]) <= g["d"]


CHECKERS.update({
    "missing_subtrahend": lambda g, p, r: g["a"] - r == g["d"],
    "pattern_has_parity": lambda g, p, r: r == any((g["start"] + i * g["step"]) % 2 == (0 if g["parity"] == "even" else 1) for i in range(4)),
    "digit_ratio_pair": lambda g, p, r: isinstance(r, list) and len(r) == 2 and all(x in g["ns"] for x in r) and
                                        (_gval(r[0], g["g"]) == g["r"] * _gval(r[1], g["g"]) or _gval(r[1], g["g"]) == g["r"] * _gval(r[0], g["g"])),
    "digit_ratio_among": lambda g, p, r: _kept(r, [x for x in g["xs"] if _gval(x, g["g"]) == g["r"] * _gval(g["m"], g["g"])]),
    "estimate_product_vs": lambda g, p, r: r == _rel(g["a"] * g["b"], g["m"]),
    "subset_sum": lambda g, p, r: _subset_ok(g, r),
    "equations_for_relation_among": lambda g, p, r: _kept(r, [e for e in g["eqs"] if _eq_true(e, g["relation"]["b"], _amt(g["relation"]["a"]) / g["relation"]["k"])]),
    "per_each_total": lambda g, p, r: _num_val(r) == g["n"] * sum(_amt(x) for x in g["each"]),
    "digit_sum_multiple_of_9": lambda g, p, r: r == (g["n"] % 9 == 0),
    "compare_with_conversion": lambda g, p, r: r == _rel(g["b_per_a"] * _amt(g["x"]), _amt(g["y"])),
    "pairs_within": lambda g, p, r: _pairs_ok(g, r),
    "round_to_both": lambda g, p, r: isinstance(r, int) and all((r + u // 2) // u * u == v for v, u in g["targets"]),
    "forms_match_among": lambda g, p, r: _kept(r, [pr for pr in g["pairs"] if _val(pr[0]) == _from_words(pr[1])]),
    "collections_total": lambda g, p, r: _num_val(r) == sum(c * _amt(s) for c, s in g["xs"]),
    "count_combinations": lambda g, p, r: r == _combos(g),
    "equation_to_comparison": lambda g, p, r: (lambda c, a, b: r in ([c, a, b], [c, b, a]))(*_from_eq_ck(g["eq"])),
    "factor_count": lambda g, p, r: r == _nfac(g["n"]),
    "model_comparisons_correct": lambda g, p, r: _kept(r, [pr for pr in g["pairs"] if _model_ok(g, pr["left"], g["x"]) and _model_ok(g, pr["right"], g["y"])
                                                           and _same_size(pr["left"], pr["right"]) and pr["sign"] == _rel(_amt(g["x"]), _amt(g["y"]))]),
    "estimate_quotient": lambda g, p, r: isinstance(r, int) and abs(r - g["a"] / g["b"]) < 1,
    "patterns_same_rule_among": lambda g, p, r: _kept(r, [q for q in g["patterns"] if all(q[i] % q[i + 1] == 0 and q[i] // q[i + 1] == g["terms"][0] // g["terms"][1] for i in range(2))]),
    "numbers_with_factor_count": lambda g, p, r: _lst(r) == [n for n in range(1, g["n"] + 1) if _nfac(n) == g["c"]],
    "pattern_term_parity": lambda g, p, r: r == ((g["terms"][0] + (g["n"] - 1) * (g["terms"][1] - g["terms"][0])) % 2 == 0),
    "place_value_ratio": lambda g, p, r: r == 10 ** abs(["ones", "tens", "hundreds", "thousands", "ten-thousands", "hundred-thousands"].index(g["places"][0])
                                                         - ["ones", "tens", "hundreds", "thousands", "ten-thousands", "hundred-thousands"].index(g["places"][1])),
    "round_range_preimage": lambda g, p, r: _rrp(g, r),
})


def _from_eq_ck(s):
    import re as _r
    m = _r.fullmatch(r"\s*([\d,]+)\s*=\s*([\d,]+)\s*×\s*([\d,]+)\s*", s)
    return [int(x.replace(",", "")) for x in m.groups()]


def _timeline_ok(g, r):
    names = sorted(set(g["known"]) | {c[0] for c in g["clues"] if c[0] != "|"})
    if not isinstance(r, list) or len(r) != len(names):
        return False
    y = dict(zip(names, r))
    if any(y[k] != v for k, v in g["known"].items()):
        return False
    latest = max(r)
    for c in g["clues"]:
        if c[0] == "|":
            if abs(y[c[1]] - y[c[3]]) != c[-1]:
                return False
            continue
        base = latest if c[2] == "latest" else y[c[2]] if c[2] in y else c[2]
        if y[c[0]] != (base - c[4] if c[3] == "−" else base + c[4]):
            return False
    return True


def _sel_between(g, r):
    import itertools
    vals = [_q_m(x) for x in g["xs"]]
    lo, hi = _q_m(g["lo"]), _q_m(g["hi"])
    got = [x if isinstance(x, list) and x and isinstance(x[0], list) else [x] for x in _lst(r)] if r != "none" else []
    def sets(incl, single):
        out = []
        for k in range(1 if single else 2, len(vals) + 1):
            for c in itertools.combinations(range(len(vals)), k):
                s = sum(vals[i] for i in c)
                if (lo <= s <= hi) if incl else (lo < s < hi):
                    out.append([g["xs"][i] for i in c])
        return out
    return any(got == sets(i, s) for i in (True, False) for s in (True, False))


def _q_m(q):
    return _qv(q) if isinstance(q, list) and q[:1] == ["qty"] else _amt(q)


def _cut_ok(g, r):
    pieces = _cut_ck(g["shape"])
    return isinstance(r, list) and len(r) == len(pieces) and all(_kind_of_shape(p, k) for p, k in zip(pieces, r))


def _cut_ck(f):
    poly, (a, b) = f["polygon"], f["segments"][0]
    i, j = sorted((poly.index(list(a)), poly.index(list(b))))
    return [poly[i:j + 1], poly[j:] + poly[:i + 1]]


def _signs_ok(g, r):
    if not isinstance(r, list) or len(r) != len(g["xs"]) - 1 or not all(s in ("+", "−") for s in r):
        return False
    tot = _amt(g["xs"][0])
    for s, x in zip(r, g["xs"][1:]):
        tot = tot + _amt(x) if s == "+" else tot - _amt(x)
    return tot == _amt(g["target"])


def _most_factors(n):
    m = max(_nfac(k) for k in range(1, n + 1))
    return [k for k in range(1, n + 1) if _nfac(k) == m]


def _has_part_ck(f, part):
    segs = {frozenset(s) for s in f["segments"]}
    if part[0] == "segment":
        return frozenset(part[1:]) in segs
    a, v, b = part[1:]
    return frozenset((a, v)) in segs and frozenset((v, b)) in segs


CHECKERS.update({
    "equations_for_steps_among": lambda g, p, r: _kept(r, [s for s in g["sets"] if all(_eq_true(e, g["situation"]["unknown"], _amt(g["situation"]["groups"] * g["situation"]["size"]) / g["situation"]["shared_among"]) for e in s)]),
    "gain_loss_missing": lambda g, p, r: g["start"] + g["gain"] - r == g["end"],
    "timeline_from_clues": lambda g, p, r: _timeline_ok(g, r),
    "common_multiple": lambda g, p, r: r == next(m for m in range(1, g["a"] * g["b"] + 1) if m % g["a"] == 0 and m % g["b"] == 0),
    "collections_total_vs": lambda g, p, r: r == (sum(c * _amt(s) for c, s in g["xs"]) > _amt(g["limit"])),
    "part_plus_less": lambda g, p, r: r == 2 * g["a"] - g["d"],
    "subset_sum_between": lambda g, p, r: _sel_between(g, r),
    "containers_needed": lambda g, p, r: r == -(-g["a"] * g["b"] // g["k"]),
    "measure_with_ruler": lambda g, p, r: _num_val(r) == round(_amt(g["length"]) / _amt(g["marks"])) * _amt(g["marks"]),
    "pattern_next_from_terms": lambda g, p, r: r == 2 * g["terms"][-1] - g["terms"][-2],
    "packages_for_rounded": lambda g, p, r: r == -(-g["need"] // (g["size"] - g["u"] // 2)),
    "shape_cut_kind": lambda g, p, r: _cut_ok(g, r),
    "count_affordable": lambda g, p, r: r == g["money"] // g["price"],
    "full_groups_of_total": lambda g, p, r: r == int(_val(g["total"]) if "total" in g else sum(g["xs"])) // g["size"],
    "odd_factor_count_upto": lambda g, p, r: _lst(r) == [n for n in range(1, g["n"] + 1) if _nfac(n) % 2],
    "numbers_meeting_among": lambda g, p, r: _kept(r, [x for x in g["xs"] if ("multiple_of" not in g or x % g["multiple_of"] == 0) and ("factor" not in g or x % g["factor"] == 0)
                                                        and ("not_factor_of" not in g or g["not_factor_of"] % x)]),
    "times_as_many_chain": lambda g, p, r: r == g["a"] * g["k1"] * g["k2"],
    "needs_regroup": lambda g, p, r: r == any(int(a) < int(b) for a, b in zip(str(g["a"])[::-1], str(g["b"])[::-1])),
    "signs_to_make": lambda g, p, r: _signs_ok(g, r),
    "off_by": lambda g, p, r: isinstance(r, list) and len(r) == 2 and [_amt(r[0]), _amt(r[1])] == [_amt(g["x"]) - _amt(g["d"]), _amt(g["x"]) + _amt(g["d"])],
    "figure_parts_among": lambda g, p, r: _kept(r, [c for c in g["candidates"] if _has_part_ck(g["figure"], c)]),
    "budget_left": lambda g, p, r: r == [g["budget"] >= g["count"] * g["price"], abs(g["budget"] - g["count"] * g["price"])],
    "most_factors_upto": lambda g, p, r: _lst(r) == _most_factors(g["n"]),
    "comparison_totals_more": lambda g, p, r: r == sum((k - 1) * a for a, k in zip(g["amounts"], g["times"])),
})


def _clock_ck(t, d, back):
    h, m = map(int, t.split(":"))
    mins = sum(n * (60 if u == "h" else 1) for n, u in d)
    tot = (h % 12) * 60 + m + (-mins if back else mins)
    tot %= 12 * 60
    H, M = divmod(tot, 60)
    return f"{H or 12}:{M:02d}"


def _time_ok(g, r, back):
    want = _clock_ck(g["t"], g["d"], back)
    return r == ([want, g["period"]] if g["period"] else want)


def _apply(x, op):
    s, k = op.split()
    k = int(k)
    return {"+": x + k, "−": x - k, "×": x * k, "÷": x / k}[s]


def _rule_ok(g, r):
    if not isinstance(r, list) or len(r) != 2 or not all(isinstance(o, str) and _re_ok(o) for o in r):
        return False
    xs = [g["terms"][0]]
    for i in range(g["condition"]["term"] - 1):
        xs.append(_apply(xs[-1], r[i % 2]))
    return xs[:len(g["terms"])] == g["terms"] and xs[g["condition"]["term"] - 1] < xs[g["condition"]["less_than_term"] - 1]


def _re_ok(o):
    import re as _r
    return _r.fullmatch(r"[+−×÷] \d+", o) is not None


def _rule_terms(g):
    x, out = g["terms"][-1], []
    i = (len(g["terms"]) - 1) % len(g["rule"])
    for _ in range(g["k"]):
        x = _apply(x, g["rule"][i])
        out.append(x)
        i = (i + 1) % len(g["rule"])
    return out


def _fill_ok(g, r):
    if not isinstance(r, list) or len(r) != len(g["statements"]):
        return False
    for d, (a, s, b) in zip(r, g["statements"]):
        if not isinstance(d, int) or not 0 <= d <= 9:
            return False
        if (a.replace(",", "")[0] == "_" or b.replace(",", "")[0] == "_") and d == 0:
            return False
        if _rel(_blank_val(a, d), _blank_val(b, d)) != s:
            return False
    return True


def _pair_cond(g, r):
    if not isinstance(r, list) or len(r) != 2 or not all(x in g["xs"] for x in r) or r[0] is r[1] and g["xs"].count(r[0]) < 2:
        return False
    kind, sign, v = g["condition"]
    a, b = _amt(r[0]), _amt(r[1])
    val = a + b if kind == "sum" else abs(a - b)
    return _rel(val, _amt(v)) == sign


def _meet(g):
    n = g["after"] + 1
    while g["a"][(n - 1) % len(g["a"])] != g["b"][(n - 1) % len(g["b"])]:
        n += 1
    return n


def _nearest(g):
    x = _val(g["x"]) if isinstance(g["x"], list) else _dv(g["x"])
    return min(g["xs"], key=lambda y: abs(_dv(y) - x) if isinstance(y, str) else abs(y - x))


def _sums_ck(g, r):
    a, b = sum(_amt(x) for x in g["xs"]), sum(_amt(x) for x in g["ys"])
    return isinstance(r, list) and len(r) == 2 and r[0] == g["xs" if a < b else "ys"] and _amt(r[1]) == abs(a - b)


CHECKERS.update({
    "time_before": lambda g, p, r: _time_ok(g, r, True),
    "time_after": lambda g, p, r: _time_ok(g, r, False),
    "clock_read": lambda g, p, r: r == [f"{int(g['clock']['hour_hand_at']) or 12}:{int(g['clock']['minute_hand_at'] * 5):02d}", g["period"]],
    "scale_read_level": lambda g, p, r: r == g["level"] * g["marks_every"],
    "sums_compare": lambda g, p, r: _sums_ck(g, r),
    "take_away_model": lambda g, p, r: isinstance(r, dict) and r.get("wholes", 1) == 1 and _amt([r["shaded"], r["parts"]]) == g["whole"] - sum(_amt(x) for x in g["parts"]),
    "left_after_groups": lambda g, p, r: _num_val(r) == g["start"] - g["k"] * _amt(g["x"]),
    "groups_of_groups_total": lambda g, p, r: _num_val(r) == g["a"] * g["b"] * _amt(g["x"]),
    "measure_difference": lambda g, p, r: r == (_qv(g["a"]) - _qv(g["b"])) / min(_SIZE[g["a"][2]], _SIZE[g["b"][2]]),
    "measure_between": lambda g, p, r: isinstance(r, int) and min(_qv(g["a"]), _qv(g["b"])) < r * _SIZE[g["unit"]] < max(_qv(g["a"]), _qv(g["b"])),
    "nearest_among": lambda g, p, r: r == _nearest(g),
    "count_multiples_upto": lambda g, p, r: r == g["n"] // g["k"],
    "digit_place_among": lambda g, p, r: r in g["ns"] and len(str(r)) > PLACE_IX(g["place"]) and str(r)[::-1][PLACE_IX(g["place"])] == str(g["g"]),
    "primes_among": lambda g, p, r: _kept(r, [x for x in g["xs"] if _nfac(x) == 2]),
    "non_multiple_of": lambda g, p, r: isinstance(r, int) and r > 0 and r % g["k"] != 0,
    "whole_between": lambda g, p, r: isinstance(r, int) and g["a"] < r < g["b"],
    "more_by": lambda g, p, r: r == g["n"] + g["d"],
    "from_unit_counts": lambda g, p, r: r == sum(u * c for u, c in g["counts"]),
    "kth_multiple_base": lambda g, p, r: r * g["k"] == g["v"],
    "kth_multiple": lambda g, p, r: r == g["k"] * g["b"],
    "multiple_index": lambda g, p, r: r * g["b"] == g["v"],
    "missing_divisor": lambda g, p, r: isinstance(r, int) and r * g["q"] == g["a"],
    "times_as_many_more_than": lambda g, p, r: r == (g["k"] - 1) * g["a"],
    "block_values": lambda g, p, r: r == [g["cube"] * 10, g["cube"] * 100, g["cube"] * 1000],
    "sum_then_times": lambda g, p, r: r == g["k"] * (g["a"] + g["b"]),
    "weighted_total": lambda g, p, r: r == sum(v * c for v, c in g["table"]),
    "equal_parts_with_rest": lambda g, p, r: r * g["k"] + g["rest"] == g["total"],
    "comparison_to_equation": lambda g, p, r: r in (f"{g['k']} × {g['b']} = {g['a']}", f"{g['b']} × {g['k']} = {g['a']}", f"{g['a']} = {g['k']} × {g['b']}", f"{g['a']} = {g['b']} × {g['k']}"),
    "clued_number_compare": lambda g, p, r: r == _rel(g["lo"], g["m"]) == _rel(g["hi"], g["m"]),
    "lists_of_multiples": lambda g, p, r: _kept(r, [L for L in g["lists"] if all(x % g["k"] == 0 for x in L)]),
    "first_differing_place": lambda g, p, r: r == ["hundredths", "tenths", "ones", "tens", "hundreds", "thousands"][
        next(k for k in range(6) if round(_dv(g["a"]) * 100) // 10 ** k % 10 != round(_dv(g["b"]) * 100) // 10 ** k % 10 and
             all(round(_dv(g["a"]) * 100) // 10 ** j % 10 == round(_dv(g["b"]) * 100) // 10 ** j % 10 for j in range(k + 1, 6)))],
    "missing_digits_fill": lambda g, p, r: _fill_ok(g, r),
    "equations_for_groups_among": lambda g, p, r: _kept(r, [e for e in g["equations"] if _eq_true(e, "n", _amt(g["k"] * g["x"]))]),
    "comparison_sets_true": lambda g, p, r: _kept(r, [st for st in g["sets"] if all(_rel(_dv(a), _dv(b)) == s for a, s, b in st)]),
    "pair_meeting": lambda g, p, r: _pair_cond(g, r),
    "rule_pattern_terms": lambda g, p, r: _lst(r) == _rule_terms(g),
    "rule_pattern_term": lambda g, p, r: r == (lambda x: [x := _apply(x, g["rule"]) for _ in range(g["n"] - 1)][-1])(g["start"]),
    "pattern_rule_from_terms": lambda g, p, r: isinstance(r, str) and _re_ok(r) and all(_apply(a, r) == b for a, b in zip(g["terms"], g["terms"][1:])),
    "rule_meeting_condition": lambda g, p, r: _rule_ok(g, r),
    "repeat_pattern_meet": lambda g, p, r: r == _meet(g),
})


def PLACE_IX(name):
    return ["ones", "tens", "hundreds", "thousands", "ten-thousands", "hundred-thousands"].index(name)


def _round_cards_ok(g, r):
    if not isinstance(r, int) or r <= 0:
        return False
    s = [int(c) for c in str(r)]
    n = g.get("places") or len(g["cards"])
    if len(s) != n or any(s.count(d) > g["cards"].count(d) for d in s):
        return False
    if (r + g["unit"] // 2) // g["unit"] * g["unit"] != g["target"]:
        return False
    if g["want"] == "any":
        return True
    import itertools
    alln = [int("".join(map(str, q))) for q in itertools.permutations(g["cards"], n) if q[0]]
    ok = [x for x in alln if (x + g["unit"] // 2) // g["unit"] * g["unit"] == g["target"]]
    return r == (max(ok) if g["want"] == "greatest" else min(ok))


CHECKERS["digits_number_rounding"] = lambda g, p, r: _round_cards_ok(g, r)


def _puzzle_ok(g, r):
    """Every relation holds when the names take the answer's amounts, each known amount is one of them, and the
    greatest and least are the greatest and least of them."""
    from fractions import Fraction
    if not isinstance(r, list) or len(r) != len(g["names"]) or not all(isinstance(x, int) and x > 0 for x in r):
        return False
    val = dict(zip(g["names"], map(Fraction, r)))
    if len(set(r)) != len(r):
        return False
    val.update({k: _qv(v) / _SIZE[g["unit"]] for k, v in g["among"].items()})
    if any(val[k] not in r for k in g["among"]):
        return False
    val["max"], val["min"] = Fraction(max(r)), Fraction(min(r))
    for rel in g["relations"]:
        side = [val[x] if isinstance(x, str) and x in val else x for x in rel]
        if "×" in rel:
            ok = side[0] == side[2] * side[4]
        elif ">" in rel:
            ok = all(side[i] > side[i + 2] for i in range(0, len(rel) - 2, 2))
        else:
            ok = side[0] == side[2]
        if not ok:
            return False
    return True


def _cards_between_ok(g, r):
    if not isinstance(r, list) and isinstance(r, int):
        r = [r]
    places = len(str(g["lo"]))
    ok = lambda n: isinstance(n, int) and len(str(n)) == places and g["lo"] < n < g["hi"] and all(str(n).count(c) <= [str(d) for d in g["digits"]].count(c) for c in str(n))
    import itertools
    allv = sorted({int("".join(map(str, q))) for q in itertools.permutations(g["digits"], places) if q[0] and g["lo"] < int("".join(map(str, q))) < g["hi"]})
    if g["k"] is None:
        return r == allv
    return len(r) == g["k"] and len(set(r)) == len(r) and all(ok(n) for n in r)


CHECKERS.update({"clue_puzzle": lambda g, p, r: _puzzle_ok(g, r), "make_numbers_between": lambda g, p, r: _cards_between_ok(g, r)})
