"""Problems about dividing and multiplying, and what is built on them. Made as lessons.py says. Where a step uses a skill
the player has, the walk says why it is taken and leaves the doing to them."""
from lessons import digit, multiply, number, problem, slots, step, work, wrong_products
from lessons_digits import name_of, undone


# ---- dividing by one digit ----------------------------------------------------------------------------------------------------

def one_step(*pairs):
    rows = [(f"{n}÷{d}", n // d, f"How many {d}s fit in {n}? {n // d}, because {n // d} times {d} is {n // d * d}, and one more {d} is past {n}.") for n, d in pairs]
    return slots([f"{d} in {n}: ▢▢ times" for n, d in pairs], "How many times does it go?", [n // d for n, d in pairs], work("", "", "", rows, "One more would be too many.")["walk"])


def wrong_one_step(*pairs):
    def j(f): return "|".join(str(f(n, d)) for n, d in pairs)
    return {"one too few": j(lambda n, d: n // d - 1), "one too many": j(lambda n, d: n // d + 1), "what is left": j(lambda n, d: n % d), "takes it away": j(lambda n, d: n - d), "only the last digit": j(lambda n, d: n % 10 // d)}


def to_share(r):
    """One that goes evenly, and two that don't."""
    ds, out = r.sample(range(3, 10), 3), []
    for k, d in enumerate(ds):
        q = r.randint(4, 9)
        out.append((q * d + (r.randint(1, d - 1) if k else 0), d))
    r.shuffle(out)
    return out


def divide_steps(n, d):
    """The program's places, from the left: what is brought down, how often d fits, and what is left."""
    q, left, out, lead = str(n // d), 0, [], ""
    for i in reversed(range(len(str(n)))):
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
    return {**({"loses the 0s": f"{lost}|{left}"} if lost != str(q) else {}), "each digit alone": f"{int(''.join(map(str, each)))}|{n % 10 % d}", "nothing left": f"{q}|0", "swapped": f"{left}|{q}", "one off": f"{q - 1}|{left + d}"}


def to_divide(zero):
    def draw(r):
        d = r.randint(3, 9)
        n = r.randrange(1000, 100000 if zero else 10000)
        q = str(n // d)
        return (n, d) if ("0" in q) == zero and n % d and len(q) < len(str(n)) and (zero or sum(int(str(n)[:i]) % d > 0 for i in range(2, len(str(n)))) == len(str(n)) - 2) else None
    return draw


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


# ---- repeating patterns ----------------------------------------------------------------------------------------------------------

def repeating(p, n):
    k, s = len(p), list(p)
    q, left = divmod(n, k)
    last = (f"{left} left means {left} into the next one. Count along: {', '.join(s[:left])}." if left else f"Nothing is left, so place {n} is the last of a whole one: {s[-1]}.")
    show = "".join(s)
    return work([" ".join(s + s) + " …"], f"The first {k} digits repeat without end. Which digit is in place {n}?", s[(n - 1) % k], [("left", left, f"Every {k} places it starts again, so take away as many {k}s as fit in {n}. Divide: how much is left?"), ("place", s[(n - 1) % k], last)], f"Place {n} holds {s[(n - 1) % k]}.", given=[("", int(show))])


def wrong_repeating(p, n):
    k = len(p)
    return {"one early": p[n % k - 2], "one late": p[n % k], "the last digit of the place": p[(n % 10 - 1) % k], "how much is left": n % k}


def pattern(r):
    k = r.randint(5, 8)
    return ("".join(r.sample("123456789", k)), r.randrange(100, 1000))


def places_in(p, *ns):
    """The sign at several places of one pattern."""
    k, rows = len(p), []
    for n in ns:
        left = n % k
        rows += [(f"{n}÷{k} left", left, f"Place {n}: take away as many {k}s as fit. Divide: how much is left?"), ("place", p[left - 1], f"Nothing is left, so place {n} is the last of a whole one: {p[-1]}." if not left else f"{left} left means {left} into the next one: {p[left - 1]}.")]
    return slots([f"{p}{p}…", *(f"place {n}: ▢▢" for n in ns)], f"The first {k} digits repeat without end. Which digit is in each place?", [p[n % k - 1] for n in ns], work("", "", "", rows, "When nothing is left, the place is the last one before the pattern starts again.", [("signs", p)])["walk"])


def wrong_places(p, *ns):
    k = len(p)
    def j(f): return "|".join(str(f(n)) for n in ns)
    return {"starts again too early": j(lambda n: p[n % k]), "always the last": j(lambda n: p[-1]), "what is left": j(lambda n: n % k), "one early": j(lambda n: p[n % k - 2]), "the last digit of the place": j(lambda n: p[(n % 10 - 1) % k])}


def with_ends(r):
    """Two places where the pattern ends, and one where it doesn't."""
    p, _ = pattern(r)
    k = len(p)
    ns = [k * r.randrange(100 // k + 1, 1000 // k), k * r.randrange(11 // k + 1, 100 // k), r.randrange(100, 1000)]
    r.shuffle(ns)
    return (p, *ns) if sum(n % k == 0 for n in ns) == 2 else None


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
    return (r.randrange(v + 2, 99), a, v, c, b) if (a + c > b if more == "+" else a + c < b if more == "few" else a < c if more == "open" else a > c) else None


def to_improper(w, a, b):
    n = w * b + a
    return slots([f"{mixed(w, a, b)} = {{▢▢▢/▢▢}}"], "Write it as one fraction, with no wholes in front.", [n, b],
                 work("", "", n, [(f"×{b}", w * b, f"Each whole is {b} parts, so {w} wholes are {w} times {b} parts."), (f"+{a}", n, f"Put the other {a} with them. The parts haven't changed size, so the bottom stays {b}.")], f"{n}/{b}.", given=[("", w)])["walk"])


def wrong_improper(w, a, b):
    return {"adds": f"{w + a}|{b}", "loses the top": f"{w * b}|{b}", "multiplies the top": f"{w * a}|{b}", "in front": f"{w}{a}|{b}", "wholes with tops": f"{w * a + b}|{b}", "all": f"{w * (a + b)}|{b}"}


def to_mixed(n, b):
    w, left = divmod(n, b)
    return slots([f"{{{n}/{b}}}", answer_mixed()], "Take the wholes out of it. What is left keeps the same bottom.", [w, left, b],
                 work("", "", "", [("wholes", w, f"{b} parts make a whole. How often does {b} fit in {n}?"), ("left", left, f"How many parts are left? They stay over {b}.")], f"{n}/{b} is {w} and {left}/{b}.")["walk"])


def wrong_to_mixed(n, b):
    w, left = divmod(n, b)
    return {"swapped": f"{left}|{w}|{b}", "at 10": f"{n // 10}|{n % 10}|{b}", "one too few": f"{w - 1}|{left + b}|{b}", "turned over": f"{w}|{b}|{left}", "loses the 0": f"{str(w).replace('0', '')}|{left}|{b}"}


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
        (a, b), (c, d) = ((r.randrange(1, 9), r.randrange(4, 10)) for _ in range(2))
        if a >= b or c >= d or (a - c) * (b - d) <= 0 or a * d == b * c:
            return None
        out.append(((a, b), (c, d)))
    out.append(r.choice((((1, 2), (3, 6)), ((2, 3), (4, 6)), ((3, 4), (6, 8)), ((1, 3), (3, 9)), ((2, 3), (6, 9)), ((1, 4), (2, 8)), ((1, 2), (4, 8)))))
    r.shuffle(out)
    return out


def plain_products(r):
    """Numbers whose digits times y carry only at the front."""
    y = r.randint(2, 4)
    x = int(str(r.randint(5, 9)) + "".join(str(r.randint(0, 9 // y)) for _ in range(4)))
    return (x, y) if "0" in str(x) else None


def wrong_plain(x, y):
    return {"adds": x + y, "a zero counts as one": int("".join(str((int(c) or 1) * y) for c in str(x))), "only the ones": x - x % 10 + x % 10 * y, "only the front": int(str(int(str(x)[0]) * y) + str(x)[1:]), "loses the front": int(str(x * y)[1:])}


# ---- where a pattern starts again -------------------------------------------------------------------------------------------------------

def starts_again(p, *ns):
    k, rows = len(p), []
    for n in ns:
        left = n % k
        rows.append((f"{n}", "✓" if left == 1 else "×", f"Place {n}: take away as many {k}s as fit. " + ("1 is left, so a new one has just started, with the first digit." if left == 1 else f"{left or 'Nothing'} is left, so this isn't the first digit.")))
    out = slots([f"{p}{p}…", *(f"{a}   {b}" for a, b in zip(ns[::2], ns[1::2]))], f"The first {k} digits repeat without end. Tap every place that holds the first digit, {p[0]}.", [n for n in ns if n % k == 1], work("", "", "", rows, "The first digit comes back where 1 is left.")["walk"])
    return dict(out, ring=True)


def wrong_starts(p, *ns):
    k = len(p)
    def by(f): return "|".join(str(n) for n in ns if f(n))
    return {"where nothing is left": by(lambda n: n % k == 0), "one late": by(lambda n: n % k == 2), "ends in 1": by(lambda n: n % 10 == 1), "all": by(lambda n: 1), "both ends": by(lambda n: n % k in (0, 1))}


def six_starts(r):
    p, _ = pattern(r)
    p = p[:r.randint(5, len(p))]
    k, n = len(p), r.randint(2, 3)
    ns = [*(k * m + 1 for m in r.sample(range(4, 200 // k), n)), k * r.randrange(4, 200 // k), *(v for v in (r.randrange(20, 200) for _ in range(40)) if v % k > 1)][:6]
    r.shuffle(ns)
    return (p, *ns) if len(set(ns)) == 6 else None


SKILLS = {
    "bring.1": (one_step, [(47, 6), (36, 4)], [(17, 5), (12, 2)], [(52, 8), (21, 3)], to_share, wrong_one_step),
    "gone.2": (shared_by, (208, 7), (24, 3), (135, 6), lambda r: (lambda f: f and (f[1], f[0]))(factor(r)), lambda d, q: {"multiplies": d * q * q, "subtracts": d * q - q, "adds": d * q + q, "loses the 0": str(d).replace("0", "")}),
    "undo.3": (undo_times, (6, 408), (3, 24), (7, 135), lambda r: (lambda f: f and f[:2])(factor(r)), wrong_undo_times),
    "undo.4": (undo_sharing, (6, 208), (3, 24), (8, 35), lambda r: (r.randint(3, 9), r.randrange(103, 999)), lambda d, q: {"divides": q // d, "subtracts": q - d, "adds": q + d, "carries nothing": wrong_products(q, d)["carries nothing"]}),
    "repeating.1": (starts_again, ("4719", 29, 30, 24, 33), ("382", 12, 13, 7, 8), ("61527", 46, 41, 50, 33), six_starts, wrong_starts),
    "multiply.1": (multiply_all, (283, 407), (31, 24), (506, 38), lambda r: (r.randrange(101, 999), r.randint(1, 9) * 100 + r.randint(1, 9)), wrong_product),
    "multiply.3": (line_for, (283, 4, 1), (42, 3, 1), (309, 6, 2), lambda r: (r.randrange(1001, 9999), r.randint(3, 9), r.randint(1, 3)), wrong_line),
    "lend.1": (take_wholes_parts, (5, 6, 2, 4, 7), (3, 2, 1, 1, 5), (18, 7, 6, 2, 9), lambda r: parts(r, "−"), lambda w, a, v, c, b: {"takes the bottoms": f"{w - v}|{a - c}|0", "adds the parts": f"{w - v}|{a + c}|{b}", "adds the wholes": f"{w + v}|{a - c}|{b}"}),
    "addmixed.1": (add_wholes_parts, (3, 5, 2, 4, 7), (1, 3, 2, 4, 5), (14, 7, 8, 6, 9), lambda r: parts(r, "+"), wrong_add_mixed),
    "subtractmixed.1": (take_wholes_parts, (5, 2, 2, 4, 7), (3, 1, 1, 2, 5), (18, 2, 6, 7, 9), lambda r: parts(r, "open"), wrong_take_mixed),
    "toimproper.1": (to_improper, (4, 3, 7), (2, 1, 5), (12, 5, 8), lambda r: (lambda b: (r.randrange(11, 99), r.randrange(1, b), b))(r.randrange(6, 10)), wrong_improper),
    "timesfraction.1": (times_fraction, (5, 3, 7), (4, 2, 5), (13, 5, 8), lambda r: (lambda b, k: (lambda a: (k, a, b) if k * a % b else None)(r.randrange(2, b)))(r.randrange(6, 10), r.randrange(11, 60)), wrong_times_fraction),
    "smallerparts.1": (smaller_parts, (3, 7, 4), (2, 5, 2), (5, 8, 6), lambda r: (lambda b: (r.randrange(2, b), b, r.randrange(6, 40)))(r.randrange(6, 10)), wrong_smaller),
    "comparefractions.1": (compare_fractions, [((3, 5), (5, 8)), ((4, 6), (6, 9))], [((2, 3), (3, 4)), ((1, 2), (2, 5))], [((5, 9), (4, 7)), ((3, 8), (6, 16))], three_fractions, wrong_compare_fractions),
    "digitproduct.1": (multiply, (5213, 3), (32, 3), (904, 2), plain_products, wrong_plain),
    "timeswhat.1": (lambda d, q: undo_times(d, q, False), (8, 306), (4, 21), (6, 145), lambda r: (lambda f: f and f[:2])(factor(r)), wrong_undo_times),
    "repeating.2": (places_in, ("4719", 28, 30), ("382", 12, 13), ("61527", 45, 20), with_ends, wrong_places),
    "addwholes.1": (add_wholes_parts, (3, 2, 2, 4, 7), (1, 1, 2, 3, 5), (14, 2, 8, 5, 9), lambda r: parts(r, "few"), lambda w, a, v, c, b: {"adds the bottoms": f"{w + v}|{a + c}|{2 * b}", "makes a whole": f"{w + v + 1}|{a + c}|{b}", "multiplies the tops": f"{w + v}|{a * c}|{b}"}),
    "tomixed.1": (to_mixed, (31, 7), (11, 5), (101, 8), lambda r: (lambda b: (r.randrange(23, 110) * b + r.randrange(1, b), b))(r.randrange(6, 10)), wrong_to_mixed),
    "rest.1": (long_division, (95, 4), (75, 2), (173, 5), to_divide(False), wrong_long),
    "keepplace.1": (long_division, (4236, 7), (62, 3), (814, 4), to_divide(True), wrong_long),
    "repeating.3": (repeating, ("4719", 30), ("382", 14), ("61527", 43), lambda r: (lambda f: f if f[1] % len(f[0]) > 1 else None)(pattern(r)), wrong_repeating),
}
