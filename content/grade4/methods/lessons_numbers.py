"""Problems about dividing by longer numbers, factors, common divisors, fractions, expressions, patterns and units. Made as
lessons.py says. A step that uses a skill the player has says why it is taken and leaves the doing to them."""
from math import gcd, isqrt, lcm

from lessons import digit, problem, slots, work


def joined(vs):
    return "|".join(map(str, vs))


def shown(rows, end, given=()):
    """The walk of a problem whose answer is in slots."""
    return {k: v for k, v in work("", "", "", rows, end, given)["walk"].items() if k != "answer"}


def F(a, b):
    return f"{{{a}/{b}}}"


# ---- dividing by a longer number --------------------------------------------------------------------------------------------------

def first_digits(n, d):
    """What a guess for how often d fits in n, less than ten times, is made from: d's first two digits, what stands over the first one, and the next digit of n."""
    e = len(str(d)) - 1
    return digit(d, e), digit(d, e - 1), n // 10 ** e, digit(n, e - 1)


def leaves(n, d, g):
    """What is left where d's first digit stands when it is taken g times, with the next digit of n beside it."""
    y, _, front, x = first_digits(n, d)
    return 10 * (front - g * y) + x


def guesses(n, d):
    """The program's guesses: how often d's first digit goes, and then one fewer until d's next digit fits as well."""
    y, z, front, _ = first_digits(n, d)
    out = [min(9, front // y)]
    while out[-1] * z > leaves(n, d, out[-1]):
        out.append(out[-1] - 1)
    return out


def guess(*pairs):
    rows, got = [], []
    for n, d in pairs:
        y, z, front, x = first_digits(n, d)
        g, have = guesses(n, d)[0], leaves(n, d, guesses(n, d)[0])
        ok = g * z <= have
        goes = f"How often does {y}, the first digit of {d}, go into {front}?"
        rows += [("guess", g, f"{goes} One digit goes up to 9, so guess 9." if front >= 10 * y else goes), ("left", have, f"{g} times {y} is {g * y}, so {front - g * y} of the {front} is left. Set the next digit, {x}, beside it."),
                 (f"{g}×{z}", g * z, f"Now the next digit of {d}: how much is {g} times {z}?"), ("fits?", "✓" if ok else "×", f"{g * z} is {'not ' if ok else ''}past {have}, so {g} {'fits' if ok else 'is too many'}.")]
        got += [g, "✓" if ok else "×"]
    return slots([f"{d} in {n}: ▢▢ ▢▢" for n, d in pairs], "Guess how many times it goes from the first digit. Then check with the next digit: write ✓ if it fits, or × if it is too many.", got, shown(rows, "A guess has to leave enough for the next digit."), signs="✓×")


def wrong_guess(*pairs):
    def j(f): return joined(x for n, d in pairs for x in f(guesses(n, d)[0], len(guesses(n, d)) == 1, *first_digits(n, d)))
    return {"all fit": j(lambda g, ok, *_: (g, "✓")), "none fit": j(lambda g, ok, *_: (g, "×")), "turned round": j(lambda g, ok, *_: (g, "×" if ok else "✓")), "one fewer": j(lambda g, ok, *_: (g - 1, "✓")), "forgets what is left": j(lambda g, ok, y, z, front, x: (g, "✓" if g * z <= x else "×")), "the first digit only": j(lambda g, ok, y, z, front, x: (int(str(front)[0]) // y, "✓"))}


def two_guesses(r):
    """One that fits and one that is too many, and in one of them ten times or more would go."""
    out = []
    for fits in (True, False):
        d = r.randrange(13, 999)
        n = d * r.randint(2, 9) + r.randrange(1, d)
        if (len(guesses(n, d)) == 1) != fits or d % 10 ** (len(str(d)) - 1) == 0:
            return None
        out.append((n, d))
    if sum(first_digits(n, d)[2] >= 10 * first_digits(n, d)[0] for n, d in out) != 1:
        return None
    r.shuffle(out)
    return out


def make_smaller(*pairs):
    """The first guess is too many: one fewer, until it fits the next digit."""
    rows, got = [], []
    for n, d in pairs:
        y, z, front, x = first_digits(n, d)
        gs = guesses(n, d)
        g = gs[0]
        rows.append((f"{g} leaves", leaves(n, d, g), f"{g} times {y} is {g * y}, and that leaves {front - g * y} of the {front}. With the {x} beside it, how much?"))
        for g in gs[1:]:
            rows += [(f"{g} leaves", leaves(n, d, g), f"{(g + 1) * z}, {g + 1} times {z}, is past {leaves(n, d, g + 1)}. Try {g}: one fewer leaves {y} more, {front - g * y}. With the {x} beside it, how much?"), (f"{g}×{z}", g * z, f"How much is {g} times {z}?")]
        got.append(g)
    return slots([v for n, d in pairs for v in (f"{d} in {n}: not {guesses(n, d)[0]}", "but ▢▢")], f"{'This guess is' if len(pairs) == 1 else 'These guesses are'} too many. Make {'it' if len(pairs) == 1 else 'them'} smaller, one at a time, until the next digit fits too.", got, shown(rows, "That isn't past it, so this guess fits."))


def wrong_smaller(*pairs):
    def j(f): return joined(f(*guesses(*p)) for p in pairs)
    return {"keeps it": j(lambda *g: g[0]), "one fewer and no more": j(lambda *g: g[1]), "one too few": j(lambda *g: g[-1] - 1), "one too many": j(lambda *g: g[-1] + 1), "one more": j(lambda *g: g[0] + 1)}


def two_to_make_smaller(r):
    out = []
    for low, high in ((13, 99), (112, 999)):
        d = r.randrange(low, high)
        n = d * r.randint(3, 8) + r.randrange(1, d)
        gs = guesses(n, d)
        if len(gs) not in (3, 4) or gs[-1] != n // d:
            return None
        out.append((n, d))
    r.shuffle(out)
    return out


def too_big(n, d):
    """The guess from the first two digits is one too many."""
    g, (q, left) = guesses(n, d)[-1], divmod(n, d)
    rows = [(f"{g}×{d}", g * d, f"Check the guess: how much is {g} times {d}?"), ("guess", q, f"{g * d} is past {n}, so {g} is too many. Try one fewer."), (f"{q}×{d}", q * d, f"How much is {q} times {d}?"), ("left", left, f"{q * d} isn't past {n}, so {q} fits. Take it away from {n}.")]
    return slots([f"{n}÷{d}", f"Is it {g} times?", "▢▢ times, ▢▢▢ left"], "Check the guess, and make it one smaller if it is too many. How much is left?", [q, left], shown(rows, f"{d} goes into {n} {q} time{'' if q == 1 else 's'}, and {left} is left."))


def wrong_too_big(n, d):
    g, (q, left) = guesses(n, d)[-1], divmod(n, d)
    return {"keeps it": f"{g}|{g * d - n}", "takes the first try away": f"{q}|{g * d - n}", "one too few": f"{q - 1}|{left + d}", "forgets the guess got smaller": f"{g}|{left}", "nothing left": f"{q}|0"}


def one_too_big(r):
    d = r.randrange(112, 999)
    n = d * r.randint(3, 8) + r.randrange(d * 9 // 10, d)
    return (n, d) if guesses(n, d)[-1] > n // d else None


def what_is_left(n, d):
    q, left = divmod(n, d)
    return problem([f"{n}÷{d}", f"{q} times"], f"{d} goes into {n} {q} time{'' if q == 1 else 's'}. How much is left?", left, work("", "", left, [(f"{q}×{d}", q * d, f"How much is {q} times {d}?"), ("left", left, f"Take it away from {n}.")], f"{left} is left, less than {d}.")["walk"])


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
                gs = guesses(have, d)
                how = f"{d} fits {f} time{'' if f == 1 else 's'}"
                rows.append((f"×{f}", f * d, (f"{how} in {have}." if gs == [f] else f"Guess from the first digit, and make it smaller until the next one fits too: {how}." if gs[-1] == f else f"The guess {f + 1} comes to {(f + 1) * d}, past {have}, so {how}.") + " How much is that?"))
                rows.append(("left", after, "Take it away to see what is left."))
            else:
                rows.append(("times", 0, f"{d} doesn't fit in {have}, so this place gets a 0 and everything is left."))
        left, q = after, q + str(f)
    rows.append(("answer", int(q), "Put the digits together in order: they say how many times it fits."))
    return rows


def divide_long(n, d):
    q, left = divmod(n, d)
    return slots([f"{n}÷{d}", "=▢▢▢▢ left ▢▢▢"], "Divide. How much is left?", [q, left], shown(long_rows(n, d), f"{n} is {q} times {d}, and {left} more."))


def wrong_long(n, d):
    q, left = divmod(n, d)
    return {"stops early": f"{n // 10 // d}|{n // 10 % d}", "loses a 0": f"{str(q).replace('0', '')}|{left}", "one too few": f"{q - 1}|{left + d}", "nothing left": f"{q}|0"}


def to_divide_long(r):
    d = r.randrange(23, 99)
    q = r.choice((r.randint(1, 9) * 100 + r.randint(1, 9), r.randint(1, 9) * 100 + r.randint(1, 9) * 10 + r.randint(1, 9)))
    n = d * q + r.randrange(1, d)
    return (n, d) if d % 10 else None


# ---- factors and primes -----------------------------------------------------------------------------------------------------------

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


def divided_by(*ns):
    """Numbers that aren't prime: the smallest of 2, 3, 5 and 7 that shows it."""
    rows, got = [], []
    for n in ns:
        f = next(p for p in (2, 3, 5, 7) if n % p == 0)
        no = [p for p in (2, 3, 5) if p < f]
        rows.append((f"{n}", f, (f"{' and '.join(map(str, no)) if len(no) < 3 else '2, 3 and 5'} do{'es' if len(no) == 1 else ''}n't go into {n}, but {f} does." if no else f"{n} is even, so 2 goes into it.") + " So it isn't prime."))
        got.append(f)
    return slots([f"{n}: ▢▢" for n in ns], "None of these is prime. Which is the smallest prime that goes into each?", got, shown(rows, "One that goes into it is enough to see that a number isn't prime."))


def wrong_divided_by(*ns):
    def j(f): return joined(f(n) for n in ns)
    return {"always 3": j(lambda n: 3), "the last digit": j(lambda n: n % 10), "the largest": j(lambda n: max(p for p in (2, 3, 5, 7) if n % p == 0)), "the partner": j(lambda n: n // next(p for p in (2, 3, 5, 7) if n % p == 0))}


def four_not_prime(r):
    def one(f): return r.choice([n for n in range(21, 1000) if next((p for p in (2, 3, 5, 7) if n % p == 0), 0) == f])
    out = [one(f) for f in (3, 7, 7, r.choice((2, 5)))]
    r.shuffle(out)
    return out if len(set(out)) == 4 and sum(n % 7 == 0 for n in out) > 2 else None


def digit_primes(*ns):
    say = {1: "1 isn't prime: it has only one factor.", 2: "2 is prime, the only even one.", 4: "4 is 2 times 2.", 6: "6 is 2 times 3.", 8: "8 is 2 times 4.", 9: "9 is 3 times 3."}
    rows = [(str(n), "✓" if is_prime(n) else "×", say.get(n, f"Only 1 and {n} go into {n}, so it is prime.")) for n in ns]
    return dict(slots([f"{a}   {b}" for a, b in zip(ns[::2], ns[1::2])], "Tap every prime number, to ring it.", [n for n in ns if is_prime(n)], shown(rows, "A prime has exactly two factors, 1 and itself.")), ring=True)


def wrong_digit_primes(*ns):
    def by(f): return joined(n for n in ns if f(n))
    return {"every odd one": by(lambda n: n % 2), "with 1": by(lambda n: n == 1 or is_prime(n)), "without 2": by(lambda n: n > 2 and is_prime(n)), "with 9": by(lambda n: n == 9 or is_prime(n)), "all": by(lambda n: 1)}


def six_digits(r):
    out = [1, 2, 9, *r.sample((3, 4, 5, 6, 7, 8), 3)]
    r.shuffle(out)
    return out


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

def smaller_pair(x, y):
    """One step of the search for what goes into both: the larger of two equally long numbers loses the smaller one, and a longer one is divided by the shorter."""
    a, b = max(x, y), min(x, y)
    left = a - b if len(str(a)) == len(str(b)) else a % b
    return (left, y) if x > y else (x, left)


def search(x, y, ends=(1,)):
    """The program's search for the largest number that goes into both x and y: its rows, the number, and why. In a fraction that 2, 3 and 5 don't help it
    ends at any digit but 7."""
    rows = []
    while x != y and x and y and not any(v in ends for v in (x, y)):
        a, b = max(x, y), min(x, y)
        same = len(str(a)) == len(str(b))
        x, y = smaller_pair(x, y)
        why = f"What goes into both {a} and {b} also goes into what is left when " if not rows else f"Now {a} and {b}: "
        rows.append((f"{a}−{b}" if same else f"{a}÷{b}", a - b if same else a % b, (f"{why}{b} is taken from {a}. How much is that?" if not rows else f"{why}take {b} from {a}.") if same else f"{why}{a} is divided by {b}. How much is left?" if not rows else f"{why}{a} is longer, so divide it by {b}. How much is left?"))
    if x == y or not x or not y:
        g = max(x, y)
        return rows, g, f"Both are {g} now, so {g} goes into both." if x == y else f"Nothing is left, so {g} goes into both."
    one = next(v for v in (x, y) if v in ends)
    return rows, 1, "Only 1 goes into 1, so only 1 goes into both." if one == 1 else f"Only 2, 3 and 5 could go into {one}, and they don't go into both. So only 1 does."


def next_pair(*pairs):
    rows, got = [], []
    for x, y in pairs:
        row = search(x, y)[0][0]
        rows.append((row[0], row[1], row[2] if not got else f"{max(x, y)} is the {'larger' if '−' in row[0] else 'longer'} one, so {'take' if '−' in row[0] else 'divide it by'} {min(x, y)}{' from it' if '−' in row[0] else ''}. How much is left?"))
        got += smaller_pair(x, y)
    same = "−" in rows[0][0]
    return slots([v for x, y in pairs for v in (f"{x} and {y}", "▢▢▢ and ▢▢▢")], f"Find smaller numbers that the same numbers go into. {'Take the smaller number from the larger' if same else 'Divide the longer number by the shorter'}, write what is left in its place, and keep the other.", got, shown(rows, f"The {'smaller' if same else 'shorter'} number stays as it is, in its own place."))


def wrong_difference(*pairs):
    def j(f): return joined(v for p in pairs for v in f(*p))
    def digits(x, y): return int("".join(str(abs(int(a) - int(b))) for a, b in zip(str(x), str(y))))
    return {"the smaller digit from the larger": j(lambda x, y: (digits(x, y), y) if x > y else (x, digits(x, y))), "keeps the larger": j(lambda x, y: (x, x - y) if x > y else (y - x, y)), "always in the first place": j(lambda x, y: (abs(x - y), min(x, y))), "always in the second place": j(lambda x, y: (min(x, y), abs(x - y))), "adds": j(lambda x, y: (x + y, y) if x > y else (x, x + y))}


def two_differences(r):
    """One with the larger number first and one with it second, and one of them leaves fewer digits."""
    b, c = r.randrange(102, 900), r.randrange(102, 900)
    one, two = (b + r.randrange(12, 99), b), (c, c + r.randrange(102, 400))
    return r.sample((one, two), 2) if one[0] < 1000 and two[1] < 1000 else None


def wrong_leftover(*pairs):
    def j(f): return joined(v for p in pairs for v in ((f(*p), p[1]) if p[0] > p[1] else (p[0], f(*p[::-1]))))
    return {"takes it once": j(lambda a, b: a - b), "how often": j(lambda a, b: a // b), "one too few": j(lambda a, b: a % b + b), "nothing": j(lambda a, b: 0), "puts it in the other place": joined(v for p in pairs for v in ((p[1], p[0] % p[1]) if p[0] > p[1] else (p[1] % p[0], p[0])))}


def two_leftovers(r):
    """One with the longer number first and one with it second."""
    out = []
    for first in (True, False):
        b = r.randrange(12, 99)
        a = b * r.randint(3, 30) + r.randrange(1, b)
        if not 100 < a < 1000:
            return None
        out.append((a, b) if first else (b, a))
    return r.sample(out, 2)


def common_divisors(*pairs):
    rows, got, why = [], [], ""
    for x, y in pairs:
        more, g, end = search(x, y)
        if why:
            more[0] = (*more[0][:2], f"{why} Next, {x} and {y}. {'Take the smaller from the larger' if '−' in more[0][0] else 'Divide the longer by the shorter'}: how much is left?")
        rows += more
        got.append(g)
        why = end
    return slots([f"{x} and {y}: ▢▢" for x, y in pairs], "What is the largest number that goes into both?", got, shown(rows, why))


def wrong_common(*pairs):
    def j(f): return joined(f(*p) for p in pairs)
    return {"what is left first": j(lambda x, y: search(x, y)[0][0][1]), "the smaller": j(min), "one": j(lambda x, y: 1), "a smaller one": j(lambda x, y: next(k for k in range(gcd(x, y) - 1, 0, -1) if gcd(x, y) % k == 0) if gcd(x, y) > 1 else 0), "how often": j(lambda x, y: max(x, y) // min(x, y))}


def two_in_common(r):
    """One that ends with two equal numbers and one that ends with nothing left."""
    out = []
    for equal in (True, False):
        g = r.randrange(12, 40)
        x, y = g * r.randrange(2, 20), g * r.randrange(2, 20)
        rows, _, why = search(x, y)
        if x == y or gcd(x, y) != g or why.startswith("Both") != equal or not 2 <= len(rows) <= 5 or not any("÷" in k[0] for k in rows):
            return None
        out.append((x, y))
    return r.sample(out, 2)


def common_multiple(x, y):
    g = gcd(x, y)
    return work([f"{x}  {y}"], "What is the smallest number that both go into?", lcm(x, y), [("both", g, f"Find the largest number that goes into both {x} and {y}."), (f"÷{g}", x // g, f"{y} already holds that {g}. Divide {x} by it, to see what {x} still needs."), (f"×{y}", lcm(x, y), f"Multiply that by {y}: now it holds all of both.")], f"{lcm(x, y)} is the least common multiple of {x} and {y}.")


def wrong_lcm(x, y):
    return {"their product": x * y, "the common divisor": gcd(x, y), "the larger": max(x, y), "twice too much": 2 * lcm(x, y), "added": x + y}


def two_for_lcm(r):
    g, a, b = r.randrange(6, 30), r.randrange(3, 15), r.randrange(3, 15)
    return (g * a, g * b) if a > b and gcd(a, b) == 1 else None


# ---- fractions in lowest terms -------------------------------------------------------------------------------------------------------

DIGITS = {1, 2, 3, 4, 5, 6, 8, 9}       # where the search ends when 2, 3 and 5 don't go into both


def divided(a, b):
    """The program's way to lowest terms: cross out zeros, divide both by 2, 5 and 3 as often as they go, and then look for anything larger. Rows of the top
    and the bottom, both numbers, and why they are the smallest."""
    rows, z, last = [], 0, 0
    while a % 10 == 0 and b % 10 == 0:
        a, b, z = a // 10, b // 10, z + 1
    if z:
        rows += [("top", a, f"Both end in { {1: 'a 0', 2: 'two 0s', 3: 'three 0s'}[z] }, so {10 ** z} goes into both. Cross {'one' if z == 1 else 'them'} off the top."), ("bottom", b, "Cross as many off the bottom.")]
    while k := next((k for k in (2, 5, 3) if a % k == b % k == 0 and a > 1), 0):
        say = f"Again: {k} still goes into both {a} and {b}." if k == last else f"{k} goes into both {a} and {b}."
        a, b, last = a // k, b // k, k
        rows += [("top", a, f"{say} Divide the top by {k}."), ("bottom", b, f"Divide the bottom by {k} as well, so the amount stays the same.")]
    if one := next((v for v in (a, b) if v in DIGITS), 0):
        return rows, a, b, f"{one} has one digit and isn't 7, so there is nothing more to look for." if one > 1 else "Only 1 goes into 1, so there is nothing more to look for."
    more, g, why = search(a, b, DIGITS)
    if more:
        more[0] = (*more[0][:2], f"2, 3 and 5 don't go into both {a} and {b}. Something larger still may. {'Take the smaller from the larger' if '−' in more[0][0] else 'Divide the longer by the shorter'}: how much is left?")
    rows += more
    if g > 1:
        a, b = a // g, b // g
        rows += [("top", a, f"{why} Divide the top by it."), ("bottom", b, f"Divide the bottom by {g}.")]
        why = "Nothing larger goes into both."
    return rows, a, b, why


def lowest(a, b):
    rows, p, q, why = divided(a, b)
    return slots([F(a, b), "={▢▢▢/▢▢▢}"], "Write it with the smallest numbers it can have.", [p, q], shown(rows, f"{why} {a}/{b} = {p}/{q}."))


def wrong_lowest(a, b):
    out = {"unchanged": f"{a}|{b}"}
    x, y = a, b
    for k in (10, 2, 3, 5):
        if x % k == 0 and y % k == 0:
            x, y = x // k, y // k
            if gcd(x, y) > 1:
                out[f"stops after {k}"] = f"{x}|{y}"
    out["takes the same from both"] = f"1|{b - a + 1}"
    out["top only"] = f"{a // gcd(a, b)}|{b}"
    return out


def to_lower(r):
    """2, 3 and 5 go into both more than once in all, and nothing larger does."""
    g, a, b = r.choice((4, 6, 8, 9, 12, 15, 18, 24, 25, 27, 36, 45)), r.randrange(1, 30), r.randrange(2, 40)
    return (a * g, b * g) if a < b and gcd(a, b) == 1 and 100 < b * g < 1000 and (a * g % 10 or b * g % 10) and len(divided(a * g, b * g)[0]) <= 9 else None


def wrong_zeros(a, b):
    out = wrong_lowest(a, b)
    x, y = a, b
    while x % 10 == 0 and y % 10 == 0:
        x, y = x // 10, y // 10
    out["only the 0s"] = f"{x}|{y}"
    return out


def with_zeros(r):
    t, p = r.choice((10, 100)), r.choice((2, 3, 4, 6, 9, 12))
    a, b = r.randrange(1, 12), r.randrange(2, 20)
    n, m = a * p, b * p
    return (n * t, m * t) if a < b and gcd(a, b) == 1 and (n % 10 or m % 10) and n * t < 1000 and m * t < 10000 and len(divided(n, m)[0]) <= 7 else None


def already(*fs):
    """Fractions that 2, 3 and 5 don't make smaller: is there something larger?"""
    rows, marks = [], []
    for a, b in fs:
        more, g, why = search(a, b, DIGITS)
        rows += more + [(f"{a}/{b}", "✓" if g == 1 else "×", f"{why} These are the smallest numbers: write ✓." if g == 1 else f"{why} It can still be made smaller: write ×.")]
        marks.append("✓" if g == 1 else "×")
    return slots([f"{F(a, b)} ▢▢" for a, b in fs], "2, 3 and 5 don't go into both. Are these the smallest numbers? Write ✓ or ×.", marks, shown(rows, "When nothing larger than 1 goes into both, the numbers can't be made smaller."), signs="✓×")


def wrong_already(*fs):
    def j(f): return joined("✓" if f(a, b) else "×" for a, b in fs)
    return {"all": j(lambda a, b: 1), "none": j(lambda a, b: 0), "both prime": j(lambda a, b: is_prime(a) and is_prime(b)), "one is prime": j(lambda a, b: is_prime(a) or is_prime(b)), "turned round": j(lambda a, b: gcd(a, b) > 1)}


def two_already(r):
    """One that is done and one that isn't, in which not many steps settle it."""
    out = []
    for g in (1, r.choice((7, 11, 13, 17, 19))):
        a, b = g * r.randrange(2, 90 // g + 2), g * r.randrange(3, 300 // g + 3)
        if not 10 < a < b or any(a % p == b % p == 0 for p in (2, 3, 5)) or gcd(a, b) != g:
            return None
        out.append((a, b))
    if not 5 <= sum(len(search(a, b, DIGITS)[0]) for a, b in out) <= 8:
        return None
    r.shuffle(out)
    return out


def no_small(a, b):
    rows, g, why = search(a, b, DIGITS)
    return slots([F(a, b), "={▢▢▢/▢▢▢}"], "2, 3 and 5 don't go into both. Something larger does. Write it with the smallest numbers.", [a // g, b // g],
                 shown([*rows, ("top", a // g, f"{why} Divide the top by it."), ("bottom", b // g, f"Divide the bottom by {g}.")], f"{a}/{b} = {a // g}/{b // g}."))


def to_find_large(r):
    g, a, b = r.choice((7, 11, 13, 17, 19, 23)), r.randrange(2, 12), r.randrange(3, 20)
    return (g * a, g * b) if a < b and gcd(a, b) == 1 and not any(a % p == b % p == 0 for p in (2, 3, 5)) and len(search(g * a, g * b, DIGITS)[0]) <= 6 else None


def done(a, b):
    return any(v in DIGITS for v in (a, b))


def nothing_more(*fs):
    """Fractions that 2, 3 and 5 don't make smaller: where a number has one digit, only 7 is left to try."""
    rows = []
    for a, b in fs:
        one = next((v for v in (a, b) if v in DIGITS), 0)
        rows.append((f"{a}/{b}", "✓" if one else "×", "Nothing but 1 goes into 1, so it is done." if one == 1 else f"{one} has one digit. Nothing but 2, 3 and 5 could go into it, and they don't go into both, so it is done." if one else "7 itself may still go into both, so look further." if 7 in (a, b) else "Both are longer than one digit. Something larger, such as 7 or 11, may go into both, so look further."))
    f = [f"{F(a, b)} ▢▢" for a, b in fs]
    return slots([f"{f[0]}  {f[1]}", f"{f[2]}  {f[3]}"], "2, 3 and 5 don't go into both. Is it certain that nothing else does? Write ✓ if it is, or × if you have to look further.", [r[1] for r in rows], shown(rows, "Of the numbers with one digit, only 7 has to be looked at."), signs="✓×")


def wrong_nothing_more(*fs):
    def j(f): return joined("✓" if f(a, b) else "×" for a, b in fs)
    return {"all": j(lambda a, b: 1), "none": j(lambda a, b: 0), "7 as well": j(lambda a, b: min(a, b) < 10), "the top only": j(lambda a, b: a in DIGITS), "the bottom only": j(lambda a, b: b in DIGITS), "both have one digit": j(lambda a, b: max(a, b) < 10), "turned round": j(lambda a, b: not done(a, b))}


def four_to_look_at(r):
    """A digit on top, a digit below, a 7 and two longer numbers."""
    def long(): return r.randrange(11, 100)
    d = [x for x in DIGITS if x > 1]
    out = [(r.choice(d), long()), (long(), r.choice(d)), r.choice(((7, long()), (long(), 7))), (long(), long())]
    if any(a % p == b % p == 0 for a, b in out for p in (2, 3, 5)) or out[3][0] >= out[3][1]:
        return None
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
        more, p, q, why = divided(n, m)
        rows += more
        got += [p, q]
        board.append(f"{F(a, b)}{sign}{F(c, d)}={{▢▢▢/▢▢▢}}")
    return slots(board, f"{'Add' if sign == '+' else 'Subtract'}. Write {'it' if len(sums) == 1 else 'each'} with the smallest numbers it can have.", got, shown(rows, (f"{why} " if len(sums) == 1 else "") + " and ".join(f"{got[i]}/{got[i + 1]}" for i in range(0, len(got), 2)) + "."))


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


def grows(r):
    a, k = r.randrange(11, 300), r.randrange(12, 300)
    return (a, a + k, a + 2 * k)


def multiplies(r):
    a, m = r.randint(3, 12), r.randint(3, 9)
    return (a, a * m, a * m * m)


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


# ---- factors, where they begin and where they stop ---------------------------------------------------------------------------------------

def first_and_last(*ns):
    """The pair with 1, and the last number that has to be tried."""
    rows, got = [], []
    for n in ns:
        m = isqrt(n)
        rows += [(f"{n}: 1×", n, f"1 goes into every number, so the first pair of {n} is 1 and {n}."), ("up to", m, (f"{m} times {m} is {n}. " if m * m == n else f"{m} times {m} is {m * m}, and ") + f"{m + 1} times {m + 1} is {(m + 1) ** 2}, past {n}. A factor larger than {m} has a smaller partner, which is found before. So {m} is the last to try.")]
        got += [n, m]
    return slots([x for n in ns for x in (f"{n} = 1×▢▢▢", f"try up to ▢▢")], "Write the first pair of factors. Then write the last number that you have to try to find the others.", got, shown(rows, "Past that, every factor is a partner that you already have."))


def wrong_first_and_last(*ns):
    def by(f): return joined(x for n in ns for x in (n, f(n)))
    return {"one too few": by(lambda n: isqrt(n) - 1), "one too many": by(lambda n: isqrt(n) + 1), "half of it": by(lambda n: n // 2), "always 9": by(lambda n: 9), "stops before a square": by(lambda n: isqrt(n - 1)), "all of them": by(lambda n: n)}


def two_to_stop(r):
    out = [r.randrange(4, 10) ** 2, r.randrange(20, 100)]
    r.shuffle(out)
    return out if isqrt(out[0]) != isqrt(out[1]) else None


SKILLS = {
    "group22.1": (try_guess, (187, (6, 1234), (7, 1240)), (28, (3, 95), (4, 100)), (156, (5, 700), (4, 700)), two_tries, wrong_try),
    "judged.2": (too_big, (1290, 187), (250, 129), (700, 149), one_too_big, wrong_too_big),
    "estimate.1": (guess, [(130, 18), (950, 312)], [(95, 28)], [(158, 17), (170, 36)], two_guesses, wrong_guess),
    "fewer.1": (make_smaller, [(130, 18), (2211, 387)], [(95, 28)], [(214, 27)], two_to_make_smaller, wrong_smaller),
    "divide.2": (divide_long, (9649, 47), (361, 28), (4929, 36), to_divide_long, wrong_long),
    "pair.1": (go_past, [(35, 3), (44, 3)], [(21, 2), (54, 4)], [(63, 4), (65, 3)], two_past, wrong_past),
    "pair.3": (factor_pairs, (42,), (15,), (28,), lambda r: (lambda n: (n,) if len(pairs_of(n)) >= 4 or n in (64, 63, 45, 50, 52, 68, 75, 76, 81, 92, 98, 99) else None)(r.randrange(40, 100)), wrong_pairs),
    "factors.1": (first_and_last, (42, 81), (15,), (28, 50), two_to_stop, wrong_first_and_last),
    "prime.2": (primes, (51, 37, 77, 83), (15, 13, 22, 21), (27, 41, 49, 29), six_for_primes, wrong_primes),
    "difference.1": (next_pair, [(91, 52), (415, 452)], [(68, 24)], [(35, 82)], two_differences, wrong_difference),
    "gcd.1": (next_pair, [(310, 84), (13, 160)], [(84, 9)], [(25, 190)], two_leftovers, wrong_leftover),
    "lcm.1": (common_multiple, (84, 36), (9, 6), (20, 15), two_for_lcm, wrong_lcm),
    "onward.2": (no_small, (52, 91), (22, 33), (35, 84), to_find_large, lambda a, b: {"unchanged": f"{a}|{b}", "the difference": f"1|{b - a}", "top only": f"{a // gcd(a, b)}|{b}"}),
    "lowest.2": (lowest, (84, 180), (12, 18), (45, 105), to_lower, wrong_lowest),
    "lowest.1": (lowest, (120, 210), (30, 70), (400, 600), with_zeros, wrong_zeros),
    "plusparts.1": (join_parts, ("+", (7, 30, 11, 30)), ("+", (1, 8, 3, 8)), ("+", (7, 12, 1, 12)), equal_bottoms("+"), wrong_join),
    "minusparts.1": (join_parts, ("−", (23, 30, 11, 30)), ("−", (7, 8, 3, 8)), ("−", (11, 12, 1, 12)), equal_bottoms("−"), wrong_join),
    "plusparts.2": (join_parts, ("+", (1, 6, 3, 4)), ("−", (1, 2, 1, 3)), ("+", (3, 10, 1, 5)), lambda r: two_bottoms(r.choice("+−"))(r), wrong_join),
    "product.1": (first_part, ("90+26×4−38",), ("8+3×5",), ("70−4×12+9",), expression("×"), wrong_first_part),
    "product.2": (first_part, ("90+76÷4−38",), ("8+15÷3",), ("70−48÷4+9",), expression("÷"), wrong_first_part),
    "whole.1": (first_part, ("(48+27)×6−90",), ("(8+4)×5",), ("3×(12+9)−7",), expression("+"), wrong_first_part),
    "whole.2": (first_part, ("(90−38)×4+7",), ("(9−4)×5",), ("50−12+9−6",), expression("−"), wrong_first_part),
    "value.1": (value, ("200−(12+18)×4+60÷5",), ("20−2×(3+4)",), ("(50−4×8)÷6+7",), any_expression, wrong_value),
    "grow.2": (patterns, [(4, 24, 144), (17, 45, 73)], [(2, 6, 10), (3, 6, 12)], [(5, 15, 45), (8, 20, 32)], mixed_patterns(grows, multiplies), wrong_patterns),
    "tosmaller.1": (smaller_unit, [(14, "ft", "in"), (23, "kg", "g")], [(3, "week", "days"), (5, "m", "cm")], [(15, "h", "min"), (8, "gal", "qt")], two_units, wrong_smaller_unit),
    "joinunits.1": (join_unit, (14, 7, "ft", "in"), (3, 2, "week", "days"), (5, 40, "h", "min"), odd_unit(12, 60), wrong_join_unit),
    "tolarger.1": (larger_unit, (14, 7, "ft", "in"), (3, 2, "week", "days"), (5, 40, "h", "min"), odd_unit(4, 40), wrong_larger_unit),
    "sidefromperimeter.1": (side_from, (186, 38), (20, 6), (94, 29), lambda r: (lambda x, y: (2 * (x + y), x))(r.randrange(103, 999), r.randrange(103, 999)), lambda p, x: {"takes it once": p - x, "takes it twice": p - 2 * x, "half": p // 2, "a quarter": p // 4}),
    "smallprime.1": (digit_primes, (2, 9, 7, 1), (3, 4, 5, 6), (1, 2, 8, 3), six_digits, wrong_digit_primes),
    "notprime.1": (divided_by, (51, 77, 65), (21, 35), (91, 57, 38), four_not_prime, wrong_divided_by),
    "dividesother.1": (common_divisors, [(84, 36), (51, 204)], [(15, 30)], [(104, 24)], two_in_common, wrong_common),
    "nosmall.1": (nothing_more, [(9, 14), (22, 35), (7, 30), (44, 3)], [(4, 15), (11, 21), (8, 9), (13, 20)], [(7, 12), (25, 6), (33, 70), (5, 48)], four_to_look_at, wrong_nothing_more),
    "lowestcheck.1": (already, [(33, 52), (26, 91)], [(22, 33), (13, 20)], [(51, 85), (34, 57)], two_already, wrong_already),
    "turnangle.1": (part_turn, (5, 12), (1, 10), (7, 20), some_turn, lambda a, b: {"one part": 360 // b, "the bottom only": 360 - b, "of a half turn": 180 // b * a, "of 100": 100 * a // b, "the rest": 360 - 360 // b * a}),
    "takeaway.1": (what_is_left, (1234, 187), (95, 28), (700, 156), lambda r: (lambda d, q: (d * q + r.randrange(d // 2, d), d))(r.randrange(112, 999), r.randint(4, 9)), lambda n, d: {"takes it once": n - d, "the product": n // d * d, "how often": n // d, "adds": n + n // d * d, "the smaller from the larger": int("".join(str(abs(int(a) - int(b))) for a, b in zip(str(n), str(n // d * d).zfill(len(str(n)))))), "one too few": n % d + d}),
}

# Skills that a skill's problems need although it doesn't come after them: the game waits until they are learned.
AFTER = {
    "round.1": ["up.2"], "addwholes.1": ["group40.1"], "addmixed.1": ["group40.1"], "lend.1": ["climb.2"],
    "subtractmixed.1": ["climb.2"], "test.6": ["keepplace.1"], "test.7": ["keepplace.1"], "testsix.1": ["test.1"],
    "group22.1": ["climb.2", "along.1"], "takeaway.1": ["borrow.1"], "divide.2": ["keepplace.1", "fewer.1"],
    "repeating.1": ["keepplace.1"], "tomixed.1": ["keepplace.1"], "tooshort.1": ["decide.4"], "plusparts.2": ["minusparts.1"],
    "gcd.1": ["divide.2"],
    "value.1": ["product.1", "product.2", "whole.1", "whole.2"], "marksnext.1": ["keepplace.1"], "smallerparts.1": ["divide.2"],
    "marks.1": ["along.1"], "settle.1": ["samecount.1"]}
