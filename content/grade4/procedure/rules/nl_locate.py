"""Grade 4: nl_locate's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A number line is {"from", "to", "parts": cut into that many equal
parts (marked only at its ends where no parts are named)} or {"ticks": how many marks, "labels": {mark's place, counted from 0: what is written there}}. A number is a
whole number, a decimal "3.46", a fraction "25/3", a mixed number "8 1/3", an amount with its unit ("2,415 m",
"2 kg 900 g") or a record of place-value counts ({"1": 1, "0.1": 2}). The marks are the list of the numbers at the
line's marks, in order. The point where a number falls is written as that number: a point on a number line is
named by the number at it.
"""
import re
from fractions import Fraction as _F

# Each unit as (what it measures, how many of that measure's base unit it is).
_UNITS = {"mg": ("mass", _F(1, 1000)), "g": ("mass", 1), "kg": ("mass", 1000),
          "mm": ("length", _F(1, 1000)), "cm": ("length", _F(1, 100)), "m": ("length", 1), "km": ("length", 1000),
          "ml": ("capacity", 1), "l": ("capacity", 1000)}


def _plain(s):
    s = s.strip().replace(",", "")
    m = re.fullmatch(r"(\d+)\s+(\d+)/(\d+)", s)
    if m:
        return int(m[1]) + _F(int(m[2]), int(m[3]))
    if re.fullmatch(r"\d+/\d+|\d+(\.\d+)?|\.\d+", s):
        return _F(s)
    raise ValueError(s)


def _val(v):
    """A number as (what it measures, or "" for a plain number; its exact size in that measure's base unit)."""
    if isinstance(v, bool):
        raise ValueError(v)
    if isinstance(v, int):
        return "", _F(v)
    if isinstance(v, dict):
        return "", sum((_F(u) * c for u, c in v.items()), _F(0))
    s = str(v).strip()
    parts = re.findall(r"(\d[\d,]*(?:\.\d+)?(?:\s+\d+/\d+)?|\d+/\d+)\s*([A-Za-z]+)", s)
    if parts and not re.sub(r"(\d[\d,]*(?:\.\d+)?(?:\s+\d+/\d+)?|\d+/\d+)\s*([A-Za-z]+)", "", s).strip():
        kinds = {_UNITS[u.lower()][0] for _, u in parts}
        if len(kinds) != 1:
            raise ValueError(v)
        return kinds.pop(), sum((_plain(n) * _UNITS[u.lower()][1] for n, u in parts), _F(0))
    return "", _plain(s)


def _same_num(v):
    k, q = _val(v)
    return [k, str(q)]


def _write(q, unit=None):
    """An exact number written the way the problems write numbers: a whole number, else a decimal where it has one,
    else a fraction or mixed number; with the unit after it where there is one."""
    if q.denominator == 1:
        s = f"{q.numerator:,}" if unit else q.numerator
    else:
        d = q.denominator
        while d % 2 == 0:
            d //= 2
        while d % 5 == 0:
            d //= 5
        if d == 1:
            s = format(float(q), "f").rstrip("0")
        else:
            w, r = divmod(q, 1)
            s = f"{int(w)} {r.numerator}/{r.denominator}" if w else f"{r.numerator}/{r.denominator}"
    return f"{s} {unit}" if unit else s


def _marks(line):
    """The numbers at the line's marks, in order, written in the line's own unit where it has one."""
    unit = None
    if "from" in line:  # a line with no parts named is marked only at its ends
        a, b, n = _val(line["from"])[1], _val(line["to"])[1], line.get("parts", 1)
        start, step, count = a, (b - a) / n, n + 1
    else:
        labelled = sorted((int(i), t) for i, t in line["labels"].items())
        units = {m.group(1) for _, t in labelled for m in [re.search(r"([A-Za-z]+)\s*$", str(t))] if m}
        if len(units) > 1:
            raise ValueError(line)
        unit = units.pop() if units else None
        f = _UNITS[unit.lower()][1] if unit else 1
        (i0, t0), (i1, t1) = labelled[0], labelled[-1]
        v0, v1 = _val(t0)[1] / f, _val(t1)[1] / f
        step = (v1 - v0) / (i1 - i0)
        start, count = v0 - i0 * step, line["ticks"]
    return [_write(start + i * step, unit) for i in range(count)]


def _mark_values(marks=None, line=None):
    return [_val(m) for m in (marks if marks is not None else _marks(line))]


def _point(x, marks=None, line=None, half=None):
    """The point where x falls: x itself, which must lie on the line, between its first and last marks; where
    half, x's fraction part against one half ("<", "=" or ">"), has been worked out, x must be on that side of the
    half-way point between the wholes it lies between."""
    kind, q = _val(x)
    ms = _mark_values(marks, line)
    if any(k != kind for k, _ in ms) or not ms[0][1] <= q <= ms[-1][1]:
        raise ValueError((x, marks, line))
    if half is not None:
        frac = q - (q.numerator // q.denominator)
        if half != {-1: "<", 0: "=", 1: ">"}[(frac > _F(1, 2)) - (frac < _F(1, 2))]:
            raise ValueError((x, half))
    return x


def _mark_below(x, marks):
    """The last mark that is not past x."""
    q = _val(x)
    below = [m for m in marks if _val(m)[0] == q[0] and _val(m)[1] <= q[1]]
    if not below:
        raise ValueError((x, marks))
    return below[-1]


def _units(x):
    """A decimal as the count of each of its place-value units, largest first, nonzero places only."""
    whole, _, frac = str(x).replace(",", "").partition(".")
    out = {}
    for i, d in enumerate(whole):
        if d != "0":
            out[str(10 ** (len(whole) - 1 - i))] = int(d)
    for i, d in enumerate(frac):
        if d != "0":
            out["0." + "0" * i + "1"] = int(d)
    return out


def _past(mark, rest):
    k, a = _val(mark)
    j, b = _val(rest)
    if k != j:
        raise ValueError((mark, rest))
    return _write(a + b)


RULES = {
    "nl_locate": {
        "result": {
            "words": "the point on the line where the number falls, named by the number at it (in any form equal "
                     "to it, in any unit of the line's measure)",
            "run": lambda x, line: _point(x, line=line),
            "same": _same_num,
        },
        "marks": {
            "words": "the numbers at the line's marks, in order: from the first mark, one part's size more at each "
                     "mark, a part's size being the distance between two labelled marks over the number of parts "
                     "between them (or the line's length over its number of parts)",
            "run": _marks,
            "same": lambda v: [_same_num(m) for m in v],
        },
        "point": {
            "words": "the point where the number falls among the marks: the number's own place, after the last mark "
                     "not past it and before the next (and, where its fraction part has been compared with one half, "
                     "before, at or after half-way between the wholes it lies between, as that comparison gives)",
            "run": _point,
            "same": _same_num,
        },
        "mark_below": {
            "words": "the last mark that is not past the number",
            "run": _mark_below,
            "same": _same_num,
        },
        "past": {
            "words": "the point that is the rest of the number past a mark: the mark's number and the rest added",
            "run": _past,
            "same": _same_num,
        },
        "units": {
            "words": "the decimal as how many of each place-value unit it has: each nonzero digit, keyed by its "
                     "place's value",
            "run": _units,
        },
    },
}
