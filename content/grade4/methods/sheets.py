"""Each task as what stands on the page at the start, and how its answer is read off the page."""
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(ROOT / "procedure"), str(ROOT / "content/grade4/methods")]
import problems as T  # noqa: E402
from program import UNITS, P  # noqa: E402
from rules import HALF, NUMBERS, PLACES, TALL, TOP, Page  # noqa: E402

# How many rows the numbered boxes have, from ① on, in each strip of the sheet: 42 x 59 squares, A4 with squares of 5 mm. Line plots have their own
# print, which begins with a large box for the drawing
SHEET = 42, 59
BOXES = (8,) * 6 + (4,) + (8,) * 5 + (7, 5) + (6,) * 6 + (5, 5, 4)
PLOT_BOXES = (3,) * 7 + (6,) * 8 + (8,) + (4,) * 7 + (3, 6, 3)

SAME = dict(add="add", subtract="sub", multiply="mult", area="area", divide="div", fitsin="div", tomixed="tomixed", compare="compare", multiple="multiple",
            gcd="gcd", lcm="lcm", perimeter="perimeter", sidefromperimeter="sidefromperimeter", todecimal="todecimal", fromdecimal="fromdecimal",
            toimproper="toimproper", timesfraction="timesfraction", smallerparts="smallerparts", comparefractions="comparefractions", lowest="lowest",
            factors="factors", prime="prime", pattern="pattern", repeating="repeating", tosmaller="tosmaller", tolarger="tolarger", joinunits="joinunits",
            protractor="protractor", turnangle="turnangle", anglekind="anglekind", trianglebyangles="trianglebyangles", trianglebysides="trianglebysides",
            foursides="foursides", symmetric="symmetric", mirror="mirror", buildplot="buildplot", plotrange="plotrange", plottotal="plottotal",
            sumof="sumof", timesof="timesof", missing="gap", expanded="expanded", worth="worth", round="round", value="value", unknown="find",
            addfractions="addfractions", subtractfractions="subtractfractions", addmixed="addmixed", subtractmixed="subtractmixed", missingangle="missingangle")
SPELLED = {"week": "wk", "year": "yr", "month": "mo", "c": "cup"}


def halves(a, b, width=HALF):
    return str(a).rjust(width, "_") + str(b).rjust(width, "_")


def marks(ticks, counts, top=9):
    """A line plot, as it is drawn"""
    b = len(ticks)
    rows = {"T": ticks}
    for j in range(1, top + 1):
        rows[f"H{j}"] = {**{c: "_" for c in range(PLACES)}, **{b - 1 - i: "×" for i, n in enumerate(counts) if int(n) >= j}}
    return rows


def around(x):
    """What a side of an angle points at: (the number there, nothing, |), or the two numbers around a mark without a number"""
    return (str(x), "", "|") if x % 10 == 0 else (str(x - 5), str(x + 5), ".")


def start(task, ask, both_rows=True):
    """(what it is, {row: what stands in it}) for a statement as problems.py writes it"""
    word, *g = ask
    op = SAME[task]
    rows = list(P.ops[op]["args"])
    if task in ("add", "compare") and "." in g[0]:
        op += "point"
    if task in ("worth", "round"):
        a, b = g[0].split("^")
        g = [a + b, {c: "^" if c == len(b) else "_" for c in range(PLACES)}]
    if task == "missing":
        g = [g[0], g[1]]
    if task in ("addfractions", "subtractfractions"):
        g = [halves(g[0], g[2]), halves(g[1], g[3])]
    if task in ("gcd", "lcm", "lowest"):
        g = [halves(*g)]
    if task in ("addmixed", "subtractmixed"):
        g = [halves(g[0], g[2]), halves(g[1], g[3]), g[4]]
    if task in ("tosmaller", "tolarger", "joinunits"):
        g = [*g[:-2], halves(*(SPELLED.get(u, u) for u in g[-2:]))]
    if task == "missingangle":
        g[0] = g[0][0]
    if task in ("symmetric", "mirror"):
        g = [f"_{r.rjust(4, '_')}:{r[::-1].ljust(4, '_')}" if task == "x" else r for r in g]
        g = [dict(zip(range(8, 3, -1), (r.split(":")[0].rjust(4, "_") + ":"))) | (dict(zip(range(3, -1, -1), r.split(":")[1].ljust(4, "_"))) if ":" in r else {}) for r in g]
        g = [{**r, 9: "_"} for r in g]
    if task == "value":
        g = [g[0] + "_"]
    if task in ("plotrange", "plottotal"):
        return op, {**marks(*g[:2]), **({"B": g[2]} if task == "plottotal" else {})}
    if task == "protractor":
        x, y = (int(a) for a in g)
        (a, b, m), (c, d, n) = around(x), around(y)
        out = {"O1": halves(a, c), "O2": halves(b, d), "M": {HALF: m, 0: n}}
        if both_rows:
            (a, b, _), (c, d, _) = around(180 - x), around(180 - y)
            out |= {"I1": halves(b or a, d or c), "I2": halves(a if b else "", c if d else "")}
        return op, out
    return op, dict(zip(rows, g, strict=True))


def reader(op, task, given):
    """out: the answer that stands on the page, or None"""
    rows, tall = P.ops[op]["rows"], P.ops[op]["tall"]

    def number(f, row, lo=0, hi=TOP):
        out = ""
        for c in range(lo, hi + 1):
            s = f.get((0, rows[row], c))
            if s is None:
                return None
            if s == "_":
                return out or None
            out = s + out
        return out

    def all_of(xs):
        xs = tuple(xs)
        return None if None in xs else xs

    def out(f):
        get = lambda row, c: f.get((0, rows[row], c))
        if op == "factors":
            pairs = []
            for c in range(8, -1, -1):
                k = get("K", c)
                if c < 8 and get("C", c) == ">":
                    return (",".join(pairs),)
                if k is None or (c < 8 and get("M", c) is None):
                    return None
                if c == 8 or get("M", c) == "y":
                    if get("T", c) is None or get("O", c) is None:
                        return None
                    pairs.append(f"{k}*{(get('T', c) + get('O', c)).strip('_').lstrip('0')}")
            return (",".join(pairs),)
        if op == "expanded":
            n = given["X"]
            parts = [None if d == "0" else number(f, f"P{len(n) - 1 - i}", 0, len(n) - 1 - i) for i, d in enumerate(n)]
            if any((p is None or len(p) != len(n) - i) for i, (p, d) in enumerate(zip(parts, n)) if d != "0"):
                return None
            return ("+".join(p for p in parts if p),)
        if op == "mirror":
            new = all_of("".join(get(x, c) or "?" for c in range(3, -1, -1)).strip("_") for x in "ABCD")
            return None if any("?" in x for x in new) else new
        if op == "buildplot":
            b = len(given["T"])
            n = [get("N", c) for c in range(b)]
            if None in n or any(get(f"H{j}", c) != "×" for c in range(b) for j in range(1, int(n[c]) + 1)):
                return None
            return ("".join(str(sum(get(f"H{j}", c) == "×" for j in range(1, 10))) for c in range(b - 1, -1, -1)),)
        if op in ("sumof",):
            return None if get("Z", 1) is None or get("Z", 0) is None else (number(f, "Z", 0, 1),)
        if op in ("gap", "compare", "comparepoint", "multiple", "prime", "comparefractions", "repeating", "anglekind", "trianglebyangles", "trianglebysides", "foursides", "symmetric"):
            return all_of([get(P.ops[op]["out"][0], 0)])
        if op == "plotrange":
            return all_of([get("Z", 0)])
        if op in ("lowest", "addfractions", "subtractfractions"):
            row = P.ops[op]["out"][0]
            return all_of([number(f, row, HALF, TOP), number(f, row, 0, HALF - 1)])
        outs = [r for r in P.ops[op]["out"] if not (op == "pattern" and r == "M")]
        if op in ("tosmaller", "joinunits"):
            outs = ["Z"]
        if op == "todecimal":
            whole = [get("Z", c) for c in range(PLACES - 2)]
            if None in whole or "." not in whole:
                return None
        return all_of(number(f, r) for r in outs)
    return out


def right(task, ask):
    if task == "protractor":
        return (str(abs(int(ask[1]) - int(ask[2]))),)
    got = T.right(ask)
    if task == "foursides":
        return (str(["other", "trapezoid", "parallelogram", "rectangle", "rhombus", "square"].index(got[0])),)
    if task == "trianglebysides":
        return (str(["", "scalene", "isosceles", "equilateral"].index(got[0])),)
    return got


def asks(i, many):
    """Problems of kind i. On a protractor only every fifth degree has a mark."""
    task = T.KINDS[i][0]
    if task == "protractor":
        r = random.Random(i)
        for _ in range(many):
            x, y = r.randrange(0, 181, 5), r.randrange(0, 181, 5)
            yield ("protractor", str(x), str(y))
        return
    yield from T.draw(i, many)


def problems(many):
    """Every problem with one-digit facts, the rare ones, and many of each other kind"""
    return [*T.digits(), *((t, T.ask_of(t, g)) for t, g in T.RARE), *((T.KINDS[i][0], a) for i in range(len(T.KINDS)) for a in asks(i, many))]


def solve(task, ask, rng=None, boxes=None, both_rows=True):
    op, rows = start(task, ask, both_rows)
    page = Page(P, op, rows, boxes=(0, *(boxes or PLOT_BOXES)) if P.ops[op]["tall"] else boxes or BOXES, rng=rng)
    return page, page.run(reader(op, task, rows))


# ---- written out for the interpreter ----------------------------------------------------------------------------------------

def given():
    """Which symbols a problem may have in each row"""
    number, sign = set("0123456789_"), set
    special = dict(addpoint=dict.fromkeys("XY", number | {"."}), comparepoint=dict.fromkeys("XY", number | {"."}), fromdecimal=dict(X=number | {"."}),
                   worth=dict(M=sign("^_")), round=dict(M=sign("^_")), repeating=dict(P=sign("abcox_")), find=dict(A=number | {"?"}, B=number | {"?"}, S=sign("+-*/_")),
                   missingangle=dict(T=sign("rsf_")), foursides=dict(P=sign("-xX_"), T=sign("-xX_"), C=sign("-x_")), symmetric=dict.fromkeys("ABCD", sign("ox_:")),
                   mirror=dict.fromkeys("ABCD", sign("ox_:")), protractor=dict(M=sign("|.")), value=dict(E=number | sign("+-*/()")),
                   **{op: dict(U=sign("".join(UNITS) + "_")) for op in ("tosmaller", "tolarger", "joinunits")},
                   **{op: {f"H{j}": sign("×_") for j in range(1, 10)} for op in ("plotrange", "plottotal")})
    tasks = {*SAME.values(), "addpoint", "comparepoint"}
    return {op: {row: special.get(op, {}).get(row, number) for row in [*P.ops[op]["args"], *special.get(op, {})]} for op in tasks}


def speller():
    from spell import Speller
    large = max(info["size"] for info in P.ops.values() if info["tall"])
    return Speller(P, {False: dict(zip(NUMBERS, BOXES)), True: {TALL: large, **dict(zip(NUMBERS, PLOT_BOXES))}}, given(), SHEET)


def main(path):
    from spell import write_out
    Path(path).write_text(write_out(speller(), *SHEET), encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1])
