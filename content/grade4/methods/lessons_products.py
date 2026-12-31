"""Problems about dividing and multiplying, and what is built on them. Made as lessons.py says. Where a step uses a skill
the player has, the walk says why it is taken and leaves the doing to them."""
from lessons import PROGRAM, digits, number, problem, slots, step, steps, work
from lessons_digits import digit, name_of, undone


# ---- dividing by one digit ----------------------------------------------------------------------------------------------------

def one_step(*pairs):
    rows, got = [], []
    for n, d in pairs:
        q, left = divmod(n, d)
        rows += [("times", q, f"How many {d}s fit in {n}? {q}, because {q} times {d} is {q * d}, and one more {d} is past {n}."), ("left", left, f"From {q * d} up to {n} is {left}, less than another {d}.")]
        got += [q, left]
    return work([f"{n}÷{d}=▢▢ left ▢▢" for n, d in pairs], "How many times does it fit, and how much is left?", "|".join(map(str, got)), rows, "What is left is always less than what you divide by.")


def wrong_one_step(*pairs):
    def j(f): return "|".join("|".join(map(str, f(n, d))) for n, d in pairs)
    return {"one too few": j(lambda n, d: (n // d - 1, n % d + d)), "one too many": j(lambda n, d: (n // d + 1, d - n % d)), "the last digit": j(lambda n, d: (n // d, n % 10)), "swapped": j(lambda n, d: (n % d, n // d)), "nothing left": j(lambda n, d: (n // d, 0))}


def to_share(r):
    out = []
    for _ in range(2):
        d = r.randint(3, 9)
        q, left = r.randint(3, 9), r.randint(1, d - 1)
        out.append((q * d + left, d))
    return out if out[0][1] != out[1][1] else None


def divide_steps(n, d):
    """The program's places, from the left: what is brought down, how often d fits, and what is left."""
    t = [s for k, s in steps(PROGRAM, ("divide", ("X", "D", "Q", "R")), digits(X=n, D=d)) if k == "bring"]
    q, left, out, lead = str(n // d), 0, [], ""
    for s in t:
        i = s.args[5]
        x, had = digit(n, i), left
        have = 10 * had + x
        f, left = divmod(have, d)
        what = f"{had} left and the {x} make {have}. " if had else f"The {name_of(i)}s: {have}. "
        if i >= len(q):
            lead = f"{d} doesn't fit in {have}, so begin with two digits. "
            continue
        fits_ = (f"{d} fits {f} time{'' if f == 1 else 's'}, {f * d}, and leaves {left}." if f else f"{d} doesn't fit, so write 0 to keep the place, and {left} is left.")
        out.append(step((lead or what) + (f"In {have}, " if lead else "") + fits_, (f"q{i}", f), (f"l{i}", left), look=[f"a{i}", *([f"l{i + 1}"] if had and not lead else [f"a{i + 1}"] if lead else [])], col=i))
        lead = ""
    return out, left


def long_walk(n, d, end):
    walk, left = divide_steps(n, d)
    return dict(cols=len(str(n)), rows=[dict(id="a", given=True, label=f"÷{d}"), dict(id="q", line=True, gap=.15, label="times"), dict(id="l", small=True, held=True, label="left")], given=dict(number("a", n)), steps=walk, end=end)


def long_division(n, d):
    q, left = divmod(n, d)
    return slots([f"{n}÷{d}", "=▢▢▢▢▢ left ▢▢"], "Divide. How much is left?", [q, left], long_walk(n, d, f"{n} is {q} times {d}, and {left} more."))


def wrong_long(n, d):
    q, left = divmod(n, d)
    each = [int(c) // d for c in str(n)]
    lost = str(q).replace("0", "")
    return {"loses the 0s": f"{lost}|{left}", "each digit alone": f"{int(''.join(map(str, each)))}|{n % 10 % d}", "nothing left": f"{q}|0", "swapped": f"{left}|{q}", "one off": f"{q - 1}|{left + d}"}


def to_divide(r):
    d = r.randint(3, 9)
    n = r.randrange(10000, 100000)
    return (n, d) if "0" in str(n // d) and n % d and n // 10000 < d else None


def undo_times(d, q, front=True):
    return undone(f"?×{d}={q * d}" if front else f"{d}×?={q * d}", q * d, "÷", d, q, f"{d} of them make {q * d}. Share {q * d} out into {d}, and each share is it.", f"{q} × {d} = {q * d}.")


def undo_sharing(d, q):
    return undone(f"?÷{d}={q}", q, "×", d, q * d, f"It was shared into {d} parts of {q}. Put the {d} parts back together, and it is whole again.", f"{q * d} ÷ {d} = {q}.")


def shared_by(d, q):
    return undone(f"{q * d}÷?={q}", q * d, "÷", q, d, f"Some number of {q}s make {q * d}. To count them, see how often {q} fits in {q * d}.", f"{q * d} ÷ {d} = {q}.")


def wrong_undo_times(d, q, *_):
    n = q * d
    return {"multiplies": n * d, "subtracts": n - d, "adds": n + d, "loses the 0": str(q).replace("0", "")}


def factor(r):
    d, q = r.randint(3, 9), r.randrange(1000, 10000)
    return (d, q, r.random() < .5) if "0" in str(q) else None


def left_over(d, *ns):
    rows = [(f"{n}", n % d, f"Divide {n} by {d}. It fits {n // d} times, and only what is left matters here: {n % d}.") for n in ns]
    return work([f"{n} → ▢▢" for n in ns], f"Divide each by {d}. How much is left?", "|".join(str(n % d) for n in ns), rows, f"A number is a multiple of {d} only when nothing is left.")


def wrong_left_over(d, *ns):
    def j(f): return "|".join(str(f(n)) for n in ns)
    return {"last digit": j(lambda n: n % 10), "last digit divided": j(lambda n: n % 10 % d), "last two divided": j(lambda n: n % 100 % d), "how often": j(lambda n: n // d), "what is missing": j(lambda n: d - n % d), "digits": j(lambda n: sum(map(int, str(n))) % d)}


# ---- repeating patterns ----------------------------------------------------------------------------------------------------------

def repeating(p, n):
    k, s = len(p), list(p)
    q, left = divmod(n, k)
    last = (f"{left} left means {left} sign{'' if left == 1 else 's'} into the next one: the sign is {s[left - 1]}." if left else f"Nothing is left, so place {n} is the last sign of a whole one: {s[-1]}.")
    show = "".join(s)
    return work([" ".join(s + s) + " …"], f"The first {k} digits repeat without end. Which digit is in place {n}?", s[(n - 1) % k], [("left", left, f"Every {k} places it starts again, so take away as many {k}s as fit in {n}. Divide: how much is left?"), ("place", s[(n - 1) % k], last)], f"Place {n} holds {s[(n - 1) % k]}.", given=[("", int(show))])


def wrong_repeating(p, n):
    k = len(p)
    return {"one early": p[n % k - 2], "one late": p[n % k], "the last digit of the place": p[(n % 10 - 1) % k], "how much is left": n % k}


def pattern(r):
    k = r.randint(5, 8)
    return ("".join(r.sample("123456789", k)), r.randrange(100, 1000))


# ---- a line for one digit, and lines added up ---------------------------------------------------------------------------------------

def line_for(x, y, j):
    u = 10 ** j
    return work(f"{x}×{y * u}", "Multiply.", x * y * u, [(f"×{y}", x * y, f"{y * u} is {y} {name_of(j)}s. First multiply by the {y}."), (f"×{y * u}", x * y * u, f"Those are {name_of(j)}s, so write {'a 0' if j == 1 else f'{j} 0s'} after it.")], f"{x} × {y * u} = {x * y * u}.", given=[("", x)])


def wrong_line(x, y, j):
    v = x * y * 10 ** j
    return {"no 0s": x * y, "one 0 too few": v // 10, "one 0 too many": v * 10, "adds": x + y * 10 ** j}


def parts_of(x, y):
    return [(int(c) * 10 ** i, i) for i, c in enumerate(str(y)[::-1]) if c != "0"]


def lines(x, y, start=0):
    """A line for each digit of y, from the ones, and their sum."""
    ps = parts_of(x, y)
    rows = []
    for k, (v, i) in enumerate(ps):
        zero = f"{y} has no {name_of(i - 1)}s, so they need no line. " if i and digit(y, i - 1) == 0 else ""
        rows.append((f"×{v}", x * v, f"{zero}{'Take' if k else f'{y} is ' + ' and '.join(str(p) for p, _ in ps[::-1]) + ', so take'} {x} times {v}{'' if k else ' first'}."))
    rows.append(("+", x * y, "Together that is all of it: add the lines."))
    return rows[:0] + rows


def multiply_all(x, y):
    rows = lines(x, y)
    return work(f"{x}×{y}", "Multiply.", x * y, rows, f"{x} × {y} = {x * y}.")


def from_first_line(x, y):
    rows = lines(x, y)
    v = parts_of(x, y)[0][0]
    return work([f"{x}×{y}", f"{x}×{v}={x * v}"], "The first line is done for you. How much is it all?", x * y, [(a, b, (c[:1].upper() + c[1:])) for a, b, c in rows[1:]], f"{x} × {y} = {x * y}.", given=[(f"×{v}", x * v)])


def multiply_tens(x, y):
    zx, zy = len(str(x)) - len(str(x).rstrip("0")), len(str(y)) - len(str(y).rstrip("0"))
    short = y // 10 ** zy
    return work(f"{x}×{y}", "Multiply.", x * y, [(f"×{short}", x * short, f"{y} is {short} {name_of(zy)}s. Leave the {'0' if zy == 1 else '0s'} off, and multiply by {short}."), (f"×{y}", x * y, f"Those are {name_of(zy)}s: put the {'0' if zy == 1 else f'{zy} 0s'} back at the end.")], f"{x} × {y} = {x * y}.", given=[("", x)])


def wrong_product(x, y, *_):
    s = [int(c) for c in str(y)]
    out = {"lines not moved over": sum(x * c for c in s), "adds": x + y, "one 0 too few": x * y // 10 if x * y % 10 == 0 else -1, "one 0 too many": x * y * 10, "first by first, last by last": x // 10 ** (len(str(x)) - 1) * s[0] * 100 + x % 10 * s[-1]}
    if "0" in str(y).rstrip("0"):
        out["skips the 0's place"] = x * int(str(y).rstrip("0").replace("0", "")) * 10 ** (len(str(y)) - len(str(y).rstrip("0")))
    return out


# ---- wholes and parts ------------------------------------------------------------------------------------------------------------------

def mixed(w, a, b):
    return f"{w}{{{a}/{b}}}"


def answer_mixed():
    return "=▢▢{▢▢/▢▢}"


def mixed_walk(board, ask, ans, b, rows, given, end):
    """Rows of three numbers: the wholes, the tops and the bottom, each in squares of its own."""
    out, start, walk = [], {}, []
    cols = 6 + max(len(str(v[1])) for v in [*rows, *given])
    only = [0, 1, 3, 4, *range(6, cols)] if b > 9 or max(v[2] for v in [*rows, *given]) > 9 else [0, 3, *range(6, cols)]
    def put(i, w, a):
        return [*((f"{i}{6 + k}", c) for k, c in enumerate(str(w)[::-1])), *((f"{i}{3 + k}", c) for k, c in enumerate(str(a)[::-1])), *((f"{i}{k}", c) for k, c in enumerate(str(b)[::-1]))]
    for k, (lab, w, a) in enumerate(given):
        out.append(dict(id=f"g{k}n", given=True, only=only, **(dict(label=lab) if lab else {})))
        start.update(put(f"g{k}n", w, a))
    for k, (lab, w, a, says) in enumerate(rows):
        out.append(dict(id=f"w{k}n", only=only, **(dict(label=lab) if lab else {}), **(dict(line=True, gap=.15) if not k else {})))
        full = put(f"w{k}n", w, a)
        for say, part in says:
            walk.append(step(say, *[x for x in full if min(int(x[0][3:]) // 3, 2) in part]))
    return slots(board, ask, ans, dict(cols=cols, heads=[[cols / 2 + 2.5, "wholes"], [3.5 if 4 in only else 3, "top"], [.5 if 1 in only else 0, "bottom"]], rows=out, given=start, steps=walk, end=end))


WHOLE, TOP, BOTTOM = 2, 1, 0


def add_wholes_parts(w, a, v, c, b):
    s, t = w + v, a + c
    rows = [("", s, t, [("Add the wholes.", [WHOLE]), (f"Add the tops: {a} and {c} parts are {t}. The parts are still the same size, so the bottom stays {b}.", [TOP, BOTTOM])])]
    if t >= b:
        rows.append(("", s + 1, t - b, [(f"{b} parts make a whole, and {t} is enough for one. Take {b} from the top, and add 1 to the wholes.", [WHOLE, TOP, BOTTOM])]))
        s, t = s + 1, t - b
    return mixed_walk([f"{mixed(w, a, b)}+{mixed(v, c, b)}", answer_mixed()], "Add them. Keep the bottom, and make a whole if you can.", [s, t, b], b, rows, [("", w, a), ("+", v, c)], f"That is {s} and {t}/{b}.")


def make_whole(w, a, b):
    """The same amount, with a whole made from its parts."""
    return mixed_walk([mixed(w, a, b), answer_mixed()], "The top is more than the bottom. Make one more whole from the parts.", [w + 1, a - b, b], b,
                      [("", w + 1, a - b, [(f"The bottom says {b} parts make a whole. Take {b} from the {a}.", [TOP, BOTTOM]), ("Those are one more whole.", [WHOLE])])], [("", w, a)], f"{w} and {a}/{b} is {w + 1} and {a - b}/{b}.")


def open_whole(w, a, b):
    return mixed_walk([mixed(w, a, b), answer_mixed()], "Open one of the wholes into parts, and put them with the others.", [w - 1, a + b, b], b,
                      [("", w - 1, a + b, [("One whole is opened, so there is one fewer.", [WHOLE]), (f"The bottom says it opens into {b} parts. Put them with the {a}.", [TOP, BOTTOM])])], [("", w, a)], f"{w} and {a}/{b} is {w - 1} and {a + b}/{b}.")


def take_wholes_parts(w, a, v, c, b):
    rows, given = [], [("", w, a), ("−", v, c)]
    if a < c:
        rows.append(("open", w - 1, a + b, [(f"{c} parts can't come from {a}. Open a whole into {b} parts: that makes {a + b}, with one whole fewer.", [WHOLE, TOP, BOTTOM])]))
        w, a = w - 1, a + b
    rows.append(("", w - v, a - c, [("Take the wholes from the wholes.", [WHOLE]), (f"Take the tops: {c} parts from {a} leaves {a - c}. The parts are still the same size, so the bottom stays {b}.", [TOP, BOTTOM])]))
    (_, W, A), (_, V, C) = given
    return mixed_walk([f"{mixed(W, A, b)}−{mixed(V, C, b)}", answer_mixed()], "Subtract, and keep the bottom.", [w - v, a - c, b], b, rows, given, f"That is {w - v} and {a - c}/{b}.")


def wrong_add_mixed(w, a, v, c, b):
    return {"adds the bottoms": f"{w + v}|{a + c}|{2 * b}", "leaves it": f"{w + v}|{a + c}|{b}", "forgets the whole": f"{w + v}|{(a + c) % b}|{b}", "carries at 10": f"{w + v + 1}|{a + c - 10}|{b}"}


def wrong_take_mixed(w, a, v, c, b):
    return {"the smaller from the larger": f"{w - v}|{abs(a - c)}|{b}", "forgets the whole": f"{w - v}|{(a - c) % b}|{b}", "opens it into 10": f"{w - v - 1}|{a + 10 - c}|{b}", "takes the bottoms": f"{w - v}|{abs(a - c)}|0"}


def parts(r, more):
    b = r.choice((5, 6, 7, 8, 9, 11, 12, 15))
    a, c = r.randrange(1, b), r.randrange(1, b)
    v = r.randrange(11, 60)
    return (r.randrange(v + 2, 99), a, v, c, b) if (a + c > b if more == "+" else a < c if more == "open" else a > c) else None


def to_improper(w, a, b):
    n = w * b + a
    return slots([f"{mixed(w, a, b)} = {{▢▢▢/▢▢}}"], "Write it as one fraction, with no wholes in front.", [n, b],
                 work("", "", n, [(f"×{b}", w * b, f"Each whole is {b} parts, so {w} wholes are {w} times {b} parts."), (f"+{a}", n, f"Put the other {a} with them. The parts haven't changed size, so the bottom stays {b}.")], f"{n}/{b}.", given=[("", w)])["walk"])


def wrong_improper(w, a, b):
    return {"adds": f"{w + a}|{b}", "loses the top": f"{w * b}|{b}", "multiplies the top": f"{w * a}|{b}", "in front": f"{w}{a}|{b}", "wholes with tops": f"{w * a + b}|{b}", "all": f"{w * (a + b)}|{b}"}


def times_fraction(k, a, b):
    n = k * a
    w, left = divmod(n, b)
    return slots([f"{k}×{{{a}/{b}}}", answer_mixed()], "Multiply. Write the wholes, and what is left as a fraction with the same bottom.", [w, left, b],
                 work("", "", n, [(f"×{a}", n, f"{k} times {a} parts is {n} parts. Their size doesn't change."), ("wholes", w, f"{b} parts make a whole: see how often {b} fits in {n}."), ("left", left, f"What is left stays as parts, over {b}.")], f"{w} and {left}/{b}.", given=[("", k)])["walk"])


def wrong_times_fraction(k, a, b):
    n = k * a
    return {"both by it": f"{n // (k * b)}|{n % (k * b)}|{k * b}", "adds": f"{(k + a) // b}|{(k + a) % b}|{b}", "swapped": f"{n % b}|{n // b}|{b}", "in front": f"{k}|{a}|{b}"}


def smaller_parts(a, b, k):
    return slots([f"{{{a}/{b}}} = {{▢▢▢/{b * k}}}"], "The same amount, cut into smaller parts. How many are there now?", [a * k],
                 work("", "", a * k, [("into", k, f"{b} parts in a whole became {b * k}, so each part was cut into {k}: divide {b * k} by {b}."), ("top", a * k, f"The {a} parts were cut into {k} each as well: multiply {a} by {k}.")], f"{a}/{b} = {a * k}/{b * k}.")["walk"])


def wrong_smaller(a, b, k):
    return {"the same top": a, "adds what the bottom gained": a + b * k - b, "times the bottom": a * b, "how many each": k}


def compare_fractions(*pairs):
    rows, signs = [], []
    for (a, b), (c, d) in pairs:
        s = "<" if a * d < c * b else ">" if a * d > c * b else "="
        rows += [(f"{a}×{d}", a * d, f"{a}/{b} and {c}/{d}: cut both into parts of one size, {b} times {d} to a whole. Then the first has {a} times {d} of them."), (f"{c}×{b}", c * b, f"The second has {c} times {b}. The one with more parts is more.")]
        signs.append(s)
    p = [f"{{{a}/{b}}}▢▢{{{c}/{d}}}" for (a, b), (c, d) in pairs]
    return slots(p, "Write <, > or = between each two fractions.", signs, work("", "", 0, rows, f"So the signs are {' '.join(signs)}.")["walk"], signs="<>=")


def wrong_compare_fractions(*pairs):
    def by(f): return "|".join("=" if f(*x) == f(*y) else "<" if f(*x) < f(*y) else ">" for x, y in pairs)
    return {"tops": by(lambda a, b: a), "bottoms": by(lambda a, b: b), "smaller bottoms": by(lambda a, b: -b), "what is missing": by(lambda a, b: a - b), "added": by(lambda a, b: a + b)}


def three_fractions(r):
    out = []
    for _ in range(2):
        (a, b), (c, d) = ((r.randrange(2, 12), r.randrange(5, 20)) for _ in range(2))
        if a >= b or c >= d or (a - c) * (b - d) <= 0 or a * d == b * c:
            return None
        out.append(((a, b), (c, d)))
    k, m = r.sample(range(2, 7), 2)
    a, b = r.choice(((1, 2), (2, 3), (3, 4), (2, 5), (3, 5), (4, 7), (5, 8)))
    out.append(((a * k, b * k), (a * m, b * m)))
    r.shuffle(out)
    return out


SKILLS = {
    "bring.1": (one_step, [(47, 6), (31, 4)], [(17, 5), (13, 2)], [(52, 8), (20, 3)], to_share, wrong_one_step),
    "bring.2": (long_division, (4236, 7), (75, 2), (814, 4), to_divide, wrong_long),
    "gone.2": (shared_by, (7, 208), (3, 24), (6, 135), lambda r: (lambda f: f and f[:2])(factor(r)) and (r.randrange(103, 999), r.randint(3, 9)), lambda d, q: {"multiplies": d * q * q, "subtracts": d * q - q, "adds": d * q + q, "loses the 0": str(d).replace("0", "") if "0" in str(d) else -1}),
    "undo.3": (undo_times, (6, 408), (3, 24), (7, 135, False), factor, wrong_undo_times),
    "undo.4": (undo_sharing, (46, 208), (3, 24), (17, 35), lambda r: (r.randrange(13, 99), r.randrange(103, 999)), lambda d, q: {"divides": q // d, "subtracts": q - d, "adds": q + d, **wrong_product(q, d)}),
    "group7.1": (left_over, (7, 4725, 939), (8, 75, 96), (7, 330, 218), lambda r: (r.choice((7, 8)), r.randrange(1000, 10000), r.randrange(1000, 10000)), wrong_left_over),
    "repeating.1": (repeating, ("4719", 30), ("382", 13), ("61527", 45), pattern, wrong_repeating),
    "line.2": (line_for, (283, 4, 1), (42, 3, 1), (309, 6, 2), lambda r: (r.randrange(1001, 9999), r.randint(3, 9), r.randint(1, 3)), wrong_line),
    "total.1": (from_first_line, (283, 47), (31, 24), (506, 38), lambda r: (r.randrange(101, 999), r.randrange(111, 999)), wrong_product),
    "multiply.1": (multiply_all, (283, 407), (31, 24), (506, 38), lambda r: (r.randrange(101, 999), r.randint(1, 9) * 100 + r.randint(1, 9)), wrong_product),
    "multiply.3": (multiply_tens, (283, 460), (34, 20), (65, 700), lambda r: (r.randrange(101, 999), r.randrange(12, 99) * r.choice((10, 100))), wrong_product),
    "regroup.2": (make_whole, (3, 9, 7), (2, 6, 5), (12, 13, 8), lambda r: (lambda b: (r.randrange(9, 99), b + r.randrange(1, b), b))(r.choice((5, 6, 7, 8, 9, 11, 12, 15))), lambda w, a, b: {"keeps the top": f"{w + 1}|{a}|{b}", "at 10": f"{w + 1}|{a - 10}|{b}", "forgets the whole": f"{w}|{a - b}|{b}"}),
    "lend.2": (open_whole, (3, 2, 7), (2, 1, 5), (12, 5, 8), lambda r: (lambda b: (r.randrange(9, 99), r.randrange(1, b), b))(r.choice((5, 6, 7, 8, 9, 11, 12, 15))), lambda w, a, b: {"as 10": f"{w - 1}|{a + 10}|{b}", "as 1": f"{w - 1}|{a + 1}|{b}", "keeps the whole": f"{w}|{a + b}|{b}"}),
    "lend.1": (take_wholes_parts, (5, 6, 2, 4, 7), (3, 2, 1, 1, 5), (18, 7, 6, 2, 9), lambda r: parts(r, "−"), lambda w, a, v, c, b: {"takes the bottoms": f"{w - v}|{a - c}|0", "adds the parts": f"{w - v}|{a + c}|{b}", "adds the wholes": f"{w + v}|{a - c}|{b}"}),
    "addmixed.1": (add_wholes_parts, (3, 5, 2, 4, 7), (1, 1, 2, 3, 5), (14, 7, 8, 6, 9), lambda r: parts(r, "+"), wrong_add_mixed),
    "subtractmixed.1": (take_wholes_parts, (5, 2, 2, 4, 7), (3, 1, 1, 2, 5), (18, 2, 6, 7, 9), lambda r: parts(r, "open"), wrong_take_mixed),
    "toimproper.1": (to_improper, (4, 3, 7), (2, 1, 5), (12, 5, 8), lambda r: (lambda b: (r.randrange(11, 60), r.randrange(1, b), b))(r.randrange(6, 16)), wrong_improper),
    "timesfraction.1": (times_fraction, (5, 3, 7), (4, 2, 5), (13, 5, 8), lambda r: (lambda b, k: (lambda a: (k, a, b) if k * a % b else None)(r.randrange(2, b)))(r.randrange(6, 10), r.randrange(11, 60)), wrong_times_fraction),
    "smallerparts.1": (smaller_parts, (3, 7, 4), (2, 5, 2), (5, 8, 6), lambda r: (lambda b: (r.randrange(2, b), b, r.randrange(6, 40)))(r.randrange(6, 10)), wrong_smaller),
    "comparefractions.1": (compare_fractions, [((3, 5), (5, 8)), ((4, 6), (6, 9))], [((2, 3), (3, 4)), ((1, 2), (2, 5))], [((5, 9), (4, 7)), ((3, 8), (6, 16))], three_fractions, wrong_compare_fractions),
}
