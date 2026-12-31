"""Problems about dividing by longer numbers, factors, common divisors, fractions, expressions, patterns and units. Made as
lessons.py says. A step that uses a skill the player has says why it is taken and leaves the doing to them."""
from math import gcd, lcm

from lessons import slots, work
from lessons_digits import digit, taken, undo_adding, undo_taking
from lessons_products import shared_by, undo_sharing, undo_times


def joined(vs):
    return "|".join(map(str, vs))


def shown(rows, end, given=()):
    """The walk of a problem whose answer is in slots."""
    return {k: v for k, v in work("", "", "", rows, end, given)["walk"].items() if k != "answer"}


def F(a, b):
    return f"{{{a}/{b}}}"


# ---- dividing by a longer number --------------------------------------------------------------------------------------------------

def tries(n, d):
    """The guesses the program makes for how often d fits in n, less than ten times: from the first digits, then one fewer."""
    e = len(str(d)) - 1
    h, first = n // 10 ** (e + 1), int(str(d)[0])
    g = (10 * h + digit(n, e)) // first if h < first else 9
    return list(range(g, n // d - 1, -1))


def first_guess(n, d):
    e = len(str(d)) - 1
    front, first = n // 10 ** e, int(str(d)[0])
    if front // 10 < first:
        return f"How many {d}s fit in {n}? Guess from the first digits: {first} fits in {front} {front // first} time{'' if front // first == 1 else 's'}."
    return f"How many {d}s fit in {n}? {first} fits in {front} ten times or more, but one digit goes up to 9: guess 9."


def attempts(n, d, gs, guess=True):
    rows = []
    for k, g in enumerate(gs):
        if k:
            rows.append(("guess", g, f"{(g + 1) * d} is past {n}, so {g + 1} is too many. Try one fewer."))
        elif guess:
            rows.append(("guess", g, first_guess(n, d)))
        rows.append((f"×{g}", g * d, f"Try it: how much is {g} times {d}?"))
    g = gs[-1]
    rows.append(("left", n - g * d, f"{g * d} isn't past {n}, so {g} times fits. Take it from {n} to see what is left."))
    return rows


def once(n, d):
    q, left = divmod(n, d)
    return slots([f"{n}÷{d}", "=▢▢ left ▢▢▢▢"], "How many times does it fit, and how much is left?", [q, left], shown(attempts(n, d, tries(n, d)), f"{n} is {q} times {d}, and {left} more."))


def wrong_once(n, d):
    q, left = divmod(n, d)
    g = tries(n, d)[0]
    return {"the first guess": f"{g}|{abs(n - g * d)}", "one too few": f"{q - 1}|{left + d}", "nothing left": f"{q}|0"}


def good_guess(n, d):
    q, left = divmod(n, d)
    return slots([f"{n}÷{d}", f"{d}×{q}={q * d}", "=▢▢ left ▢▢▢▢"], f"{q} times fits, and one more would be too many. How much is left?", [q, left],
                 shown([("times", q, f"{q * d} isn't past {n}, so {q} is how many times it fits."), ("left", left, f"Take {q * d} from {n}. What is left is less than {d}, so no more fit.")], f"{n} is {q} times {d}, and {left} more."))


def too_big(n, d):
    q, left = divmod(n, d)
    return slots([f"{n}÷{d}", f"{d}×{q + 1}={(q + 1) * d}", "=▢▢ left ▢▢▢▢"], f"Someone tried {q + 1}. How many times does it fit, and how much is left?", [q, left],
                 shown([("times", q, f"{(q + 1) * d} is past {n}, so {q + 1} is too many. Try one fewer."), (f"×{q}", q * d, f"How much is {q} times {d}?"), ("left", left, f"That fits. Take it from {n} to see what is left.")], f"{n} is {q} times {d}, and {left} more."))


def try_guess(d, *gn):
    rows, got = [], []
    for g, n in gn:
        ok = g * d <= n
        rows += [(f"{g}×{d}", g * d, f"To see if {d} goes into {n} {g} times, find {g} times {d}."), ("fits?", "✓" if ok else "×", f"{g * d} is {'not ' if ok else ''}past {n}, so {g} times {'fits' if ok else 'is too many'}.")]
        got += [g * d, "✓" if ok else "×"]
    return slots([x for g, n in gn for x in (f"{g} times {d} in {n}?", "▢▢▢▢▢ ▢▢")], "Multiply to try each guess. Then write ✓ if it fits, or × if it is too many.", got, shown(rows, "A guess fits when it doesn't go past the number."), signs="✓×")


def wrong_try(d, *gn):
    return {"all fit": joined(x for g, n in gn for x in (g * d, "✓")), "none fit": joined(x for g, n in gn for x in (g * d, "×")), "turned round": joined(x for g, n in gn for x in (g * d, "×" if g * d <= n else "✓")), "adds": joined(x for g, n in gn for x in (g + d, "✓"))}


def two_tries(r):
    d = r.randrange(102, 999)
    out = []
    for up in (0, 1):
        g = r.randint(4, 9)
        out.append((g, g * d - r.randrange(1, 60) if up else g * d + r.randrange(1, 60)))
    r.shuffle(out)
    return (d, *out) if out[0][0] != out[1][0] else None


def bring_down(d, *vx):
    rows, got, board = [], [], [f"÷{d}"]
    for v, x in vx:
        n = 10 * v + x
        q, left = divmod(n, d)
        rows.append(("now", n, f"{v} is left. Bring the {x} down beside it: that makes {n}."))
        rows += attempts(n, d, tries(n, d)) if q else [("times", 0, f"{n} is less than {d}, so it doesn't fit even once: write 0."), ("left", left, "Then all of it is left.")]
        got += [q, left]
        board += [f"{v} left, then {x}:", "▢▢ left ▢▢▢"]
    return slots(board, f"Bring the digit down beside what is left. How many {d}s fit now, and how much is left?", got, shown(rows, "Every digit brought down gets one digit of the answer, even if it is 0."))


def wrong_bring(d, *vx):
    return {"forgets the digit": joined(y for v, x in vx for y in divmod(v, d)), "adds the digit": joined(y for v, x in vx for y in divmod(v + x, d)), "swaps": joined(y for v, x in vx for y in divmod(10 * v + x, d)[::-1])}


def two_downs(r):
    d = r.randrange(23, 99)
    if d % 10 == 0:
        return None
    low, high = r.randrange(1, d // 10), r.randrange(d // 10 + 1, d)
    out = [(low, r.randrange(10)), (high, r.randrange(10))]
    r.shuffle(out)
    return (d, *out)


def long_rows(n, d, skip=0):
    """A row for each number the work meets: what is brought down, the guess, what it comes to, and what is left."""
    s, left, rows, q = str(n), 0, [], ""
    start = next(i for i in range(1, len(s) + 1) if int(s[:i]) >= d)
    for i in range(start, len(s) + 1):
        have = int(s[:start]) if i == start else 10 * left + int(s[i - 1])
        f, after = divmod(have, d)
        if i - start >= skip:
            if i == start:
                rows.append(("in", have, f"{d} doesn't fit in fewer digits, so begin with {have}."))
            else:
                rows.append(("in", have, f"Bring down the {s[i - 1]} beside the {left} left."))
            if f:
                rows.append((f"×{f}", f * d, f"{d} fits {f} time{'' if f == 1 else 's'} in {have}. How much is that?" if tries(have, d)[0] == f else f"Guess from the first digits, and go one fewer while it is too many: {d} fits {f} time{'' if f == 1 else 's'}. How much is that?"))
                rows.append(("left", after, "Take it away to see what is left."))
            else:
                rows.append(("times", 0, f"{d} doesn't fit in {have}, so this place gets a 0 and everything is left."))
        left, q = after, q + str(f)
    rows.append(("answer", int(q), "Put the digits together in order: they say how many times it fits."))
    return rows


def divide_long(n, d):
    q, left = divmod(n, d)
    return slots([f"{n}÷{d}", "=▢▢▢▢ left ▢▢▢"], "Divide. How much is left?", [q, left], shown(long_rows(n, d), f"{n} is {q} times {d}, and {left} more."))


def go_on(n, d):
    q, left = divmod(n, d)
    a = n // 10
    return slots([f"{n}÷{d}", f"{a}: {a // d} left {a % d}", "=▢▢▢▢ left ▢▢▢"], "All but the last digit is done. Finish it.", [q, left], shown(long_rows(n, d, len(str(q)) - 1), f"{n} is {q} times {d}, and {left} more."))


def wrong_long(n, d):
    q, left = divmod(n, d)
    return {"stops early": f"{n // 10 // d}|{n // 10 % d}", "loses a 0": f"{str(q).replace('0', '')}|{left}", "one too few": f"{q - 1}|{left + d}", "nothing left": f"{q}|0"}


def to_divide_long(r):
    d = r.randrange(23, 99)
    q = r.choice((r.randint(1, 9) * 100 + r.randint(1, 9), r.randint(1, 9) * 100 + r.randint(1, 9) * 10 + r.randint(1, 9)))
    n = d * q + r.randrange(1, d)
    return (n, d) if d % 10 else None


# ---- factors and primes -----------------------------------------------------------------------------------------------------------

def try_factor(*nk):
    rows, got = [], []
    for n, k in nk:
        far, ok = k * k > n, n % k == 0
        mark = ">" if far else "✓" if ok else "×"
        rows.append((f"{k}×{k}", k * k, f"{k} in {n}: first see if {k} is worth trying, by finding {k} times {k}."))
        rows.append(("so", mark, f"{k * k} is past {n}, so a partner of {k} would be smaller than {k}, and would have come up before. Stop: write >." if far else f"{k * k} isn't past {n}, so test {k}: {n} is {'' if ok else 'not '}a multiple of {k}."))
        got += [k * k, mark]
    return slots([x for n, k in nk for x in (f"{k} in {n}:", f"{k}×{k}=▢▢▢  ▢▢")], "Multiply. Then write > if that is past the number, and otherwise ✓ for a factor or × for none.", got, shown(rows, "Past the square there is nothing new to find."), signs="✓×>")


def wrong_factor(*nk):
    return {"never stops": joined(x for n, k in nk for x in (k * k, "✓" if n % k == 0 else "×")), "doubles": joined(x for n, k in nk for x in (2 * k, "✓" if n % k == 0 else "×")), "all": joined(x for n, k in nk for x in (k * k, "✓"))}


def three_factors(r):
    ks = r.sample((3, 5, 7, 8, 9), 3)
    out = [(ks[0] * r.randrange(ks[0], 100 // ks[0] + 1), ks[0]), (r.randrange(ks[1] ** 2 + 1, 100), ks[1]), (r.randrange(2, ks[2]) * ks[2], ks[2])]
    if out[1][0] % ks[1] == 0:
        return None
    r.shuffle(out)
    return out


def next_factor(n, k):
    return next(j for j in range(k + 1, n + 1) if n % j == 0)


def go_past(*nk):
    rows, got = [], []
    for n, k in nk:
        f = next_factor(n, k)
        tried = list(range(k + 1, f))
        rows.append((f"{n}:", f, f"{k} isn't a factor of {n}, so go on to the next number. " + (f"{' and '.join(map(str, tried))} {'is' if len(tried) == 1 else 'are'} no factor{'' if len(tried) == 1 else 's'} either, and {f} is." if tried else f"{f} is a factor.")))
        got.append(f)
    return slots([f"{n}: not {k}, but ▢▢" for n, k in nk], "Go on from the number that isn't a factor. Which is the next one that is?", got, shown(rows, "Nothing between them divides it."))


def wrong_past(*nk):
    return {"the next number": joined(k + 1 for _, k in nk), "the partner": joined(n // next_factor(n, k) for n, k in nk), "the first factor": joined(next_factor(n, 1) for n, _ in nk)}


def two_past(r):
    out = []
    for _ in range(3):
        n, k = r.randrange(24, 100), r.randint(2, 7)
        if n % k == 0:
            return None
        f = next_factor(n, k)
        if f > 9 or f * f > n:
            return None
        out.append((n, k))
    return out if len({n for n, _ in out}) == 3 and any(next_factor(n, k) > k + 1 for n, k in out) else None


def next_pair(*nk):
    rows, got = [], []
    for n, k in nk:
        f = next_factor(n, k)
        rows += [(f"{n}:", f, f"Keep {k}×{n // k}, and go on from {k}. The next number that divides {n} is {f}."), ("with", n // f, f"Divide {n} by {f} to find its partner.")]
        got += [f, n // f]
    return slots([x for n, k in nk for x in (f"{n}={k}×{n // k}", "=▢▢×▢▢")], "Go on from the first number of each pair. What is the next pair?", got, shown(rows, "Each factor brings its partner with it."))


def two_pairs(r):
    out = []
    for _ in range(2):
        n, k = r.randrange(24, 100), r.randint(2, 7)
        if n % k or next_factor(n, k) ** 2 > n:
            return None
        out.append((n, k))
    return out if out[0][0] != out[1][0] and any(next_factor(n, k) > k + 1 for n, k in out) else None


def pairs_of(n):
    return [(k, n // k) for k in range(1, n) if n % k == 0 and k * k <= n]


def factor_pairs(n):
    ps, ks = pairs_of(n), []
    rows = [("1×", n, f"1 goes into every number, so begin with 1 and {n}.")]
    stop = next(k for k in range(2, n) if k * k > n)
    skipped = []
    for k in range(2, stop):
        if n % k:
            skipped.append(k)
            continue
        no = f"{' and '.join(map(str, skipped))} do{'es' if len(skipped) == 1 else ''}n't divide {n}. " if skipped else ""
        rows.append((f"{k}×", n // k, f"{no}{k} does: divide to find its partner."))
        skipped = []
    no = f"{' and '.join(map(str, skipped))} do{'es' if len(skipped) == 1 else ''}n't divide it, and " if skipped else ""
    end = f"{no}{stop} times {stop} is past {n}: any factor from here on is a partner already found."
    return slots([f"{n}=", "▢▢×▢▢  ▢▢×▢▢", "▢▢×▢▢  ▢▢×▢▢", "▢▢×▢▢  ▢▢×▢▢"], "Find every pair of numbers that multiply to it. Leave the other places empty.", [x for p in ps for x in p], shown(rows, end[:1].upper() + end[1:]), spare=True)


def wrong_pairs(n):
    ps = pairs_of(n)
    return {"forgets 1": joined(x for p in ps[1:] for x in p), "stops at 5": joined(x for p in ps if p[0] <= 5 for x in p), "misses the last": joined(x for p in ps[:-1] for x in p)}


def first_prime(*nk):
    """Which of the primes after k, up to 7, is the first to divide n; 0 where none does."""
    rows, got = [], []
    for n, k in nk:
        go = [p for p in (3, 5, 7) if p > k]
        f = next((p for p in go if n % p == 0), 0)
        no = [p for p in go if n % p and (not f or p < f)]
        said = f"{' and '.join(map(str, no))} do{'es' if len(no) == 1 else ''}n't go into it" if no else ""
        rows.append((f"{n}:", f, f"{k} doesn't go into {n}, so try the next prime, {go[0]}{' and so on' if len(go) > 1 else ''}. " + (f"{said}, but {f} does." if f and no else f"{f} goes into it." if f else f"{said}: write 0.")))
        got.append(f)
    return slots([f"{n}: not {k}, ▢▢" for n, k in nk], "Try the primes after it, up to 7. Which is the first that divides the number? Write 0 if none does.", got, shown(rows, "Only primes need trying: a multiple of one that failed fails too."))


def wrong_first(*nk):
    def j(f): return joined(f(n, k) for n, k in nk)
    return {"the next prime": j(lambda n, k: {2: 3, 3: 5, 5: 7}[k]), "the last one": j(lambda n, k: next((p for p in (7, 5, 3) if p > k and n % p == 0), 0)), "none": j(lambda n, k: 0), "the last digit": j(lambda n, k: next((p for p in (3, 5, 7) if p > k and n % 10 % p == 0), 0))}


def after_prime(r):
    out = [(r.randrange(101, 1000), r.choice((2, 2, 3))) for _ in range(3)]
    if any(n % k == 0 for n, k in out):
        return None
    got = [next((p for p in (3, 5, 7) if p > k and n % p == 0), 0) for n, k in out]
    return out if 0 in got and 7 in got and len(set(got)) == 3 else None


def is_prime(n):
    return n > 1 and all(n % p for p in range(2, n) if p * p <= n)


def primes(*ns):
    rows = []
    for n in ns:
        p = next((p for p in (2, 3, 5, 7) if n % p == 0 and n != p), 0)
        rows.append((f"{n}", "×" if p else "✓", f"{n}: {p} goes into it, so it isn't prime." if p else f"{n}: 2, 3, 5 and 7 don't go into it. " + ("The next prime is 11, and 11 times 11 is past it, so it is prime." if n == ns[0] or n == [m for m in ns if is_prime(m)][0] else "It is prime.")))
    right = [n for n in ns if is_prime(n)]
    return dict(slots([f"{a}   {b}" for a, b in zip(ns[::2], ns[1::2])], "Tap every prime number, to ring it.", right, shown(rows, "The ones with a ✓ are prime.")), ring=True)


def wrong_primes(*ns):
    def by(f): return joined(n for n in ns if f(n))
    return {"every odd one": by(lambda n: n % 2), "tries 2 and 5": by(lambda n: n % 2 and n % 5), "tries 2, 3 and 5": by(lambda n: n % 2 and n % 3 and n % 5), "all": by(lambda n: 1), "ends in a prime": by(lambda n: n % 10 in (2, 3, 5, 7))}


def six_for_primes(r):
    p = r.sample([n for n in range(11, 100) if is_prime(n)], r.randint(2, 3))
    out = [*p, r.choice((49, 77, 91)), r.choice([n for n in range(21, 100, 6) if n % 5]), *r.sample([n for n in range(11, 100) if not is_prime(n)], 4 - len(p))]
    r.shuffle(out)
    return out if len(set(out)) == 6 else None


# ---- the greatest common divisor and the least common multiple ---------------------------------------------------------------------

def gcd_rows(x, y):
    rows = []
    while y:
        left = x % y
        rows.append((f"{x}÷{y}", left, f"What goes into {x} and {y} also goes into what is left when {x} is divided by {y}. How much is left?" if not rows else f"Now do the same with {x} and {y}. How much is left?"))
        x, y = y, left
    return rows, x


def common_divisor(x, y):
    rows, g = gcd_rows(x, y)
    return work([f"{x}  {y}"], "What is the largest number that goes into both?", g, [*rows, ("largest", g, f"Nothing is left, so {g}, the last number divided by, goes into both.")], f"{g} is the greatest common divisor of {x} and {y}.")


def wrong_gcd(x, y):
    g = gcd(x, y)
    return {"what is left first": x % y, "the difference": x - y, "a smaller one": next(k for k in range(2, x) if g % k == 0), "one": 1, "the smaller": y}


def two_for_gcd(r):
    g, a, b = r.randrange(12, 40), r.randrange(5, 20), r.randrange(3, 15)
    return (g * a, g * b) if a > b and gcd(a, b) == 1 and len(gcd_rows(g * a, g * b)[0]) == 3 else None


def common_multiple(x, y):
    g = gcd(x, y)
    return work([f"{x}  {y}"], "What is the smallest number that both go into?", lcm(x, y), [("both", g, f"Find the largest number that goes into both {x} and {y}."), (f"÷{g}", x // g, f"{y} already holds that {g}. Divide {x} by it, to see what {x} still needs."), (f"×{y}", lcm(x, y), f"Multiply that by {y}: now it holds all of both.")], f"{lcm(x, y)} is the least common multiple of {x} and {y}.")


def wrong_lcm(x, y):
    return {"their product": x * y, "the common divisor": gcd(x, y), "the larger": max(x, y), "twice too much": 2 * lcm(x, y), "added": x + y}


def two_for_lcm(r):
    g, a, b = r.randrange(6, 30), r.randrange(3, 15), r.randrange(3, 15)
    return (g * a, g * b) if a > b and gcd(a, b) == 1 else None


# ---- fractions in lowest terms -------------------------------------------------------------------------------------------------------

UP = {2: 3, 3: 5, 5: 7}


def divided(a, b, start=2, only=None):
    """The program's way to lowest terms: each prime as often as it goes, and then the greatest common divisor. Rows of the top and the bottom."""
    rows, k = [], start
    ks = [only] if only else [p for p in (2, 3, 5, 7) if p >= start]
    for k in ks:
        while a % k == 0 and b % k == 0 and a > 1:
            again = rows and rows[-1][2].split()[0] == str(k) or rows and rows[-1][2].startswith("Again")
            say = f"Again: {k} still goes into both {a} and {b}." if again else f"{k} goes into both {a} and {b}."
            a, b = a // k, b // k
            rows += [("top", a, f"{say} Divide the top by {k}."), ("bottom", b, f"Divide the bottom by {k} as well, so the amount stays the same.")]
    g = gcd(a, b)
    if g > 1 and not only:
        rows.append(("both", g, f"2, 3, 5 and 7 don't go into both {a} and {b} now. Something larger still may, so find their greatest common divisor."))
        a, b = a // g, b // g
        rows += [("top", a, f"Divide the top by {g}."), ("bottom", b, f"Divide the bottom by {g}.")]
    return rows, a, b


def lowest_problem(board, ask, a, b, rows=(), **k):
    more, p, q = divided(a, b, **k)
    return slots([board, "={▢▢▢/▢▢▢}"], ask, [p, q], shown([*rows, *more], f"Nothing but 1 goes into both now: {p}/{q}." if not k.get("only") else f"{k['only']} doesn't go into both any more: {p}/{q}."))


def lowest(a, b):
    return lowest_problem(F(a, b), "Write it with the smallest numbers it can have.", a, b)


def wrong_lowest(a, b):
    out = {"unchanged": f"{a}|{b}"}
    x, y = a, b
    for k in (2, 3, 5, 7):
        if x % k == 0 and y % k == 0:
            x, y = x // k, y // k
            if gcd(x, y) > 1:
                out[f"stops after {k}"] = f"{x}|{y}"
    x, y = a, b
    for k in (2, 3, 5, 7):
        while x % k == 0 and y % k == 0:
            x, y = x // k, y // k
    if gcd(x, y) > 1:
        out["only small primes"] = f"{x}|{y}"
    out["takes the same from both"] = f"1|{b - a + 1}"
    return out


def to_lower(r):
    p, q, g = r.choice((2, 3, 5, 7)), r.choice((2, 3, 5, 7)), r.choice((11, 13))
    a, b = r.randrange(1, 9), r.randrange(2, 14)
    n, m = a * p * q * g, b * p * q * g
    return (n, m) if a < b and gcd(a, b) == 1 and p <= q and m < 1000 and (p != 5 or q != 5) and not (n % 10 == 0 and m % 10 == 0) else None


def lowest_zeros(a, b):
    z = 0
    while a % 10 == 0 and b % 10 == 0:
        a, b, z = a // 10, b // 10, z + 1
    t = 10 ** z
    return lowest_problem(F(a * t, b * t), "Write it with the smallest numbers it can have.", a, b, [("top", a, f"Both end in { {1: 'a 0', 2: 'two 0s', 3: 'three 0s'}[z] }, so {t} goes into both. Cross {'one' if z == 1 else 'them'} off the top."), ("bottom", b, "Cross as many off the bottom.")])


def wrong_zeros(a, b):
    out = wrong_lowest(a, b)
    x, y = a, b
    while x % 10 == 0 and y % 10 == 0:
        x, y = x // 10, y // 10
    out["only the 0s"] = f"{x}|{y}"
    return {k: v for k, v in out.items() if k != "only small primes" or gcd(x, y) > 1}


def with_zeros(r):
    t, p = r.choice((10, 100)), r.choice((2, 3, 6, 7, 9, 12, 14))
    a, b = r.randrange(1, 9), r.randrange(2, 14)
    n, m = a * p, b * p
    return (n * t, m * t) if a < b and gcd(a, b) == 1 and (n % 10 or m % 10) and n * t < 1000 and m * t < 10000 else None


def by_the_largest(a, b):
    g = gcd(a, b)
    return slots([F(a, b), f"{g} goes into both", "={▢▢▢/▢▢▢}"], f"{g} is their greatest common divisor. Write the fraction with the smallest numbers.", [a // g, b // g],
                 shown([("top", a // g, f"Divide the top by {g}."), ("bottom", b // g, f"Divide the bottom by {g} too, so the amount stays the same.")], f"{a}/{b} = {a // g}/{b // g}. Nothing larger went into both, so nothing is left to divide by."))


def no_small(a, b):
    g = gcd(a, b)
    rows, _ = gcd_rows(b, a)
    return slots([F(a, b), "={▢▢▢/▢▢▢}"], "2, 3, 5 and 7 don't go into both. Something larger does. Write it with the smallest numbers.", [a // g, b // g],
                 shown([*rows, ("top", a // g, f"Nothing is left, so {g} goes into both. Divide the top by it."), ("bottom", b // g, f"Divide the bottom by {g}.")], f"{a}/{b} = {a // g}/{b // g}."))


def to_find_large(r):
    g, a, b = r.choice((11, 13, 17, 19, 23)), r.randrange(2, 12), r.randrange(3, 20)
    return (g * a, g * b) if a < b and gcd(a, b) == 1 else None


def goes_into_both(k, *fs):
    rows = [(f"{a}/{b}", "✓" if a % k == 0 and b % k == 0 else "×", f"{k} goes into {a}. " + (f"It goes into {b} too, so both can be divided by it." if b % k == 0 else f"It doesn't go into {b}, so the bottom can't be divided.") if a % k == 0 else f"{k} doesn't go into the top, {a}, so there is no need to look at the bottom.") for a, b in fs]
    marks = [r[1] for r in rows]
    f = [f"{F(a, b)} ▢▢" for a, b in fs]
    return slots([f"{f[0]}  {f[1]}", f"{f[2]}  {f[3]}"], f"Can the top and the bottom both be divided by {k}? Write ✓ or ×.", marks, shown(rows, "It has to go into both, or the amount would change."), signs="✓×")


def wrong_both(k, *fs):
    def j(f): return joined("✓" if f(a, b) else "×" for a, b in fs)
    return {"the top only": j(lambda a, b: a % k == 0), "the bottom only": j(lambda a, b: b % k == 0), "either": j(lambda a, b: a % k == 0 or b % k == 0), "last digits": j(lambda a, b: a % 10 % k == 0 and b % 10 % k == 0), "all": j(lambda a, b: 1), "none": j(lambda a, b: 0)}


def four_for_both(r):
    k = r.choice((3, 5, 7))
    def yes(): return k * r.randrange(5, 60)
    def no():
        v = r.randrange(20, 300)
        return v + 1 if v % k == 0 else v
    out = [(yes(), yes()), (yes(), yes()) if r.random() < .5 else (no(), no()), (yes(), no()), (no(), yes())]
    r.shuffle(out)
    return (k, *out)


def worth_trying(*fs):
    rows, got = [], []
    for a, b in fs:
        f = next((p for p in (3, 5, 7) if a % p == 0), 0)
        no = [p for p in (3, 5, 7) if a % p and (not f or p < f)]
        said = f"{', '.join(map(str, no))} do{'es' if len(no) == 1 else ''}n't go into {a}"
        rows.append((f"{a}/{b}", f, (f"{said}, so {'it is' if len(no) == 1 else 'they are'} out without a look at the bottom. " if no and f else "") + (f"{f} goes into {a}, so {f} is worth trying on {b}." if f else f"{said}, so none of them can go into both: write 0.")))
        got.append(f)
    f = [f"{F(a, b)} ▢▢" for a, b in fs]
    return slots([f"{f[0]}  {f[1]}", f"{f[2]}  {f[3]}"], "Test the top. Which of 3, 5 and 7 is the first worth trying on the bottom too? Write 0 for none.", got, shown(rows, "A number that doesn't go into the top can't go into both."))


def wrong_worth_trying(*fs):
    def j(f): return joined(f(a, b) for a, b in fs)
    def first(*vs): return next((p for p in (3, 5, 7) if all(v % p == 0 for v in vs)), 0)
    return {"tests the bottom": j(lambda a, b: first(b)), "always 3": j(lambda a, b: 3), "last digit": j(lambda a, b: first(a % 10)), "both at once": j(first)}


def four_tops(r):
    out = []
    for f in (3, 5, 7, 0):
        a = next(v for v in iter(lambda: r.randrange(20, 300), None) if next((p for p in (3, 5, 7) if v % p == 0), 0) == f)
        out.append((a, r.randrange(20, 300)))
    r.shuffle(out)
    return out


def as_often(k, a, b):
    return lowest_problem(F(a, b), f"Divide the top and the bottom by {k}, as often as it goes into both.", a, b, only=k)


def wrong_often(k, a, b):
    return {"once": f"{a // k}|{b // k}", "too often on top": f"{a}|{b}", "all the way": joined((a // gcd(a, b), b // gcd(a, b)))}


def for_often(r):
    k = r.choice((2, 3, 5, 7)) if r.random() < .7 else 3
    m = {2: 3, 3: r.choice((2, 3)), 5: 2, 7: 2}[k]
    a, b, x = r.randrange(1, 9), r.randrange(2, 12), r.choice([p for p in (2, 3, 5, 7) if p != k])
    n, d = a * x * k ** m, b * x * k ** m
    return (k, n, d) if a < b and d < 1000 and gcd(a * x, b * x) % k and gcd(a, b) == 1 and k != 2 else None


def next_for_both(*fs):
    rows, got = [], []
    for a, b in fs:
        f = next((p for p in (3, 5, 7) if a % p == 0 and b % p == 0), 0)
        why = [f"{p} doesn't go into the {'top' if a % p else 'bottom'}" for p in (3, 5, 7) if not f or p < f]
        text = ", ".join(why)
        rows.append((f"{a}/{b}", f, (text[:1].upper() + text[1:] + (f". {f} goes into both." if f else ". Write 0.")) if why else f"The prime after 2 is 3, and it goes into both {a} and {b}."))
        got.append(f)
    f = [f"{F(a, b)} ▢▢" for a, b in fs]
    return slots([f"{f[0]}  {f[1]}", f"{f[2]}  {f[3]}"], "2 doesn't go into both. Try 3, 5 and 7 in turn: which is the first that does? Write 0 if none does.", got, shown(rows, "Each prime is done with before the next one is tried."))


def four_for_next(r):
    out = []
    for f in (3, 5, 7, 0):
        k = f or 1
        a, b = k * r.randrange(12 // k + 1, 280 // k), k * r.randrange(12 // k + 1, 280 // k)
        if next((p for p in (2, 3, 5, 7) if a % p == 0 and b % p == 0), 0) != f:
            return None
        out.append((a, b))
    r.shuffle(out)
    return out


def join_parts(sign, *sums):
    """Fractions added or taken away, and brought to lowest terms."""
    rows, got, board = [], [], []
    for a, b, c, d in sums:
        word, op = ("Add", lambda x, y: x + y) if sign == "+" else ("Subtract", lambda x, y: x - y)
        if b == d:
            n, m = op(a, c), b
            rows.append(("top", n, f"The bottoms are equal, so the parts are the same size. {word} the tops, and keep the bottom {b}."))
        else:
            n, m = op(a * d, c * b), b * d
            rows += [("bottom", m, f"The parts are of two sizes. Cut both into {b} times {d} to a whole, so they match."), (f"{a}×{d}", a * d, f"Each part of {a}/{b} was cut into {d}."), (f"{c}×{b}", c * b, f"Each part of {c}/{d} was cut into {b}."), ("top", n, f"Now the parts are the same size: {word.lower()} the tops.")]
        more, p, q = divided(n, m)
        rows += more
        got += [p, q]
        board.append(f"{F(a, b)}{sign}{F(c, d)}={{▢▢▢/▢▢▢}}")
    return slots(board, f"{'Add' if sign == '+' else 'Subtract'}. Write {'it' if len(sums) == 1 else 'each'} with the smallest numbers it can have.", got, shown(rows, " and ".join(f"{got[i]}/{got[i + 1]}" for i in range(0, len(got), 2)) + "."))


def wrong_join(sign, *sums):
    def low(n, m):
        g = gcd(n, m) or 1
        return n // g, m // g
    k = 1 if sign == "+" else -1
    def j(f): return joined(x for s in sums for x in f(*s))
    out = {"tops and bottoms": j(lambda a, b, c, d: (abs(a + k * c), abs(b + k * d))), "one of the bottoms": j(lambda a, b, c, d: low(abs(a + k * c), b)) if any(b != d for _, b, _, d in sums) else "", "not lowest": j(lambda a, b, c, d: (a + k * c, b) if b == d else (a * d + k * c * b, b * d)), "the other operation": j(lambda a, b, c, d: low(abs(a * d - k * c * b), b * d))}
    return out


def equal_bottoms(sign):
    def pick(r):
        b = r.choice([n for n in range(12, 60) if any(n % p == 0 for p in (2, 3, 5, 7)) and not is_prime(n)])
        a, c = r.randrange(1, b), r.randrange(1, b)
        n = a + c if sign == "+" else a - c
        return (sign, (a, b, c, b)) if n > 1 and gcd(n, b) > 3 and n % b and gcd(gcd(a, c), b) == 1 else None
    return pick


def two_bottoms(sign):
    def pick(r):
        b, d = r.choice((4, 6, 8, 9, 10, 12, 14, 15)), r.choice((4, 6, 8, 9, 10, 12, 14, 15))
        a, c = r.randrange(1, b), r.randrange(1, d)
        n = a * d + c * b if sign == "+" else a * d - c * b
        return (sign, (a, b, c, d)) if b != d and n > 1 and gcd(n, b * d) in range(2, 13) and n % (b * d) and gcd(a, b) == gcd(c, d) == 1 else None
    return pick


def one_of_each(sign):
    def pick(r):
        x, y = equal_bottoms(sign)(r), two_bottoms(sign)(r)
        if not x or not y or x[1][1] > 30:
            return None
        out = [x[1], y[1]]
        r.shuffle(out)
        return (sign, *out)
    return pick


# ---- expressions -----------------------------------------------------------------------------------------------------------------------

def scan(text):
    out, i = [], 0
    while i < len(text):
        j = i
        while j < len(text) and text[j].isdigit():
            j += 1
        out.append(int(text[i:j]) if j > i else text[i])
        i = max(j, i + 1)
    return out


def next_part(t):
    """Where the next sign to work out stands, and why: innermost brackets, then × and ÷ from the left, then + and − from the left."""
    lo, hi, inside = 0, len(t), False
    if ")" in t:
        hi = t.index(")")
        lo = max(i for i in range(hi) if t[i] == "(") + 1
        inside = True
    part = t[lo:hi]
    for ops in ("×÷", "+−"):
        at = [i for i, x in enumerate(part) if type(x) is str and x in ops]
        if at:
            others = [x for x in part if type(x) is str]
            why = "The brackets come first" if inside else ""
            if any(x in "×÷" for x in others) and any(x in "+−" for x in others):
                why += (", and in them " if inside else "") + ("× and ÷ come before + and −" if inside else "× and ÷ come before + and −")
            elif len(at) > 1:
                why += (", and in them " if inside else "") + ("go from the left" if inside else "Go from the left")
            return lo + at[0], why or "One sign is left"
    raise ValueError(t)


def work_out(a, s, b):
    if s == "−" and a < b or s == "÷" and (not b or a % b):
        raise ValueError("no whole number")
    return {"+": a + b, "−": a - b, "×": a * b, "÷": a // b if b else 0}[s]


def reduce(t):
    i, why = next_part(t)
    v = work_out(t[i - 1], t[i], t[i + 1])
    said = f"{t[i - 1]}{t[i]}{t[i + 1]}"
    out = [*t[:i - 1], v, *t[i + 2:]]
    j = i - 1
    if 0 < j < len(out) - 1 and out[j - 1] == "(" and out[j + 1] == ")":
        out = [*out[:j - 1], v, *out[j + 2:]]
    return out, said, v, why


def first_part(text):
    _, said, v, why = reduce(scan(text))
    return work([text], "One part has to be worked out before the rest. How much is it?", v, [(said, v, f"{why}. So {said} is worked out first.")], f"{said} = {v}, and the rest is waiting for it.")


def wrong_first_part(text):
    t, out = scan(text), {}
    for i, x in enumerate(t):
        if type(x) is str and x in "+−×÷" and type(t[i - 1]) is int and type(t[i + 1]) is int:
            v = {"+": t[i - 1] + t[i + 1], "−": abs(t[i - 1] - t[i + 1]), "×": t[i - 1] * t[i + 1], "÷": t[i - 1] // (t[i + 1] or 1)}[x]
            if i != next_part(t)[0]:
                out[f"does {t[i - 1]}{x}{t[i + 1]}"] = v
    return out


def expression(first):
    """Expressions whose first part is the given sign, with at least two others to be tempted by."""
    shapes = {"×": ("{a}+{b}×{c}−{d}", "{a}−{b}×{c}+{d}", "({a}+{b}×{c})−{d}"), "÷": ("{a}+{e}÷{c}−{d}", "{a}−{e}÷{c}+{d}", "{a}−({d}+{e}÷{c})"),
              "+": ("({a}+{b})×{c}−{d}", "{c}×({a}+{b})+{d}", "{a}+{b}−{d}+{c}"), "−": ("({a}−{b})×{c}+{d}", "{c}×({a}−{b})−{d}", "{a}−{b}+{d}−{c}")}[first]
    def pick(r):
        c = r.randint(3, 9)
        text = r.choice(shapes).format(a=r.randrange(200, 900), b=r.randrange(12, 60), c=c, d=r.randrange(11, 99), e=c * r.randrange(12, 60))
        try:
            t = scan(text)
            if t[next_part(t)[0]] != first:
                return None
            while len(t) > 1:
                t = reduce(t)[0]
        except ValueError:
            return None
        return (text,)
    return pick


def value(text):
    t, rows = scan(text), []
    while len(t) > 1:
        t, said, v, why = reduce(t)
        rows.append((said, v, f"{why}: {said}."))
    return work([text], "How much is it all?", t[0], rows, f"{text} = {t[0]}.")


def wrong_value(text):
    def left(t):
        t = [x for x in t if x not in ("(", ")")]
        while len(t) > 1:
            a, s, b = t[:3]
            t = [{"+": a + b, "−": a - b, "×": a * b, "÷": a // b if b else 0}[s], *t[3:]]
        return t[0]
    def flat(t):
        t = [x for x in t if x not in ("(", ")")]
        for ops in ("×÷", "+−"):
            i = 1
            while i < len(t):
                if t[i] in ops:
                    a, s, b = t[i - 1:i + 2]
                    t[i - 1:i + 2] = [{"+": a + b, "−": a - b, "×": a * b, "÷": a // b if b else 0}[s]]
                else:
                    i += 2
        return t[0]
    return {"from the left": left(scan(text)), "ignores the brackets": flat(scan(text))}


def any_expression(r):
    c, f = r.randint(3, 9), r.randint(3, 9)
    text = r.choice(("{a}−({b}+{d})×{c}+{e}÷{f}", "({a}−{b}×{c})÷{f}+{d}", "{c}×({a}−{e}÷{f})−{d}+{b}", "{a}−{e}÷({f}+{c})+{b}×{f}", "{e}÷{f}×({b}−{d})+{a}")).format(a=r.randrange(200, 900), b=r.randrange(12, 60), c=c, d=r.randrange(11, 40), e=f * r.randrange(12, 60), f=f)
    try:
        t = scan(text)
        while len(t) > 1:
            t = reduce(t)[0]
    except ValueError:
        return None
    return (text,)


# ---- a missing number, of any kind --------------------------------------------------------------------------------------------------------

def missing_any(*kinds):
    """Several equations, each with its missing number in another place or under another sign."""
    make = {"a+": lambda x, y: undo_adding(y, x + y), "+b": lambda x, y: undo_adding(y, x + y, False), "a−": lambda x, y: undo_taking(y, x), "−b": lambda x, y: taken(x + y, y), "a×": lambda x, y: undo_times(y, x), "a÷": lambda x, y: undo_sharing(y, x), "÷b": lambda x, y: shared_by(x, y)}
    rows, got, board = [], [], []
    for k, x, y in kinds:
        p = make[k](x, y)
        s = p["walk"]["steps"]
        v = int(p["answer"])
        board.append(p["board"][0].replace("?", "▢▢▢▢"))
        rows.append((p["board"][0].split("=")[0], v, s[0]["say"]))
        got.append(v)
    return slots(board, "What is missing in each?", got, shown(rows, "Put each one back and see that it is right."))


def wrong_missing(*kinds):
    """The sign as it is written, or always its opposite."""
    def as_is(k, x, y): return {"a+": x + 2 * y, "+b": x + 2 * y, "a−": abs(x - y), "−b": x + 2 * y, "a×": x * y * y, "a÷": x // y, "÷b": x * y * y}[k]
    def opposite(k, x, y): return {"a+": x, "+b": x, "a−": x + y, "−b": x + 2 * y, "a×": x, "a÷": x * y, "÷b": x * y * y}[k]
    return {"the sign as written": joined(as_is(*k) for k in kinds), "always the opposite": joined(opposite(*k) for k in kinds)}


def four_missing(r):
    ks = [r.choice(("a+", "+b")), "a−", r.choice(("a×", "a÷")), "−b", "÷b"]
    ks.remove(r.choice(ks[:3]))
    r.shuffle(ks)
    return [(k, r.randrange(102, 400), r.randint(3, 9)) if k in ("a×", "a÷", "÷b") else (k, r.randrange(120, 900), r.randrange(120, 900)) for k in ks]


# ---- patterns --------------------------------------------------------------------------------------------------------------------------------

def next_rows(a, b, c, tell=True):
    """What comes after a, b, c: the same amount less, the same amount more, or the same number of times."""
    if a > b:
        return [("each", a - b, f"{a}, {b}: it goes down. How much from {a} to {b}?"), ("next", c - (a - b), f"Take the same from {c}.")], c - (a - b)
    k = b - a
    rows = [("up by", k, f"{a}, {b}: it goes up. How much?"), ("then", b + k, f"If it adds {k} each time, what comes after {b}?")] if tell else []
    if b + k == c:
        return [*rows, ("next", c + k, f"That is what stands there, so it adds. Add {k} to {c}.")], c + k
    m = b // a
    return [*rows, ("times", m, f"{'But ' + str(c) + ' stands there, so it is multiplied, not added to. ' if tell else 'It is the same number of times more at each step. '}How many times {a} is {b}?"), ("next", c * m, f"Multiply {c} by {m}.")], c * m


def patterns(*ps):
    rows, got = [], []
    for p in ps:
        more, v = next_rows(*p)
        rows += more
        got.append(v)
    return slots([f"{a}, {b}, {c}, ▢▢▢▢▢" for a, b, c in ps], "Each goes on in one steady way. What comes next in each?", got, shown(rows, "The first step suggests the rule, and the next one settles it."))


def wrong_patterns(*ps):
    return {"always adds": joined(c + b - a for a, b, c in ps), "adds the last gap": joined(c + c - b for a, b, c in ps), "always multiplies": joined(c * b // a for a, b, c in ps), "adds the first": joined(a + c for a, b, c in ps)}


def times_each(a, m):
    rows, v = next_rows(a, a * m, a * m * m, tell=False)
    return work([f"{a}, {a * m}, {a * m * m}, ?"], "It is multiplied by the same number each time. What comes next?", v, rows, f"{a}, {a * m}, {a * m * m}, {v}.")


def grows(r):
    a, k = r.randrange(11, 300), r.randrange(12, 300)
    return (a, a + k, a + 2 * k)


def multiplies(r):
    a, m = r.randint(3, 12), r.randint(3, 9)
    return (a, a * m, a * m * m)


def falls(r):
    k = r.randrange(12, 200)
    a = r.randrange(3 * k + 10, 900)
    return (a, a - k, a - 2 * k)


def mixed_patterns(*kinds):
    def pick(r):
        out = [k(r) for k in kinds]
        r.shuffle(out)
        return out if len({p[0] for p in out}) == len(out) else None
    return pick


# ---- units, and parts of a turn ----------------------------------------------------------------------------------------------------------------

UNITS = {("km", "m"): 1000, ("m", "cm"): 100, ("cm", "mm"): 10, ("kg", "g"): 1000, ("L", "mL"): 1000, ("ft", "in"): 12, ("yd", "ft"): 3, ("yd", "in"): 36, ("lb", "oz"): 16, ("gal", "qt"): 4, ("h", "min"): 60, ("min", "s"): 60, ("day", "h"): 24, ("week", "days"): 7, ("year", "months"): 12}


def smaller_unit(*xs):
    rows, got = [], []
    for n, u, v in xs:
        k = UNITS[u, v]
        rows += [(f"1 {u}", k, f"How many {v} make 1 {u}?"), (f"{n} {u}", n * k, f"There are {n} of them, each {k} {v}: multiply.")]
        got.append(n * k)
    return slots([f"{n} {u} = ▢▢▢▢▢ {v}" for n, u, v in xs], "How many of the smaller unit is each?", got, shown(rows, "Smaller units, so more of them."))


def wrong_smaller_unit(*xs):
    def j(f): return joined(f(n, UNITS[u, v]) for n, u, v in xs)
    return {"by 10": j(lambda n, k: n * 10), "by 100": j(lambda n, k: n * 100), "divides": j(lambda n, k: n // k), "adds": j(lambda n, k: n + k), "one each": j(lambda n, k: k)}


def two_units(r):
    a, b = r.sample([u for u, k in UNITS.items() if k not in (10, 100, 1000)], 2)
    c = r.choice([u for u, k in UNITS.items() if k in (100, 1000)])
    pick = [a, r.choice((b, c))]
    return [(r.randrange(12, 60), *u) for u in pick]


def join_unit(w, a, u, v):
    k = UNITS[u, v]
    return work([f"{w} {u} {a} {v} = ?"], f"How many {v} is that altogether?", w * k + a, [(f"1 {u}", k, f"How many {v} make 1 {u}?"), (f"{w} {u}", w * k, f"There are {w} of them, each {k} {v}: multiply."), (f"+{a}", w * k + a, f"Put the other {a} {v} with them.")], f"{w} {u} {a} {v} = {w * k + a} {v}.")


def wrong_join_unit(w, a, u, v):
    k = UNITS[u, v]
    return {"by 10": w * 10 + a, "by 100": w * 100 + a, "forgets the rest": w * k, "side by side": int(f"{w}{a}"), "adds": w + a, "all of it times": (w + a) * k}


def odd_unit(low, high):
    def pick(r):
        u = r.choice([u for u, k in UNITS.items() if k not in (10, 100, 1000)])
        return (r.randrange(low, high), r.randrange(1, UNITS[u]), *u)
    return pick


def larger_unit(w, a, u, v):
    k = UNITS[u, v]
    n = w * k + a
    return slots([f"{n} {v} =", f"▢▢▢ {u} ▢▢▢ {v}"], f"How many whole {u} is it, and how many {v} are left?", [w, a], shown([(f"1 {u}", k, f"How many {v} make 1 {u}?"), (u, w, f"See how often {k} fits in {n}: divide."), (v, a, f"What is left is too little for another, so it stays as {v}.")], f"{n} {v} = {w} {u} {a} {v}."))


def wrong_larger_unit(w, a, u, v):
    n = w * UNITS[u, v] + a
    return {"by 10": f"{n // 10}|{n % 10}", "by 100": f"{n // 100}|{n % 100}", "nothing left": f"{w}|0", "swapped": f"{a}|{w}"}


def part_turn(a, b):
    return work([f"{F(a, b)} of a full turn"], "A full turn is 360 degrees. How many degrees is this?", 360 // b * a, [(f"÷{b}", 360 // b, f"The turn is cut into {b} equal parts. How many degrees is one of them?"), (f"×{a}", 360 // b * a, f"This is {a} of them.")], f"{a}/{b} of a full turn is {360 // b * a} degrees.")


def some_turn(r):
    b = r.choice((12, 15, 18, 20, 24, 30, 36, 40, 45))
    a = r.randrange(2, b)
    return (a, b) if gcd(a, b) == 1 else None


def side_from(p, x):
    y = p // 2 - x
    return work([f"perimeter {p}", f"one side {x}"], "A rectangle is this far around, and one side is this long. How long is the side next to it?", y, [("half", p // 2, "Going around passes each side twice. Half of it is one side and the one next to it."), (f"−{x}", y, f"Take away the {x}, and the other is left.")], f"{x} and {y} are {p // 2}, and twice that is {p}.")


SKILLS = {
    "judged.1": (good_guess, (1234, 187), (95, 28), (700, 156), lambda r: (lambda d, q: (d * q + r.randrange(1, d), d))(r.randrange(112, 999), r.randint(3, 9)), lambda n, d: {"the difference to the next": f"{n // d}|{d - n % d}", "one more": f"{n // d + 1}|{n % d}", "the smaller from the larger": f"{n // d}|{''.join(str(abs(int(a) - int(b))) for a, b in zip(str(n), str(n // d * d).rjust(len(str(n)), '0'))).lstrip('0')}"}),
    "group22.1": (try_guess, (187, (6, 1234), (7, 1240)), (28, (3, 95), (4, 100)), (156, (5, 700), (4, 700)), two_tries, wrong_try),
    "judged.2": (too_big, (1234, 187), (95, 28), (700, 156), lambda r: (lambda d, q: (d * q + r.randrange(1, d), d))(r.randrange(112, 999), r.randint(2, 8)), lambda n, d: {"keeps it": f"{n // d + 1}|{(n // d + 1) * d - n}", "takes what is over": f"{n // d}|{(n // d + 1) * d - n}", "nothing left": f"{n // d}|0"}),
    "estimate.1": (once, (1234, 387), (95, 28), (170, 36), lambda r: (lambda d, q: (lambda n: (n, d) if n // 10 ** len(str(d)) and n // 10 ** len(str(d)) < int(str(d)[0]) and len(tries(n, d)) in (2, 3) else None)(d * q + r.randrange(1, d)))(r.randrange(23, 999), r.randint(3, 9)), wrong_once),
    "estimate.2": (once, (1234, 187), (130, 18), (214, 27), lambda r: (lambda d, q: (lambda n: (n, d) if n // 10 ** len(str(d)) >= int(str(d)[0]) and len(tries(n, d)) in (2, 3) else None)(d * q + r.randrange(1, d)))(r.randrange(13, 499), r.randint(6, 9)), wrong_once),
    "group39.1": (bring_down, (47, (12, 5), (3, 8)), (28, (9, 1), (1, 6)), (36, (2, 9), (20, 4)), two_downs, wrong_bring),
    "more.1": (go_on, (3021, 47), (361, 28), (929, 36), lambda r: (lambda d, q: (d * q + r.randrange(1, d), d) if d % 10 else None)(r.randrange(23, 99), r.randrange(12, 99)), wrong_long),
    "divide.2": (divide_long, (9649, 47), (361, 28), (4929, 36), to_divide_long, wrong_long),
    "group23.1": (try_factor, [(72, 7), (40, 5), (30, 8)], [(27, 3), (20, 5)], [(65, 7), (56, 9)], three_factors, wrong_factor),
    "pair.1": (go_past, [(35, 3), (44, 3)], [(21, 2), (54, 4)], [(63, 4), (65, 3)], two_past, wrong_past),
    "pair.3": (next_pair, [(84, 4), (45, 3)], [(12, 2), (30, 2)], [(70, 2), (54, 3)], two_pairs, lambda *nk: {"the next number": joined(x for n, k in nk for x in (k + 1, n // (k + 1))), "swapped": joined(x for n, k in nk for x in (n // next_factor(n, k), next_factor(n, k))), "the same one": joined(x for n, k in nk for x in (n // k, k))}),
    "factors.1": (factor_pairs, (42,), (15,), (28,), lambda r: (lambda n: (n,) if len(pairs_of(n)) >= 4 or n in (64, 81, 63, 98, 45, 50, 52, 68, 75, 76, 92, 99) else None)(r.randrange(40, 100)), wrong_pairs),
    "verdict.3": (first_prime, [(145, 2), (133, 3)], [(21, 2), (35, 2)], [(121, 2), (91, 3)], after_prime, wrong_first),
    "prime.2": (primes, (51, 37, 77, 83), (15, 13, 22, 21), (27, 41, 49, 29), six_for_primes, wrong_primes),
    "gcd.1": (common_divisor, (84, 36), (24, 9), (90, 70), two_for_gcd, wrong_gcd),
    "lcm.1": (common_multiple, (84, 36), (9, 6), (20, 15), two_for_lcm, wrong_lcm),
    "finish.2": (by_the_largest, (52, 91), (22, 33), (51, 85), to_find_large, lambda a, b: {"top only": f"{a // gcd(a, b)}|{b}", "bottom only": f"{a}|{b // gcd(a, b)}", "takes it away": f"{a - gcd(a, b)}|{b - gcd(a, b)}"}),
    "onward.2": (no_small, (52, 91), (22, 33), (51, 85), to_find_large, lambda a, b: {"unchanged": f"{a}|{b}", "the difference": f"1|{b - a}", "top only": f"{a // gcd(a, b)}|{b}"}),
    "both.2": (goes_into_both, (3, (42, 81), (45, 70), (28, 57), (111, 48)), (5, (15, 40), (20, 33), (12, 35), (18, 21)), (7, (21, 35), (28, 45), (30, 49), (63, 84)), four_for_both, wrong_both),
    "common.2": (worth_trying, [(77, 30), (45, 28), (22, 63), (95, 21)], [(6, 35), (10, 21), (14, 15), (8, 9)], [(35, 66), (27, 70), (44, 75), (49, 90)], four_tops, wrong_worth_trying),
    "cancel.2": (as_often, (3, 36, 90), (2, 12, 20), (5, 75, 200), for_often, wrong_often),
    "onward.3": (next_for_both, [(35, 60), (21, 91), (27, 75), (22, 45)], [(9, 15), (10, 35), (14, 21), (8, 9)], [(33, 45), (35, 63), (55, 80), (34, 57)], four_for_next, lambda *fs: wrong_worth_trying(*fs) | {"tests the top": joined(next((p for p in (3, 5, 7) if a % p == 0), 0) for a, b in fs), "both at once": ""}),
    "lowest.2": (lowest, (156, 260), (12, 18), (45, 105), to_lower, wrong_lowest),
    "lowest.1": (lowest_zeros, (120, 210), (30, 70), (400, 600), with_zeros, wrong_zeros),
    "plusparts.1": (join_parts, ("+", (7, 30, 11, 30)), ("+", (1, 8, 3, 8)), ("+", (7, 12, 1, 12)), equal_bottoms("+"), wrong_join),
    "minusparts.1": (join_parts, ("−", (23, 30, 11, 30)), ("−", (7, 8, 3, 8)), ("−", (11, 12, 1, 12)), equal_bottoms("−"), wrong_join),
    "plusparts.2": (join_parts, ("+", (1, 6, 3, 4)), ("+", (1, 2, 1, 3)), ("+", (3, 10, 1, 5)), two_bottoms("+"), wrong_join),
    "minusparts.2": (join_parts, ("−", (5, 6, 1, 4)), ("−", (1, 2, 1, 3)), ("−", (7, 10, 1, 5)), two_bottoms("−"), wrong_join),
    "addfractions.1": (join_parts, ("+", (7, 30, 11, 30), (1, 6, 3, 4)), ("+", (1, 8, 3, 8), (1, 2, 1, 3)), ("+", (3, 10, 1, 5), (7, 12, 1, 12)), one_of_each("+"), wrong_join),
    "subtractfractions.1": (join_parts, ("−", (23, 30, 11, 30), (5, 6, 1, 4)), ("−", (7, 8, 3, 8), (1, 2, 1, 3)), ("−", (7, 10, 1, 5), (11, 12, 1, 12)), one_of_each("−"), wrong_join),
    "product.1": (first_part, ("90+26×4−38",), ("8+3×5",), ("70−4×12+9",), expression("×"), wrong_first_part),
    "product.2": (first_part, ("90+76÷4−38",), ("8+15÷3",), ("70−48÷4+9",), expression("÷"), wrong_first_part),
    "whole.1": (first_part, ("(48+27)×6−90",), ("(8+4)×5",), ("3×(12+9)−7",), expression("+"), wrong_first_part),
    "whole.2": (first_part, ("(90−38)×4+7",), ("(9−4)×5",), ("50−12+9−6",), expression("−"), wrong_first_part),
    "value.1": (value, ("200−(12+18)×4+60÷5",), ("20−2×(3+4)",), ("(50−4×8)÷6+7",), any_expression, wrong_value),
    "unknown.1": (missing_any, [("a+", 329, 57), ("−b", 143, 86), ("a÷", 208, 7), ("÷b", 104, 6)], [("+b", 23, 45), ("a−", 38, 17)], [("a×", 34, 5), ("−b", 27, 48), ("a−", 65, 90)], four_missing, wrong_missing),
    "grow.2": (times_each, (4, 6), (2, 3), (5, 4), lambda r: (r.randint(3, 15), r.randint(3, 9)), lambda a, m: {"adds the last gap": 2 * a * m * m - a * m, "adds the first gap": a * m * m + a * m - a, "by the first": a * m * m * a if a != m else 0, "twice": 2 * a * m * m}),
    "trend.2": (patterns, [(4, 24, 144), (17, 45, 73)], [(2, 6, 10), (3, 6, 12)], [(5, 15, 45), (8, 20, 32)], mixed_patterns(grows, multiplies), wrong_patterns),
    "pattern.1": (patterns, [(410, 353, 296), (4, 24, 144), (17, 45, 73)], [(20, 17, 14), (3, 6, 12)], [(5, 15, 45), (90, 78, 66), (8, 20, 32)], mixed_patterns(grows, multiplies, falls), wrong_patterns),
    "tosmaller.1": (smaller_unit, [(14, "ft", "in"), (23, "kg", "g")], [(3, "week", "days"), (5, "m", "cm")], [(15, "h", "min"), (8, "gal", "qt")], two_units, wrong_smaller_unit),
    "joinunits.1": (join_unit, (14, 7, "ft", "in"), (3, 2, "week", "days"), (5, 40, "h", "min"), odd_unit(12, 60), wrong_join_unit),
    "tolarger.1": (larger_unit, (14, 7, "ft", "in"), (3, 2, "week", "days"), (5, 40, "h", "min"), odd_unit(4, 40), wrong_larger_unit),
    "turnangle.1": (part_turn, (5, 12), (1, 10), (7, 20), some_turn, lambda a, b: {"one part": 360 // b, "the bottom only": 360 - b, "of a half turn": 180 // b * a, "of 100": 100 * a // b, "the rest": 360 - 360 // b * a}),
    "sidefromperimeter.1": (side_from, (186, 38), (20, 6), (94, 29), lambda r: (lambda x, y: (2 * (x + y), x))(r.randrange(103, 999), r.randrange(103, 999)), lambda p, x: {"takes it once": p - x, "takes it twice": p - 2 * x, "half": p // 2, "a quarter": p // 4}),
}

# Skills that one of these uses without being built on them.
AFTER = {"pair.1": ["test.1", "test.6"], "pair.3": ["test.1", "test.6"]}
