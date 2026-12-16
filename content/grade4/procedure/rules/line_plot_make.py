"""Grade 4: line_plot_make's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A measurement is a whole number, a fraction "5/8" or a mixed number "6
1/4", as the problems' givens write it. A number line is a record {"from", "to", "every"}: where it starts and ends
and the distance between its marks; a line plot is that record with "marks": a record from each value that has a
mark above it, written in the line's unit ("6 2/8"), to how many marks stand above it.
"""
import math as _math
from fractions import Fraction as _F


def _val(v):
    """An exact number from a value as the problems write it: 12, "1,000", "4.50", "3/4" or "1 1/3"."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, (int, _F)):
        return _F(v)
    if isinstance(v, float):
        return _F(str(v))
    if isinstance(v, str):
        s = v.strip().replace(",", "")
        if " " in s:
            w, f = s.split(" ")
            return int(w) + _F(f)
        return _F(s)
    raise ValueError(v)


def _out(q):
    """An exact number as the problems write it: a whole number, else a fraction "n/d"."""
    q = _F(q)
    return int(q) if q.denominator == 1 else f"{q.numerator}/{q.denominator}"


def _num_same(v):
    return str(_val(v))


def _ends(data):
    vs = [_val(x) for x in data]
    return [_math.floor(min(vs)), _math.ceil(max(vs))]


def _denominator(x):
    """The denominator a measurement is written with (1 for a whole number)."""
    s = str(x).replace(",", "").strip()
    return int(s.rsplit("/", 1)[1]) if "/" in s else 1


def _unit(data):
    d = 1
    for x in data:
        d = d * _denominator(x) // _math.gcd(d, _denominator(x))
    return _out(_F(1, d))


def _line(ends, unit):
    a, b = ends
    if _val(a) >= _val(b) or _val(unit) <= 0:
        raise ValueError("not a line's ends and a unit")
    return {"from": a, "to": b, "every": unit}


def _written(q, unit):
    """A value written with the line's denominator: "6 2/8", "5/8", or a whole number "6"."""
    d = _val(unit).denominator if _val(unit).numerator == 1 else None
    if d is None:
        raise ValueError("the line's marks are not a unit fraction apart")
    w = q.numerator // q.denominator
    n = (q - w) * d
    if n.denominator != 1:
        raise ValueError(f"{q} is not on a mark")
    if n == 0:
        return str(w)
    return f"{int(n)}/{d}" if w == 0 else f"{w} {int(n)}/{d}"


def _plot(line, data):
    lo, hi = _val(line["from"]), _val(line["to"])
    marks = {}
    for x in data:
        q = _val(x)
        if not lo <= q <= hi:
            raise ValueError(f"{x} is off the line")
        k = _written(q, line["every"])
        marks[k] = marks.get(k, 0) + 1
    return {**line, "marks": marks}


def _line_same(v):
    out = {"from": str(_val(v["from"])), "to": str(_val(v["to"])), "every": str(_val(v["every"]))}
    if "marks" in v:
        tally = {}
        for k, c in v["marks"].items():
            tally[str(_val(k))] = tally.get(str(_val(k)), 0) + c
        out["marks"] = sorted(tally.items())
    return out


RULES = {
    "line_plot_make": {
        "result": {
            "words": "a number line from the whole number at or below the least measurement to the whole number at or "
                     "above the greatest, marked every unit fraction with the least common denominator of the "
                     "measurements, with one mark above a value for each measurement equal to it",
            "run": lambda data: _plot(_line(_ends(data), _unit(data)), data),
            "same": _line_same,
        },
        "ends": {
            "words": "where the line starts and ends: the whole number at or below the least measurement and the "
                     "whole number at or above the greatest",
            "run": _ends,
        },
        "unit": {
            "words": "the smallest unit the measurements are written in: one over the least common multiple of their "
                     "denominators",
            "run": _unit,
            "same": _num_same,
        },
        "line": {
            "words": "the number line from its start to its end, marked every unit",
            "run": _line,
            "same": _line_same,
        },
        "plot": {
            "words": "the number line with one mark above a value for each measurement equal to it (each measurement "
                     "renamed with the line's denominator)",
            "run": _plot,
            "same": _line_same,
        },
    },
}
