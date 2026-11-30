"""Theory review 2 of note 106 (round 1, reader D): reproduces the figures the review cites.

Run from the repository root: python3 docs/reviews/theory/106-real-box-certificates-review-2-check.py
It reads the stored record, declarations and code only, and writes nothing.

1. The families check.py --stage translate reports as outstanding (note 106's 29).
2. The shape-dimension histogram by note 106's rule (Inputs, §2's "18 of the 29").
3. Each of the 29 families' one cell (construct.cells_from_cuts with no cuts): its representative,
   the least corner, run through tools/sweep.run (pass, left out by the box, or a failure).
4. §5's interval replay, reproduced: the family's solver, step checks, figure findings, checker and
   places with each real parameter an outward-rounded interval over a cell, at several widths.

The interval part replays one family's solver, step checks, figure findings, checker and places (tools/sweep.run) with each
real parameter an outward-rounded interval over a cell. Every value also carries its float value at the
cell's centre (x). A comparison the interval decides returns that answer; one it does not decide is counted
by its call site and follows the float run's answer, so the replay takes the float run's path and counts
every comparison on it that the cell leaves undecided.
"""
import collections, copy, math, sys, types, traceback, pathlib

up = lambda v: math.nextafter(v, math.inf)
dn = lambda v: math.nextafter(v, -math.inf)
UNDEC = collections.Counter()


def site():
    for fr in reversed(traceback.extract_stack()[:-2]):
        if fr.filename != __file__:
            return f"{pathlib.Path(fr.filename).name}:{fr.lineno}: {fr.line}"
    return "?"


def mk(lo, hi, x):
    return I(lo, hi, x)


class I:
    __slots__ = ("lo", "hi", "x")

    def __init__(self, lo, hi=None, x=None):
        self.lo = float(lo); self.hi = float(lo if hi is None else hi)
        self.x = (self.lo + self.hi) / 2 if x is None else float(x)

    def __repr__(self): return f"I[{self.lo:.6g},{self.hi:.6g}]"
    def __format__(self, spec): return format(self.x, spec)
    def __float__(self): return self.x
    def __hash__(self): return hash(self.x)

    def __add__(a, b): b = cv(b); return mk(dn(a.lo + b.lo), up(a.hi + b.hi), a.x + b.x)
    __radd__ = __add__
    def __neg__(a): return mk(-a.hi, -a.lo, -a.x)
    def __pos__(a): return a
    def __sub__(a, b): b = cv(b); return mk(dn(a.lo - b.hi), up(a.hi - b.lo), a.x - b.x)
    def __rsub__(a, b): return cv(b) - a
    def __mul__(a, b):
        b = cv(b); ps = [a.lo * b.lo, a.lo * b.hi, a.hi * b.lo, a.hi * b.hi]
        return mk(dn(min(ps)), up(max(ps)), a.x * b.x)
    __rmul__ = __mul__
    def __truediv__(a, b):
        b = cv(b)
        if b.lo <= 0 <= b.hi:
            UNDEC["/ by an interval holding 0 | " + site()] += 1
            return mk(-math.inf, math.inf, a.x / b.x)
        ps = [a.lo / b.lo, a.lo / b.hi, a.hi / b.lo, a.hi / b.hi]
        return mk(dn(min(ps)), up(max(ps)), a.x / b.x)
    def __rtruediv__(a, b): return cv(b) / a
    def __pow__(a, n):
        if n == 2:
            lo = 0.0 if a.lo <= 0 <= a.hi else dn(min(a.lo * a.lo, a.hi * a.hi))
            return mk(max(lo, 0.0), up(max(a.lo * a.lo, a.hi * a.hi)), a.x * a.x)
        if n == 0.5:
            return sqrt(a)
        if isinstance(n, int) and n > 0:
            r = I(1.0)
            for _ in range(n): r = r * a
            return r
        raise TypeError(f"pow {n}")
    def __abs__(a):
        if a.lo >= 0: return a
        if a.hi <= 0: return -a
        return mk(0.0, max(-a.lo, a.hi), abs(a.x))
    def __round__(a, n=None):
        if n is None:
            return cmpres(round(a.lo) == round(a.hi), round(a.x), "round")
        return mk(dn(round(a.lo, n)), up(round(a.hi, n)), round(a.x, n))
    def __int__(a):
        return cmpres(int(a.lo) == int(a.hi), int(a.x), "int")

    def _cmp(a, b, op):
        b = cv(b); d = a - b
        t, f = {"<": (d.hi < 0, d.lo >= 0), "<=": (d.hi <= 0, d.lo > 0),
                ">": (d.lo > 0, d.hi <= 0), ">=": (d.lo >= 0, d.hi < 0)}[op]
        if t: return True
        if f: return False
        UNDEC[f"{op} | " + site()] += 1
        return {"<": a.x < b.x, "<=": a.x <= b.x, ">": a.x > b.x, ">=": a.x >= b.x}[op]
    __lt__ = lambda a, b: a._cmp(b, "<")
    __le__ = lambda a, b: a._cmp(b, "<=")
    __gt__ = lambda a, b: a._cmp(b, ">")
    __ge__ = lambda a, b: a._cmp(b, ">=")
    def __eq__(a, b):
        if not isinstance(b, (int, float, I)) or isinstance(b, bool): return False
        b = cv(b)
        if a.lo == a.hi == b.lo == b.hi: return True
        if a.hi < b.lo or b.hi < a.lo: return False
        UNDEC["== | " + site()] += 1
        return a.x == b.x
    def __ne__(a, b): return not a.__eq__(b)
    def __bool__(a): return a != 0


def cmpres(ok, val, what):
    if not ok:
        UNDEC[f"{what} | " + site()] += 1
    return val


def cv(v):
    return v if isinstance(v, I) else I(v)


def mono(f, a):
    a = cv(a); p, q = f(a.lo), f(a.hi)
    return mk(dn(min(p, q)), up(max(p, q)), f(a.x))


def sqrt(a):
    a = cv(a)
    return mk(dn(math.sqrt(a.lo)) if a.lo > 0 else 0.0, up(math.sqrt(max(a.hi, 0.0))), math.sqrt(max(a.x, 0.0)))


def _sincos(f, a, ext0):
    a = cv(a)
    if a.hi - a.lo >= 2 * math.pi:
        return mk(-1.0, 1.0, f(a.x))
    vals = [f(a.lo), f(a.hi)]
    for k in range(math.ceil((a.lo - ext0) / math.pi), math.floor((a.hi - ext0) / math.pi) + 1):
        vals.append(f(ext0 + k * math.pi))
    return mk(max(-1.0, dn(min(vals))), min(1.0, up(max(vals))), f(a.x))


def sin(a): return _sincos(math.sin, a, math.pi / 2)
def cos(a): return _sincos(math.cos, a, 0.0)


def atan2(y, x):
    y, x = cv(y), cv(x)
    if x.lo <= 0 and y.lo <= 0 <= y.hi:
        UNDEC["atan2 across its branch cut | " + site()] += 1
        return mk(-math.pi, math.pi, math.atan2(y.x, x.x))
    vs = [math.atan2(a, b) for a in (y.lo, y.hi) for b in (x.lo, x.hi)]
    return mk(dn(min(vs)), up(max(vs)), math.atan2(y.x, x.x))


def acos(a):
    a = cv(a); lo, hi = max(a.lo, -1.0), min(a.hi, 1.0)
    return mk(dn(math.acos(hi)), up(math.acos(lo)), math.acos(max(-1.0, min(1.0, a.x))))


def asin(a):
    a = cv(a); lo, hi = max(a.lo, -1.0), min(a.hi, 1.0)
    return mk(dn(math.asin(lo)), up(math.asin(hi)), math.asin(max(-1.0, min(1.0, a.x))))


def hypot(*xs): return sqrt(sum((cv(v) ** 2 for v in xs), I(0.0)))
def dist(p, q): return hypot(*[cv(a) - cv(b) for a, b in zip(p, q)])
def degrees(a): return cv(a) * (180 / math.pi)
def radians(a): return cv(a) * (math.pi / 180)
def fabs(a): return abs(cv(a))
def floor(a): a = cv(a); return cmpres(math.floor(a.lo) == math.floor(a.hi), math.floor(a.x), "floor")
def ceil(a): a = cv(a); return cmpres(math.ceil(a.lo) == math.ceil(a.hi), math.ceil(a.x), "ceil")
def atan(a): return mono(math.atan, a)


shim = types.ModuleType("math")
for k in dir(math):
    setattr(shim, k, getattr(math, k))
for k, v in dict(sqrt=sqrt, sin=sin, cos=cos, atan2=atan2, acos=acos, asin=asin, atan=atan, hypot=hypot, dist=dist,
                 degrees=degrees, radians=radians, fabs=fabs, floor=floor, ceil=ceil).items():
    setattr(shim, k, v)


ROOT = pathlib.Path(__file__).resolve().parents[3]
B1 = ROOT / "content/euclid-book1/procedure"


def outstanding():
    import json, subprocess
    out = subprocess.run([sys.executable, str(ROOT / "procedure/check.py"), "content/euclid-book1", "--stage", "translate"],
                         cwd=ROOT, capture_output=True, text=True).stdout
    fams = sorted(l.split("family ")[1].split(" parameter")[0] for l in out.splitlines() if "parameter support is 'outstanding'" in l)
    t = json.loads((B1 / "translation.json").read_text())
    stored = [k for k, v in t["families"].items() if (v or {}).get("support", {}).get("status") == "outstanding"]
    print(f"1. outstanding in the record: {len(stored)}; refused (rule 7(d)): {len(t['refused']['families'])}; "
          f"reported by check.py: {len(fams)}")
    return fams


def shape_dims(fams):
    import json
    d = {f["id"]: f for f in json.loads((B1 / "domain/families.json").read_text())}
    hist, dims = collections.Counter(), {}
    for k in fams:
        ps = d[k]["params"]
        real = [p for p, v in ps.items() if isinstance(v, dict) and v.get("real")]
        turns = [p for p in real if p.endswith("deg") and ps[p]["range"] == [0, 360]]
        coords = [p for p in real if len(p) == 2 and p[1] in "xy" and p[0].isupper()]
        lengths = [p for p in real if p not in turns and p not in coords and not p.endswith("deg")
                   and "_over_" not in p and not (p.startswith("th") and p[2:].isdigit()) and p not in ("u", "v", "shift", "D_offset", "QR")]
        if coords and len(coords) == len(real):
            dim = len(coords) - 4
        elif turns and lengths:
            dim = len(real) - 2            # one turn of the whole figure and one overall length
        elif turns and not lengths and not coords:
            dim = len(real) - 1            # angles only: the turn
        else:
            dim = None                     # not classified by the rule (a point's coordinates with a turn)
        hist[dim] += 1
        dims[k] = dim
    print("2. shape dimension -> families:", dict(sorted(hist.items(), key=lambda kv: (kv[0] is None, kv[0] or 0))),
          "| at most 2:", sum(v for k, v in hist.items() if k is not None and k <= 2))
    print("   by family:", dims)


def representatives(fams):
    import json
    sys.path.insert(0, str(B1 / "tools")); sys.path.insert(0, str(ROOT / "procedure"))
    import construct as C, sweep
    d = {f["id"]: f for f in json.loads((B1 / "domain/families.json").read_text())}
    res = collections.Counter(); fail = []
    for k in fams:
        rep = C.cells_from_cuts(d[k], {})[0]["representative"]
        r = sweep.run(k, rep)
        kind = "pass" if r == "pass" else "left out by the box" if isinstance(r, tuple) else "failure"
        res[kind] += 1
        if kind == "failure":
            fail.append((k, r))
    print("3. one cell's least-corner representative:", dict(res), "| failures:", fail)


def replay(fid, widths, base):
    import importlib
    sys.path.insert(0, str(B1 / "tools")); sys.path.insert(0, str(ROOT / "procedure"))
    import solve, sweep
    from trace import P
    import trace as T
    for mod in (P, solve, T, sweep):
        mod.math = shim
    sweep.json = types.SimpleNamespace(dumps=lambda o, **k: o, loads=copy.deepcopy)
    print(f"4. interval replay of {fid} about {base}")
    for w in widths:
        UNDEC.clear()
        params = {k: (I(v) if w == 0 else I(v, v + w)) for k, v in base.items()}
        try:
            r = sweep.run(fid, params)
        except Exception as e:
            r = f"raised {type(e).__name__}: {str(e)[:120]}"
        by = collections.Counter()
        for k, v in UNDEC.items():
            line = k.split(" | ")[1].split(":")[0:2]
            by[":".join(line)] += v
        print(f"   width {w:g}: {r}; undecided {sum(UNDEC.values())}:", dict(by.most_common()))


if __name__ == "__main__":
    fams = outstanding()
    shape_dims(fams)
    representatives(fams)
    replay("equiangular_is_equilateral", [0, 1e-3, 1e-5, 1e-7, 1e-9, 1e-11], {"side": 0.3, "turn_deg": 20.0})
