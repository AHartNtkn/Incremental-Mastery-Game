"""Problems about digits and places: comparing, rounding, decimals, multiples, subtracting, patterns, and finding a missing
number by undoing. Made as lessons.py says."""
from lessons import PLACE, columns, digit, number, problem, slots, step, work, wrong_sums


def name_of(i):
    return PLACE[10 ** i]


# ---- comparing: the sign between the two digits of each place, from the left -----------------------------------------------

def compare(*pairs):
    walk, cols, signs = [], max(len(str(v)) for p in pairs for v in p), []
    cols = max(cols, len(pairs))
    for k, (x, y) in enumerate(pairs):
        top = max(len(str(x)), len(str(y))) - 1
        found = []
        for i in range(top, -1, -1):
            a, b = digit(x, i), digit(y, i)
            found.append((a, b, sign(a, b) if len(str(x)) == len(str(y)) else sign(x, y)))
            if found[-1][2] != "=":
                break
        for j, (a, b, s) in enumerate(found):
            i, last = top - j, j == len(found) - 1
            uneven = not j and len(str(x)) != len(str(y))
            if uneven:
                say = f"Only {x if s == '>' else y} reaches the {name_of(i)}s, so it is larger."
            elif s == "=":
                say = f"The {name_of(i)}s are the same, so {'the numbers are equal.' if last else 'look one place to the right.'}"
            else:
                say = f"{a} {name_of(i)}{'' if a == 1 else 's'} against {b}: the {name_of(i)}s settle it, whatever comes after them."
            if not j:
                say = f"{'Start' if not k else 'Next pair: start'} at the left. {say}"
            more = dict(clear=["x", "y", "s"], set=dict([*number("x", x), *number("y", y)])) if not j else {}
            walk.append(step(say, (f"s{i}", s), *([(f"r{len(pairs) - 1 - k}", s)] if last else []), look=[f"x{i}", f"y{i}"], col=i, **more))
        signs.append(found[-1][2])
    rows = [dict(id="x", given=True), dict(id="y", given=True), dict(id="s", held=True, gap=.1), dict(id="r", line=True, gap=.3, label="signs", only=list(range(len(pairs))))]
    return slots([f"{x}▢▢{y}" for x, y in pairs], "Write <, > or = between each pair.", signs, dict(cols=cols, rows=rows, given={}, steps=walk, end="Those are the signs, from the first pair to the last."), signs="<>=")


def sign(a, b):
    return "=" if a == b else "<" if a < b else ">"


def wrong_compare(*pairs):
    def by(f):
        return "|".join(sign(f(x), f(y)) for x, y in pairs)
    return {**({"as words": by(str)} if any(len(str(x)) != len(str(y)) for x, y in pairs) else {}), "the last digit": by(lambda v: v % 10), "the digits added up": by(lambda v: sum(map(int, str(v)))), "the first digit": by(lambda v: int(str(v)[0])),
            "how long they are": by(lambda v: len(str(v))), "the largest digit": by(lambda v: max(str(v))), "all less": "|".join("<" * len(pairs)), "all more": "|".join(">" * len(pairs)),
            "turned round": "|".join(sign(y, x) for x, y in pairs)}


def other_lengths(r):
    """Pairs of numbers that aren't equally long."""
    out = []
    for _ in range(4):
        n = r.randint(2, 4)
        out.append([r.randrange(10 ** (n - 1), 10 ** n), r.randrange(10 ** n, 10 ** (n + 1))])
        r.shuffle(out[-1])
    return [tuple(p) for p in out]


def same_start(r):
    """Pairs that start alike: one the same all through, the others parting after one, two or more places."""
    out = []
    for m, j in ((r.randint(3, 4), 1), (4, 2), (5, 3)):
        head = r.randrange(10 ** (j - 1), 10 ** j)
        a, b = r.sample(range(10), 2)
        k = m - j - 1
        out.append(tuple((head * 10 + d) * 10 ** k + r.randrange(10 ** k) for d in (a, b)))
    v = r.randrange(100, 10000)
    out.append((v, v))
    r.shuffle(out)
    return out


def but(wrong, *right):
    """The usual wrong ways, without those that are right for these problems."""
    return lambda *given: {how: v for how, v in wrong(*given).items() if how not in right}


# ---- comparing decimals ---------------------------------------------------------------------------------------------------------

def compare_points(*pairs):
    rows, signs = [], []
    for k, (x, y) in enumerate(pairs):
        (a, b), (c, d) = x.split("."), y.split(".")
        n = max(len(b), len(d))
        p, q = b.ljust(n, "0"), d.ljust(n, "0")
        s = sign((int(a), p), (int(c), q))
        if a != c:
            say = f"{a} wholes against {c}. That settles it, whatever comes after the point."
        else:
            zero = "" if len(b) == len(d) else f"Write 0s behind the shorter one, so that both have {n} places: {a}.{p} and {c}.{q}. "
            i = next((i for i in range(n) if p[i] != q[i]), None)
            say = f"The wholes are the same. {zero}" + ("Now every digit is the same: they are equal." if i is None else f"Go right from the point. The first digits that differ are {p[i]} and {q[i]}, and they settle it.")
        rows.append((f"{x}, {y}", s, say))
        signs.append(s)
    return slots([f"{x}▢▢{y}" for x, y in pairs], "Write <, > or = between each pair.", signs, work("", "", "", rows, "A digit further left counts more than everything after it.")["walk"], signs="<>=")


def wrong_compare_points(*pairs):
    def by(f): return "|".join(sign(f(x), f(y)) for x, y in pairs)
    return {"without the point": by(lambda v: int(v.replace(".", ""))), "the longer one": by(len), "the shorter one": by(lambda v: -len(v)), "after the point as a number": by(lambda v: int(v.split(".")[1])), "only the wholes": by(lambda v: int(v.split(".")[0])),
            "the last digit": by(lambda v: v[-1]), "turned round": "|".join(sign(float(y), float(x)) for x, y in pairs)}


def decimal_pairs(kind):
    def part(r, n):
        return "".join(str(r.randrange(10)) for _ in range(n))
    def pick(r):
        out = []
        for k in range(4):
            a, n, m = r.randrange(1, 100), r.randint(1, 2), r.randint(1, 2)
            if kind == "wholes":
                b = r.randrange(1, 100)
                x, y = f"{a}.{part(r, n)}", f"{b}.{part(r, m)}"
                if a == b:
                    return None
            elif kind == "past":
                head = part(r, 1)
                x, y = (f"{a}.{head}{part(r, 1)}", f"{a}.{head}{part(r, 1)}") if k % 2 else (f"{a}.{part(r, 2)}", f"{a}.{part(r, 2)}")
                if x == y:
                    return None
            else:
                d = str(r.randrange(1, 10))
                x, y = f"{a}.{d}", f"{a}.{d}0" if k == 0 else f"{a}.{d if k == 1 else part(r, 1)}{r.randrange(1, 10)}"
                if r.random() < .5:
                    x, y = y, x
            out.append((x, y))
        r.shuffle(out)
        return out
    return pick


# ---- what a digit is worth ------------------------------------------------------------------------------------------------------

def worth(n, d):
    i = str(n)[::-1].index(str(d))
    v = d * 10 ** i
    walk = [step(f"Write the {d} straight down. It counts {name_of(i)}s." + ("" if i else " No digit comes after it, so that is all."), (f"r{i}", d), look=[f"n{i}"], col=i)]
    if i:
        walk.append(step(f"{i} place{'' if i == 1 else 's'} come{'s' if i == 1 else ''} after it. Put a 0 in each, to keep the {d} in the {name_of(i)}s.", *[(f"r{j}", 0) for j in range(i)][::-1]))
    return problem(str(n), f"What is the {d} worth?", v, dict(cols=len(str(n)), rows=[dict(id="n", given=True), dict(id="r", line=True, gap=.15)], given=dict(number("n", n)), steps=walk, end=f"The {d} in {n} is worth {v}.", answer="r"))


def wrong_worth(n, d):
    i = str(n)[::-1].index(str(d))
    return {"the digit": d, "one 0 too few": d * 10 ** (i - 1) if i else -1, "one 0 too many": d * 10 ** (i + 1), "with what follows": n % 10 ** (i + 1), "with what comes before": n // 10 ** i, "with it all": n // 10 ** i * 10 ** i,
            "counts from the front": d * 10 ** (len(str(n)) - 1 - i)}


def one_digit(r):
    n = r.randrange(1000, 1000000)
    d = r.choice(str(n)[1:-1])
    return (n, int(d)) if d != "0" and str(n).count(d) == 1 and n % 10 ** str(n)[::-1].index(d) else None


def apart(n):
    s, walk, parts, rows, skipped = str(n), [], [], [dict(id="n", given=True)], False
    for j, c in enumerate(s):
        i = len(s) - 1 - j
        if c == "0":
            skipped = i
            continue
        v = int(c) * 10 ** i
        rows.append(dict(id=f"p{i}r", **({} if parts else dict(line=True, gap=.15))))
        zero = f"There are no {name_of(skipped)}s, so they get no part. " if skipped is not False else ""
        walk.append(step(f"{zero}The {c} counts {name_of(i)}s: {v}.", *number(f"p{i}r", v)[::-1], look=[f"n{i}"], col=i))
        parts.append(v)
        skipped = False
    end = " + ".join(map(str, parts))
    return dict(slots([f"{n} =", "▢▢▢▢▢+▢▢▢▢▢", "+▢▢▢▢▢+▢▢▢▢▢", "+▢▢▢▢▢"], "Write it as a sum, one part for each digit that counts. Leave the other places empty.", parts, dict(cols=len(s), rows=rows, given=dict(number("n", n)), steps=walk, end=f"{n} = {end}.")), spare=True)


def wrong_apart(n):
    s = str(n)
    def j(v): return "|".join(str(x) for x in v if x)
    return {"the digits": j(map(int, s)), "one 0 short": j(int(c) * 10 ** (len(s) - 2 - i) for i, c in enumerate(s[:-1])) + "|" + s[-1], "skips the 0s": j(int(c) * 10 ** k for k, c in enumerate(s.replace("0", "")[::-1]))}


# ---- dividing by 10, 100 or 1000: the last digits are what is left --------------------------------------------------------------

def cut(ask, pairs):
    """ask: 'times' for how many tens, hundreds or thousands are in each number, 'left' for how much is left."""
    rows, got = [], []
    for n, d in pairs:
        k, (q, left) = len(str(d)) - 1, divmod(n, d)
        why = f"{d} has {k} zero{'' if k == 1 else 's'}, so "
        if ask == "times":
            rows.append((f"{n}", q, f"{why}cut off the last {'digit' if k == 1 else f'{k} digits'} of {n}. What is before the cut says how many {d}s there are."))
        else:
            short = len(str(left)) < k
            rows.append((f"{n}", left, f"{why}the last {'digit' if k == 1 else f'{k} digits'} of {n} {'is' if k == 1 else 'are'} what is left." + (" No 0 is written in front." if short else "")))
        got.append(q if ask == "times" else left)
    return slots([f"{n}÷{d}: ▢▢▢▢▢" + (" left" if ask == "left" else "") for n, d in pairs], "How many times does it go?" if ask == "times" else "How much is left?", got,
                 work("", "", "", rows, "The digits before the cut say how many, and those behind it how much is left.")["walk"])


def wrong_cut(ask, pairs):
    def by(f): return "|".join(str(f(str(n), len(str(d)) - 1)) for n, d in pairs)
    left = ask == "left"
    return {"the other part": by(lambda s, k: s[:-k] if left else int(s[-k:])), "one digit too few": by(lambda s, k: int(s[1 - k:] if k > 1 else 0) if left else s[:1 - k] if k > 1 else s), "one digit too many": by(lambda s, k: int(s[-k - 1:]) if left else s[:-k - 1] or 0),
            "counts from the front": by(lambda s, k: s[:k] if left else int(s[k:] or 0)), "always two": by(lambda s, k: int(s[-2:]) if left else s[:-2]), "drops the 0s": by(lambda s, k: (s[-k:] if left else s[:-k]).replace("0", "") or 0),
            "keeps the 0s in front": by(lambda s, k: s[-k:]) if left else ""}


def to_cut(ask):
    def draw(r):
        out = []
        for d in r.sample((10, 100, 1000), 3):
            n = r.randrange(10 * d, (900 if d < 1000 else 90) * d)
            out.append((n, d))
        zero = any("0" in str(n // d) for n, d in out) if ask == "times" else any(0 < n % d < d // 10 for n, d in out)
        return (ask, out) if zero and all(n % d and (n // d) % 10 for n, d in out) else None
    return draw


def too_short(*pairs):
    rows, got = [], []
    for n, d in pairs:
        rows += [(f"{n}÷{d}", 0, f"{n} is less than {d}, so {d} doesn't fit into it even once: write 0."), ("left", n, f"Nothing was taken away, so all of {n} is left.")]
        got += [0, n]
    return slots([f"{n}÷{d}=▢▢ left ▢▢▢" for n, d in pairs], "How many times does it fit, and how much is left?", got, work("", "", "", rows, "A number is less than what it is divided by exactly when it fits no times.")["walk"])


def wrong_too_short(*pairs):
    def j(f): return "|".join("|".join(map(str, f(n, d))) for n, d in pairs)
    return {"turned round": j(lambda n, d: (d // n, d % n)), "nothing left": j(lambda n, d: (0, 0)), "what is missing": j(lambda n, d: (0, d - n)), "once": j(lambda n, d: (1, d - n)), "swapped": j(lambda n, d: (n, 0))}


def short_ones(r):
    out = []
    for n in (1, 2, 3):
        out.append(tuple(sorted(r.sample(range(10 ** (n - 1), 10 ** n), 2))))
    r.shuffle(out)
    return out


# ---- multiples: ring them ------------------------------------------------------------------------------------------------------

def digit_root(v):
    """The totals on the way when the digits of v are added from the right, keeping one digit."""
    out = [v % 10]
    for i in range(1, len(str(v))):
        t = out[-1] + digit(v, i)
        out.append(t if t < 10 else t - 9)
    return out


def is_multiple(v, d):
    return v % d == 0


WHY = {2: "10 is a multiple of 2, so only the last digit matters. ", 5: "10 is a multiple of 5, so only the last digit matters. ", 3: "10 is 9 and 1 more, and 100 is 99 and 1 more: without the 9s, only the digits are left to add. ",
       4: "100 is a multiple of 4, so only the last two digits matter. ", 7: "No shortcut here: divide, and see if anything is left. "}
WHY |= {9: WHY[3], 8: WHY[7], 6: ""}


def judge(v, d):
    """Why v is, or isn't, a multiple of d; and the small number that shows it, if one is worked out."""
    ok = is_multiple(v, d)
    if d in (2, 5):
        c = v % 10
        return (f"{v} ends in {c}, {'which is even' if d == 2 and ok else 'which is odd' if d == 2 else 'so it is one' if ok else 'not 0 or 5'}.", None, ok)
    t, n = sum(map(int, str(v))), digit_root(v)[-1]
    come = f"{t}, then {n}" if t > 9 else str(n)
    if d in (3, 9):
        return (f"The digits of {v} add up to {come}: {'' if ok else 'not '}a multiple of {d}.", n, ok)
    if d == 6:
        both_ = "6 takes both 2 and 3. "
        return (both_ + (f"{v} is odd, so it isn't one." if v % 2 else f"{v} is even, and its digits add up to {come}, {'' if ok else 'not '}a multiple of 3."), None if v % 2 else n, ok)
    t = v % 100 if d == 4 else v
    return (f"{t} divided by {d} leaves {t % d}.", t % d, ok)


def ring(d, *vs):
    walk, wide = [], max(len(str(v)) for v in vs)
    show = d not in (2, 5)
    at = 2 if show else 1
    rows, given = [], {}
    for k, v in enumerate(vs):
        say, n, ok = judge(v, d)
        rows.append(dict(id=f"s{k}n", only=[0, *([1] if show else []), *range(at, at + wide)]))
        given.update({f"s{k}n{at + i}": c for i, c in enumerate(str(v)[::-1])})
        walk.append(step((WHY[d] if not k else "") + say, *([(f"s{k}n1", n)] if show and n is not None else []), (f"s{k}n0", "✓" if ok else "×")))
    right = [v for v in vs if is_multiple(v, d)]
    out = problem([f"{a}  {b}" for a, b in zip(vs[::2], vs[1::2])], f"Tap every multiple of {d}, to ring it.", "|".join(map(str, right)),
                  dict(cols=wide + at, rows=rows, given=given, steps=walk, end=f"The ones with a ✓ are multiples of {d}."))
    return dict(out, ring=True)


def wrong_ring(d, *vs):
    def by(f): return "|".join(str(v) for v in vs if f(v))
    out = {"all": by(lambda v: 1), "last digit": by(lambda v: v % 10 % d == 0) if d not in (2, 5) else "", "first digit": by(lambda v: int(str(v)[0]) % d == 0), "has the digit": by(lambda v: str(d) in str(v)),
           "ends in the digit": by(lambda v: v % 10 == d), "any digit": by(lambda v: any(int(c) % d == 0 for c in str(v)))}
    if d not in (3, 9):
        out["digits added up"] = by(lambda v: sum(map(int, str(v))) % d == 0)
    if d == 9:
        out["multiples of 3"] = by(lambda v: v % 3 == 0)
    if d == 6:
        out["multiples of 3"] = by(lambda v: v % 3 == 0)
    if d in (4, 8, 6):
        out["even"] = by(lambda v: v % 2 == 0)
    if d == 8:
        out["multiples of 4"] = by(lambda v: v % 4 == 0)
    return out


def six_numbers(*ds, low=1000, high=10000):
    def pick(r):
        d, n = r.choice(ds), r.randint(2, 4)
        a = [d * r.randrange(low // d + 1, high // d) for _ in range(n)]
        b = [v for v in (r.randrange(low, high) for _ in range(40)) if v % d]
        out = [*a, *b[:6 - n]]
        r.shuffle(out)
        return (d, *out) if len(set(out)) == 6 else None
    return pick


def six_for_six(r):
    """Two multiples of 6, two odd multiples of 3, and two even numbers that are no multiple of 3."""
    out = [*(6 * r.randrange(167, 1666) for _ in range(2)), *(6 * r.randrange(167, 1666) + 3 for _ in range(2)), *(6 * r.randrange(167, 1666) + r.choice((2, 4)) for _ in range(2))]
    r.shuffle(out)
    return (6, *out) if len(set(out)) == 6 else None


def add_digits(*vs):
    walk, rows, given, got = [], [], {}, []
    for k, v in enumerate(vs):
        on = digit_root(v)
        rows += [dict(id=f"s{k}n", given=True, **({} if not k else dict(gap=.4))), dict(id=f"s{k}t", held=True)]
        given.update(number(f"s{k}n", v))
        for i in range(1, len(on)):
            a, b, u = on[i - 1], digit(v, i), on[i]
            t = a + b
            say = f"{a} and {b} make {t}" + (f", and {t // 10} and {t % 10} make {u}." if t > 9 else ".")
            walk.append(step(say if i > 1 or k else f"Start at the right. {say}" + (" Keep one digit all the way." if t > 9 else ""), (f"s{k}t{i}", u), look=[f"s{k}n{i}", f"s{k}n0" if i == 1 else f"s{k}t{i - 1}"]))
        got.append(on[-1])
    return slots([f"{v} → ▢▢" for v in vs], "Add up the digits." + (" If that has two digits, add those up too." if any(sum(map(int, str(v))) > 9 for v in vs) else ""), got, dict(cols=max(len(str(v)) for v in vs), rows=rows, given=given, steps=walk, end=f"What is left is {got[0]}, and {got[1]}."))


def few_digits(r):
    """Two numbers whose digits add up to 9 at most."""
    out = [r.randrange(10000, 100000), r.randrange(1000, 10000)]
    t = [sum(map(int, str(v))) for v in out]
    return out if max(t) < 10 and min(t) > 5 and t[0] != t[1] else None


def wrong_digits(*vs):
    def j(f): return "|".join(str(f(sum(map(int, str(v))), v)) for v in vs)
    return {"stops at two digits": j(lambda s, v: s), "keeps the last digit": j(lambda s, v: s % 10), "the largest digit": j(lambda s, v: max(str(v))), "misses the last": j(lambda s, v: s - v % 10), "misses the first": j(lambda s, v: s - int(str(v)[0])), "counts the digits": j(lambda s, v: len(str(v))), "one off": j(lambda s, v: s % 9 + 1)}


# ---- decimals and fractions ------------------------------------------------------------------------------------------------------

def points(row, whole, after):
    """A decimal's squares: the point has a column of its own."""
    n = len(after)
    return [(f"{row}{n + 1 + i}", c) for i, c in enumerate(str(whole)[::-1])][::-1] + [(f"{row}{n}", ".")] + [(f"{row}{n - 1 - i}", c) for i, c in enumerate(after)]


PARTS = {1: "tenths", 2: "hundredths"}


def to_decimal(*fs):
    walk, rows, given, got = [], [], {}, []
    for k, (n, b) in enumerate(fs):
        z = len(str(b)) - 1
        whole, after = divmod(n, b)
        after = str(after).rjust(z, "0")
        rows += [dict(id=f"s{k}n", given=True, label=f"/{b}", **({} if not k else dict(gap=.4))), dict(id=f"s{k}z")]
        given.update({f"s{k}n{i + (i >= z)}": c for i, c in enumerate(str(n)[::-1])})
        p = points(f"s{k}z", whole, after)
        at = len(str(whole))
        lead = f" The empty place in front takes a 0." if len(str(n)) < z else ""
        walk.append(step(f"{b} has {z} zero{'' if z == 1 else 's'}: these are {PARTS[z]}, so {z} digit{' goes' if z == 1 else 's go'} after the point.{lead}", *p[at:]))
        walk.append(step(f"Every {b} of them make a whole. That is {whole}." if whole else f"There are fewer than {b} of them, so no wholes: write 0.", *p[:at]))
        got.append(f"{whole}.{after}")
    cols = max(int(k.split("z")[1]) for s in walk for k, _ in s["open"]) + 1
    return slots([f"{{{n}/{b}}}=▢▢▢▢▢" for n, b in fs], "Write each with a point.", got, dict(cols=cols, rows=rows, given=given, steps=walk, end=f"{got[0]} and {got[1]}."), signs=".")


def wrong_to_decimal(*fs):
    def j(f): return "|".join(f(n, b) for n, b in fs)
    return {"always one place": j(lambda n, b: f"{n / 10}"), "always two": j(lambda n, b: f"{n / 100}"), "drops the 0": j(lambda n, b: f"{n // b}.{n % b}"), "a point in front": j(lambda n, b: f"0.{n}"), "top point bottom": j(lambda n, b: f"{n}.{b}")}


def from_decimal(*ds):
    walk, rows, given, got, other = [], [], {}, [], []
    for k, d in enumerate(ds):
        whole, after = d.split(".")
        z, n = len(after), int(whole + after)
        b = 10 ** z
        rows += [dict(id=f"s{k}z", given=True, **({} if not k else dict(gap=.4))), dict(id=f"s{k}n", label="top"), dict(id=f"s{k}b", label="bottom")]
        given.update(points(f"s{k}z", whole, after))
        walk.append(step(f"{z} digit{'' if z == 1 else 's'} after the point: these are {PARTS[z]}, so the bottom is 1 and {z} zero{'' if z == 1 else 's'}.", *number(f"s{k}b", b)[::-1]))
        zero = " A 0 in front counts nothing." if whole == "0" else f" The {whole} is {int(whole) * b} of them." if whole != "0" else ""
        walk.append(step(f"Without the point it says how many {PARTS[z]} there are: {n}.{zero}", *number(f"s{k}n", n)[::-1]))
        got += [n, b]
        other += [n * 10, 100] if z == 1 else [n, b]
    out = slots([f"{d}={{▢▢▢▢/▢▢▢▢}}" for d in ds], "Write each as tenths or hundredths.", got, dict(cols=max(len(d) for d in ds), rows=rows, given=given, steps=walk, end=f"{got[0]}/{got[1]} and {got[2]}/{got[3]}."))
    return dict(out, also=["|".join(map(str, other))]) if other != got else out


def wrong_from_decimal(*ds):
    def j(f): return "|".join("|".join(map(str, f(*d.split(".")))) for d in ds)
    return {"loses the wholes": j(lambda w, a: (int(a), 10 ** len(a))), "always tenths": j(lambda w, a: (int(w + a), 10)), "always hundredths": j(lambda w, a: (int(w + a), 100)), "one over the other": j(lambda w, a: (w, a)), "loses the 0": j(lambda w, a: (int(w + a.lstrip("0")), 10 ** len(a.lstrip("0"))))}


def tens_and_hundreds(r):
    """One in tenths and one in hundredths with a 0 to keep, both with enough digits."""
    out = [(r.randrange(11, 1000), 10), (r.randrange(1, 10) * 100 + r.randrange(1, 10), 100)]
    r.shuffle(out)
    return out if out[0][0] % 10 and out[1][0] % 10 else None


def tenth_and_hundredth(r):
    """One in tenths and one in hundredths, with a 0 to keep."""
    a, b = r.randrange(11, 1000), r.randrange(1, 10)
    if a % 10 == 0:
        return None
    out = [(a, 10), (b, 100)]
    r.shuffle(out)
    return out


def with_point(r):
    f = tenth_and_hundredth(r)
    return f and [f"{n // b}.{str(n % b).rjust(len(str(b)) - 1, '0')}" for n, b in f]


def glance(*pairs):
    walk, signs = [], []
    for k, ((a, b), (c, d)) in enumerate(pairs):
        s, u = sign(a, c), sign(b, d)
        r = sign(a * d, c * b)
        which = "the first" if r == ">" else "the second"
        why = ("Equal bottoms: the parts are the same size, so more of them is more." if u == "=" else
               f"Equal tops: as many parts on each side. A smaller bottom means larger parts, so {which} is more." if s == "=" else
               f"{which.capitalize()} has more parts, and larger ones too.")
        walk.append(step(f"{'Next pair' if k else 'First pair'}: compare the tops, then the bottoms.", ("t2", s), ("b2", u), clear=["t", "b"], set={"t4": str(a), "t0": str(c), "b4": str(b), "b0": str(d)}, look=["t4", "t0", "b4", "b0"]))
        walk.append(step(why, (f"r{len(pairs) - 1 - k}", r)))
        signs.append(r)
    rows = [dict(id="t", only=[4, 2, 0]), dict(id="b", line=True, gap=.1, only=[4, 2, 0]), dict(id="r", label="signs", gap=.5, only=[3, 2, 1, 0])]
    p = [f"{{{a}/{b}}}▢▢{{{c}/{d}}}" for (a, b), (c, d) in pairs]
    return slots([f"{p[0]}  {p[1]}", f"{p[2]}  {p[3]}"], "Write < or > between each two fractions.", signs, dict(cols=5, rows=rows, given={}, steps=walk, end="A look at the tops and the bottoms settles each one."), signs="<>=")


def wrong_glance(*pairs):
    def by(f): return "|".join(sign(f(*x), f(*y)) for x, y in pairs)
    return {"the tops": by(lambda a, b: a), "the bottoms": by(lambda a, b: b), "added": by(lambda a, b: a + b), "the larger number": by(lambda a, b: max(a, b)), "smaller bottoms, else larger tops": "|".join("=" for _ in pairs),
            "top first, then bottom as numbers": by(lambda a, b: (a, b)), "bottom first, then top as numbers": by(lambda a, b: (b, a))}


def four_pairs(equal):
    """Pairs with equal bottoms, or with equal tops."""
    def pick(r):
        out = []
        for _ in range(4):
            e, (x, y) = r.randint(4, 9), r.sample(range(1, 10) if equal == "bottoms" else range(2, 10), 2)
            out.append(((x, e), (y, e)) if equal == "bottoms" else ((e, x), (e, y)))
        return out if len(set(out)) == 4 else None
    return pick


def four_kinds(r):
    def f(): return r.randint(1, 9), r.randint(2, 9)
    (a, b), c = f(), r.randint(1, 9)
    (e, g), h = f(), r.randint(2, 9)
    tops, bots = sorted(r.sample(range(1, 10), 2)), sorted(r.sample(range(2, 10), 2))
    t2, b2 = sorted(r.sample(range(1, 10), 2)), sorted(r.sample(range(2, 10), 2))
    out = [((a, b), (c, b)), ((e, g), (e, h)), ((tops[0], bots[1]), (tops[1], bots[0])), ((t2[1], b2[0]), (t2[0], b2[1]))]
    if a == c or g == h or any(n >= m for x in out for n, m in x):
        return None
    r.shuffle(out)
    return out


def count(line1, line2, v, w):
    lists, walk, got = [str(line1), str(line2)], [], []
    for k, d in enumerate((v, w)):
        at = [f"s{j}m{len(l) - 1 - i}" for j, l in enumerate(lists) for i, c in enumerate(l) if c == str(d)]
        walk.append(step(f"Go along both lines. Under each {d}, write one more than under the {d} before: 1, 2, 3 and so on.", *((sq, n) for n, sq in enumerate(at, 1)), clear=["s0m", "s1m"]))
        walk.append(step(f"The last one says how many {d}s there are.", (f"r{1 - k}", len(at)), look=at[-1:]))
        got.append(len(at))
    rows = [dict(id="s0d", given=True), dict(id="s0m", held=True), dict(id="s1d", given=True), dict(id="s1m", held=True), dict(id="r", line=True, gap=.3, only=[0, 1], label=f"{v}s, {w}s")]
    return slots([" ".join(l) for l in lists] + [f"{v}s: ▢▢  {w}s: ▢▢"], f"How many {v}s are there, and how many {w}s?", got, dict(cols=7, rows=rows, given=dict(number("s0d", line1) + number("s1d", line2)), steps=walk, end="Each one got its own number, so none is missed or counted twice."))


def wrong_count(l1, l2, v, w):
    n = [f"{l1}{l2}".count(str(d)) for d in (v, w)]
    return {"the first line": "|".join(str(str(l1).count(str(d))) for d in (v, w)), "swapped": f"{n[1]}|{n[0]}", "a missed one": f"{n[0] - 1}|{n[1]}", "one twice": f"{n[0] + 1}|{n[1]}"}


def two_lists(r):
    ds = r.sample("123456789", 4)
    l = ["".join(r.choice(ds) for _ in range(7)) for _ in range(2)]
    a, b = ds[:2]
    n = [(l[0] + l[1]).count(x) for x in (a, b)]
    return (int(l[0]), int(l[1]), int(a), int(b)) if 2 < min(n) and max(n) < 10 and n[0] != n[1] and all(x in l[1] for x in (a, b)) else None


# ---- subtracting: what must be added? ----------------------------------------------------------------------------------------------

def take_steps(x, y):
    """Column by column: what must be added to y's digit, and to the 1 on top, to end in x's digit."""
    out, k, long = [], 0, len(str(x - y))
    for i in range(len(str(x))):
        a, c = digit(y, i), digit(x, i)
        total = a + k
        have = total % 10
        over = have > c
        d, goal = (c - have) % 10, c + 10 * over
        start = f"{a} and the 1 on top make {total}" if k and a else "There is only the 1 on top" if k else ""
        if total == 10:
            say = f"{start}: put that ten on top of the next place. " + (f"Then {c} is still needed." if c else "Nothing more is needed here.")
        elif over:
            say = (f"{start}, which" if k else f"{have}") + f" can't go up to {c}. Go up to {goal} instead, {d} more, and put its ten on top as 1."
        elif not have:
            say = f"Nothing is taken here, so all {c} are left." if c else "0 from 0 leaves 0."
        else:
            say = (f"{start}. " if k else "") + f"From {have} up to {c} is {d}."
        k = int(total == 10 or over)
        if i < long:
            out.append(step(say, (f"r{i}", d), *([(f"k{i + 1}", 1)] if k else []), look=[f"a{i}", f"c{i}", f"k{i}"], col=i))
        elif i == long:
            out[-1]["say"] += " The places in front are used up."
    return out


def take_rows():
    return [dict(id="k", small=True), dict(id="a", given=True), dict(id="c", given=True), dict(id="r", line=True, gap=.15)]


def take(x, y):
    first = step(f"Set {y} under {x}, ones under ones. In each place, ask what goes from the lower digit up to the upper one.", *number("c", y))
    return problem(f"{x}−{y}", "Subtract.", x - y, dict(cols=len(str(x)), rows=take_rows(), given=dict(number("a", x)), steps=[first, *take_steps(x, y)], end=f"{x} − {y} = {x - y}.", answer="r"))


def wrong_take(x, y):
    n = len(str(x))
    return {"the smaller from the larger": columns(x, y, lambda i, a, b, two, c: (abs(a - b), 0)), "forgets the 1 on top": columns(x, y, lambda i, a, b, two, c: ((a - b) % 10, 0)),
            "always a 1 on top": columns(x, y, lambda i, a, b, two, c: ((a - b - (i > 0)) % 10, 0)), "lines up the front": abs(x - int(str(y).ljust(n, "0"))), "adds": x + y,
            "a 0 stays 0": columns(x, y, lambda i, a, b, two, c: (0, 0) if a == 0 else ((a - b - c) % 10, int(a - b - c < 0))), "stops the 1 at a 0": columns(x, y, lambda i, a, b, two, c: ((a - b - c) % 10, int(a < b)))}


def to_take(r):
    x = r.randrange(1000, 100000)
    y = r.randrange(100, x)
    return (x, y) if x - y > 9 and "0" in str(x)[1:-1] and sum(int(str(x)[::-1][i]) < digit(y, i) for i in range(len(str(x)))) >= 2 else None


def to_take_plain(r):
    """Every lower digit is at most the one above it, one of them is as large, and the lower number is shorter."""
    x = r.randrange(10000, 100000)
    y = int("".join(str(r.randint(0, int(c))) for c in str(x)[1:]))
    return (x, y) if y > 99 and "0" in str(x - y) and len(set(str(y))) > 2 else None


def wrong_take_plain(x, y):
    w = wrong_take(x, y)
    return {k: w[k] for k in ("always a 1 on top", "lines up the front", "adds")} | {"forgets the places in front": int(str(x - y)[-len(str(y)):]), "writes the lower digits": y}


def undone(board, a, sign_, b, v, why, end):
    """Finding a missing number: why another operation brings it back, and then that operation, which the player has."""
    return work(board, "What is missing?", v, [(sign_, b, why), ("=", v, {"+": "Add them.", "−": "Subtract.", "×": "Multiply.", "÷": "Divide."}[sign_])], end, given=[("", a)])


def undo_adding(y, z, front=True):
    return undone(f"?+{y}={z}" if front else f"{y}+?={z}", z, "−", y, z - y, f"{y} was put with it to make {z}. Take the {y} away again, and it is back.", f"{z - y} + {y} = {z}." if front else f"{y} + {z - y} = {z}.")


def undo_taking(y, z):
    return undone(f"?−{y}={z}", z, "+", y, z + y, f"{y} was taken from it, and {z} is left. Put the {y} back, and it is whole again.", f"{z + y} − {y} = {z}.")


def taken(x, z):
    return undone(f"{x}−?={z}", x, "−", z, x - z, f"{x} is what was taken and the {z} that is left. Without the {z}, only what was taken is there.", f"{x} − {x - z} = {z}.")


# ---- the same amount each time ----------------------------------------------------------------------------------------------------------

def falling(a, b, c):
    k = a - b
    return work([f"{a}, {b}, {c}, ?"], "It goes on the same way. What comes next?", c - k, [("step", k, f"{b} is less than {a}, so it goes down. By how much?"), ("next", c - k, f"Take the same {k} from {c}.")], f"{a}, {b}, {c}, {c - k}: down by {k} each time.")


def rising(a, b, c):
    k = b - a
    return work([f"{a}, {b}, {c}, ?"], "It goes on the same way. What comes next?", c + k, [("step", k, f"{b} is more than {a}, so it goes up. By how much?"), ("then", c, f"See if adding fits: {b} and {k} more is {c}, and that is what stands there."), ("next", c + k, f"So add {k} to {c} too.")], f"{a}, {b}, {c}, {c + k}: up by {k} each time.")


def rise(r):
    a, k = r.randrange(100, 2000), r.randrange(67, 900)
    return a, a + k, a + 2 * k


def fall(r):
    k = r.randrange(67, 900)
    a = r.randrange(3 * k + 100, 5000)
    return a, a - k, a - 2 * k


# ---- adding past the point ----------------------------------------------------------------------------------------------------------------

def equal_places(r):
    n = r.choice((1, 2))
    a, b = (r.randrange(10 ** n + 1, 10 ** (n + 2)) for _ in range(2))
    return [f"{v // 10 ** n}.{v % 10 ** n:0{n}}" for v in (a, b)] if a % 10 and b % 10 and a % 10 ** n + b % 10 ** n >= 10 ** n else None


def add_points(p, q):
    dp, dq = len(p.split(".")[1]) if "." in p else 0, len(q.split(".")[1]) if "." in q else 0
    n = max(dp, dq)
    from fractions import Fraction
    t = Fraction(p) + Fraction(q)
    whole = int(t)
    after = str(int((t - whole) * 10 ** n)).rjust(n, "0")
    def put(row, v, d):
        w, a = (v.split(".") + [""])[:2]
        full = [(f"{row}{n + 1 + i}", c) for i, c in enumerate(w[::-1])][::-1]
        return full + ([(f"{row}{n}", ".")] if d else []) + [(f"{row}{n - 1 - i}", c) for i, c in enumerate(a)]
    r = points("r", whole, after)
    at = len(str(whole))
    carry = int(Fraction("0." + (p.split(".") + ["0"])[1]) + Fraction("0." + (q.split(".") + ["0"])[1]))
    walk = [step("Set them point under point, so that tenths are under tenths and ones under ones.", *put("c", q, dq)),
            step("Add what is after the point, where an empty place counts 0." + (" Ten tenths make a whole, so a 1 goes on top of the ones." if carry else ""), *([(f"k{n + 1}", 1)] if carry else []), *r[at + 1:][::-1]),
            step("Bring the point straight down, and add the wholes" + (", with the 1 on top." if carry else "."), *r[at:at + 1], *r[:at][::-1])]
    rows = take_rows()
    cols = max(int(k[1:]) for k, _ in [*r, *put("a", p, dp), *put("c", q, dq)]) + 1
    return problem(f"{p}+{q}", "Add them.", f"{whole}.{after}", dict(cols=cols, rows=rows, given=dict(put("a", p, dp)), steps=walk, end=f"{p} + {q} = {whole}.{after}.", answer="r")) | dict(signs=".")


def wrong_points(p, q):
    from fractions import Fraction
    def cut_(v): return (v.split(".") + [""])[:2]
    (a, b), (c, d) = cut_(p), cut_(q)
    n = max(len(b), len(d))
    s = int(a + b) + int(c + d)
    return {"ones under ones as written": f"{s / 10 ** n:.{n}f}", "the two sides apart": f"{int(a) + int(c)}.{int(b or 0) + int(d or 0)}", "loses the 1": f"{int(a) + int(c)}.{str((int(b.ljust(n, '0') or 0) + int(d.ljust(n, '0') or 0)) % 10 ** n).rjust(n, '0')}"}


def point_sum(r):
    a, b = r.randrange(101, 9999), r.randrange(11, 999)
    if a % 10 == 0 or b % 10 == 0 or (a % 100) + 10 * (b % 10) < 100:
        return None
    out = [f"{a / 100:.2f}", f"{b / 10:.1f}"]
    r.shuffle(out)
    return out


# ---- rounding ----------------------------------------------------------------------------------------------------------------------------------

def up(i, *ns):
    u, rows, got = 10 ** i, [], []
    for n in ns:
        low = n // u * u
        rows += [("down", low, f"{n}: keep the digits as far as the {name_of(i)}s, and write 0s after them. That is just below it."), ("up", low + u, f"The next {name_of(i)} is one more, so add {u}.")]
        got.append(low + u)
    return work([f"{n} → ▢▢▢▢▢▢" for n in ns], f"Round each up to the next {name_of(i)}.", "|".join(map(str, got)), rows, f"{got[0]} and {got[1]}.")


def wrong_up(i, *ns):
    u = 10 ** i
    def j(f): return "|".join(str(f(n)) for n in ns)
    def lost(n):
        return n // u * u + u - 10 * u * (digit(n, i) == 9)
    return {"down": j(lambda n: n // u * u), "loses the 1": j(lost), "keeps the end": j(lambda n: n + u), "a place too low": j(lambda n: -(-n * 10 // u) * u // 10), "a place too high": j(lambda n: -(-n // (10 * u)) * 10 * u),
            "to the nearest": j(lambda n: (n + u // 2) // u * u)}


def to_round_up(r):
    i = r.choice((1, 2, 3))
    a, b = (r.randrange(10 ** (i + 1), 100000) for _ in range(2))
    return (i, a, b) if digit(a, i) == 9 and digit(b, i) != 9 and a % 10 ** i and b % 10 ** i else None


def round_(i, *ns):
    u, rows, got = 10 ** i, [], []
    for n in ns:
        d, low = digit(n, i - 1), n // u * u
        v = low + u * (d > 4)
        rows.append((str(n), v, f"In {n}, the digit after the {name_of(i)}s is {d}. " + (f"That is 5 or more, so go up to the next {name_of(i)}." if d > 4 else f"That is less than 5, so {n} is nearer to the {name_of(i)} below: write 0s.")))
        got.append(v)
    w = work([f"{n} → ▢▢▢▢▢▢" for n in ns], f"Round each to the nearest {name_of(i)}.", "|".join(map(str, got)), rows, f"{got[0]} and {got[1]}.")
    return w


def wrong_round(i, *ns):
    u = 10 ** i
    def j(f): return "|".join(str(f(n)) for n in ns)
    return {"always down": j(lambda n: n // u * u), "always up": j(lambda n: n // u * u + u), "keeps the end": j(lambda n: n + u * (digit(n, i - 1) > 4)), "a place too low": j(lambda n: (n + u // 20) // (u // 10) * (u // 10)),
            "a place too high": j(lambda n: (n + 5 * u) // (10 * u) * 10 * u), "by the last digit": j(lambda n: n // u * u + u * (n % 10 > 4)), "rounds and rounds": j(rolling(i)), "by its own digit": j(lambda n: n // u * u + u * (digit(n, i) > 4))}


def rolling(i):
    def f(n):
        for k in range(1, i + 1):
            n = (n + 5 * 10 ** (k - 1)) // 10 ** k * 10 ** k
        return n
    return f


def to_round(r):
    i = r.choice((2, 3))
    u = 10 ** i
    a = r.randrange(2, 90) * u + r.randrange(u // 2, u)
    b = r.randrange(2, 90) * u + 4 * u // 10 + r.randrange(5 * u // 100, u // 10)
    out = [a, b]
    r.shuffle(out)
    return (i, *out) if a % 10 < 5 or b % 10 > 4 else None


# ---- zeros behind a digit ---------------------------------------------------------------------------------------------------------

def zeros(*digits):
    """Each is a digit and how many places come after it."""
    rows = []
    for d, i in digits:
        rows.append((f"{d} {name_of(i)}s", d * 10 ** i, f"{'1 place comes' if i == 1 else f'{i} places come'} after the {name_of(i)}s. Write the {d}, and a 0 in {'that place' if i == 1 else 'each of them'}."))
    return slots([f"{d} {name_of(i)}s = ▢▢▢▢▢▢" for d, i in digits], "Write each as a number.", [d * 10 ** i for d, i in digits], work("", "", "", rows, "The 0s keep the digit in its place.")["walk"])


def wrong_zeros_behind(*digits):
    def by(f): return "|".join(str(f(d, i)) for d, i in digits)
    return {"no 0s": by(lambda d, i: d), "one 0 too few": by(lambda d, i: d * 10 ** (i - 1)), "one 0 too many": by(lambda d, i: d * 10 ** (i + 1)), "a 1 in front": by(lambda d, i: 10 ** i + d), "always two 0s": by(lambda d, i: d * 100)}


def three_places(r):
    places = [*r.sample((1, 2, 3), 2), *r.sample((4, 5), 1)]
    r.shuffle(places)
    return list(zip(r.sample(range(2, 10), 3), places))


# ---- points under each other, to add and to compare ------------------------------------------------------------------------------------

def points_under(p, q, x, y):
    """A sum, and two numbers to compare."""
    one, two = add_points(p, q), compare_points((x, y))
    a, b = one["walk"], two["walk"]
    rows = [*a["rows"], *(dict(row, gap=.4) for row in b["rows"])]
    walk = dict(cols=max(a["cols"], b["cols"]), rows=rows, given={**a["given"], **b["given"]}, steps=[*a["steps"], *b["steps"]], end=f"{p} + {q} = {one['answer']}, and {x} {two['answer']} {y}.")
    return slots([f"{p}+{q}=▢▢▢▢▢▢", *two["board"]], "Add the first two. Write <, > or = between the others.", [one["answer"], two["answer"]], walk, signs=".<>=")


def wrong_points_under(p, q, x, y):
    right = points_under(p, q, x, y)["answer"].split("|")
    return {**{how: f"{v}|{right[1]}" for how, v in wrong_points(p, q).items() if v != right[0]}, **{f"{how}, comparing": f"{right[0]}|{v}" for how, v in wrong_compare_points((x, y)).items() if how in ("without the point", "after the point as a number", "turned round", "the last digit") and v != right[1]}}


def sum_and_pair(places, kinds):
    def draw(r):
        p, pairs = places(r), decimal_pairs(r.choice(kinds))(r)
        if not p or not pairs:
            return None
        x, y = pairs[0]
        bad = wrong_compare_points((x, y))
        s = compare_points((x, y))["answer"]
        return (*p, x, y) if s != "=" and (bad["the longer one"] != s or bad["after the point as a number"] != s or bad["without the point"] != s) else None
    return draw


SKILLS = {
    "climb.2": (compare, [(83, 120), (1047, 985)], [(9, 14), (203, 98)], [(702, 1340), (560, 90), (88, 101)], other_lengths, but(wrong_compare, "how long they are")),
    "decide.4": (compare, [(4715, 4752), (306, 306)], [(54, 57), (81, 78), (32, 30)], [(618, 641), (990, 990), (7052, 7049)], same_start, wrong_compare),
    "worth.1": (worth, (4752, 7), (38, 3), (6094, 6), one_digit, wrong_worth),
    "apart.2": (apart, (4070,), (386,), (7205,), lambda r: (r.randrange(10000, 100000),), wrong_apart),
    "cut.1": (cut, ("times", [(4725, 100), (683, 10)]), ("times", [(68, 10), (350, 100)]), ("times", [(5046, 100), (7213, 1000)]), to_cut("times"), wrong_cut),
    "test.1": (ring, (2, 4713, 2086, 358, 6421), (2, 34, 71, 90, 53), (2, 218, 623, 847, 130), six_numbers(2), wrong_ring),
    "test.2": (ring, (5, 4715, 2086, 370, 5521), (5, 35, 52, 80, 91), (5, 215, 553, 847, 130), six_numbers(5), wrong_ring),
    "run.1": (add_digits, (4203, 512), (321, 504), (1610, 2133), few_digits, but(wrong_digits, "stops at two digits", "keeps the last digit")),
    "test.3": (ring, (3, 4713, 2086, 358, 6432), (3, 42, 71, 90, 53), (3, 213, 623, 846, 139), six_numbers(3), wrong_ring),
    "test.4": (ring, (9, 4716, 2089, 378, 6432), (9, 45, 39, 90, 53), (9, 216, 639, 846, 129), six_numbers(9), wrong_ring),
    "test.6": (ring, (4, 4716, 2086, 342, 6432), (4, 36, 54, 72, 50), (4, 316, 634, 848, 126), six_numbers(4), wrong_ring),
    "test.7": (ring, (7, 371, 286, 462, 517), (8, 96, 84, 72, 60), (7, 315, 427, 536, 603), six_numbers(7, 8, low=100, high=1000), wrong_ring),
    "todecimal.1": (to_decimal, [(347, 100), (52, 10)], [(31, 10), (245, 100)], [(618, 10), (206, 100)], tens_and_hundreds, wrong_to_decimal),
    "fromdecimal.1": (from_decimal, ["3.47", "0.5"], ["0.7", "0.31"], ["5.2", "2.06"], with_point, wrong_from_decimal),
    "settle.1": (glance, [((3, 8), (5, 8)), ((2, 3), (2, 5)), ((4, 7), (3, 9)), ((1, 9), (5, 6))], [((4, 5), (2, 5)), ((1, 3), (2, 3)), ((3, 4), (3, 8)), ((5, 9), (5, 7))], [((3, 5), (2, 6)), ((4, 9), (4, 6)), ((1, 8), (6, 8)), ((2, 9), (7, 8))], four_kinds, wrong_glance),
    "take.1": (take, (4785, 1362), (68, 25), (597, 47), to_take_plain, wrong_take_plain),
    "undo.1": (undo_adding, (1871, 4253), (25, 68), (47, 503), lambda r: (lambda p: p and (p[1], p[0]))(to_take(r)), lambda y, z: wrong_take(z, y)),
    "undo.2": (undo_taking, (57, 386), (25, 43), (178, 654), lambda r: (r.randrange(1000, 100000), r.randrange(1000, 100000)), lambda y, z: dict(wrong_sums(z, y), takes=abs(z - y))),
    "gone.1": (taken, (4253, 1871), (68, 25), (503, 47), to_take, wrong_take),
    "trend.1": (falling, (548, 491, 434), (90, 76, 62), (485, 425, 365), fall, lambda a, b, c: {"goes up": c + a - b, "stays": c, "takes the last number": a - c, "two times": c - 2 * (a - b), "the step": a - b, "adds the first": a - c + c}),
    "sum.2": (points_under, ("12.87", "3.45", "3.47", "3.74"), ("2.5", "1.8", "3.5", "7.1"), ("4.65", "3.72", "9.87", "12.05"), sum_and_pair(equal_places, ("wholes", "past")), wrong_points_under),
    "up.2": (up, (2, 4963, 7138), (1, 437, 82), (2, 2380, 914), to_round_up, wrong_up),
    "round.1": (round_, (2, 4963, 7138), (1, 47, 82), (2, 350, 2649), to_round, wrong_round),
    "tooshort.1": (too_short, [(37, 52), (5, 8)], [(3, 7), (4, 9)], [(61, 84), (209, 350)], short_ones, wrong_too_short),
    "testsix.1": (ring, (6, 474, 393, 258, 620), (6, 42, 51, 90, 64), (6, 216, 633, 846, 130), six_for_six, wrong_ring),
    "hundredths.1": (to_decimal, [(5, 100), (8, 100)], [(3, 100), (1, 100)], [(9, 100), (4, 100)], lambda r: [(n, 100) for n in r.sample(range(1, 10), 2)], but(wrong_to_decimal, "always two")),
    "sameparts.1": (glance, [((3, 8), (5, 8)), ((6, 7), (4, 7)), ((2, 9), (7, 9)), ((5, 6), (1, 6))], [((4, 5), (2, 5)), ((1, 3), (2, 3)), ((3, 4), (1, 4)), ((2, 7), (5, 7))], [((3, 5), (4, 5)), ((8, 9), (4, 9)), ((1, 8), (6, 8)), ((5, 7), (2, 7))], four_pairs("bottoms"), lambda *pairs: {"fewer is more": "|".join(sign(y[0], x[0]) for x, y in pairs), "only the bottoms": "|".join("=" for _ in pairs), "the first": "|".join(">" for _ in pairs), "the second": "|".join("<" for _ in pairs)}),
    "samecount.1": (glance, [((2, 3), (2, 5)), ((4, 9), (4, 6)), ((5, 8), (5, 9)), ((3, 7), (3, 4))], [((1, 2), (1, 3)), ((3, 8), (3, 4)), ((2, 9), (2, 5)), ((5, 6), (5, 7))], [((4, 7), (4, 5)), ((6, 8), (6, 9)), ((1, 5), (1, 4)), ((3, 6), (3, 5))], four_pairs("tops"), lambda *pairs: {"the larger bottom": "|".join(sign(x[1], y[1]) for x, y in pairs), "only the tops": "|".join("=" for _ in pairs), "the first": "|".join(">" for _ in pairs), "the second": "|".join("<" for _ in pairs)}),
    "borrow.1": (take, (4253, 1871), (62, 25), (503, 47), to_take, wrong_take),
    "addend.1": (lambda y, z: undo_adding(y, z, False), (2684, 6351), (34, 79), (58, 604), lambda r: (lambda p: p and (p[1], p[0]))(to_take(r)), lambda y, z: wrong_take(z, y)),
    "grow.1": (rising, (348, 405, 462), (30, 44, 58), (185, 245, 305), rise, lambda a, b, c: {"goes down": c - b + a, "two times": c + 2 * (b - a), "the step": b - a, "adds the last two": b + c, "all the steps again": c + c - a, "carries nothing": wrong_sums(c, b - a)["carries nothing"]}),
    "padpoint.1": (points_under, ("12.8", "3.47", "3.4", "3.47"), ("2.5", "1.35", "1.3", "1.29"), ("4.65", "3.7", "7.2", "7.20"), sum_and_pair(point_sum, ("pad",)), wrong_points_under),
    "cut.2": (cut, ("left", [(4725, 100), (683, 10)]), ("left", [(68, 10), (350, 100)]), ("left", [(5046, 100), (7213, 1000)]), to_cut("left"), wrong_cut),
    "count.1": (count, (3743713, 7373417, 7, 4), (1221212, 2112221, 1, 2), (5895585, 9558899, 8, 9), two_lists, wrong_count),
    "zeros.1": (zeros, [(4, 2), (7, 1)], [(3, 1), (5, 2)], [(6, 3), (2, 2)], three_places, wrong_zeros_behind),
    "run.2": (add_digits, (4725, 938), (76, 58), (647, 2985), lambda r: (r.randrange(10000, 100000), r.randrange(1000, 10000)), wrong_digits),
    "nowholes.1": (to_decimal, [(7, 10), (31, 100)], [(3, 10), (9, 10)], [(64, 100), (8, 10)], lambda r: (lambda p: p if r.random() < .5 else p[::-1])([(r.randrange(1, 10), 10), (r.randrange(1, 10) * 10 + r.randrange(1, 10), 100)]), but(wrong_to_decimal, "drops the 0", "a point in front")),
}
