"""Grade 4: all_claim_test's step rules (P step 3, "Each step's rule"; format and checker in procedure/rules.py).

Written by job 3 from the divided solutions. A claim's truth is written [true], or [false, n] with n a number that
shows it false. A claim is read as "every <kind of whole number> [<range>] <property>"; a claim in other words is
outside what the rules read (the checker reports it as such, never as right).
"""
import math as _math
import re as _re

_NUM = r"\d[\d,]*"


def _int(s):
    return int(s.replace(",", ""))


def _numbers(s):
    return [_int(x) for x in _re.findall(_NUM, s)]


def _is_prime(n):
    return n >= 2 and all(n % p for p in range(2, int(_math.isqrt(n)) + 1))


def _kind(text):
    """A test for 'a whole number of the stated kind', from the claim's words for it."""
    t = text.strip()
    m = _re.fullmatch(r"(?:whole )?numbers? with factors? (.+)", t)
    if m:
        fs = _numbers(m.group(1))
        return lambda n: all(n % f == 0 for f in fs)
    m = _re.fullmatch(r"multiples? of (" + _NUM + ")", t)
    if m:
        k = _int(m.group(1))
        return lambda n: n % k == 0
    m = _re.fullmatch(r"factors? of (" + _NUM + ")", t)
    if m:
        k = _int(m.group(1))
        return lambda n: k % n == 0
    simple = {"whole number": lambda n: True, "number": lambda n: True, "counting number": lambda n: True,
              "prime number": _is_prime, "prime": _is_prime, "even number": lambda n: n % 2 == 0,
              "odd number": lambda n: n % 2 == 1, "composite number": lambda n: n > 1 and not _is_prime(n)}
    if t in simple:
        return simple[t]
    raise ValueError(f"no reading of the kind {text!r}")


def _range(text):
    """(least, greatest or None) for the claim's range words, or the whole numbers from 1."""
    t = text.strip()
    if not t:
        return 1, None
    pats = [(r"less than (" + _NUM + ")", lambda a: (1, a - 1)), (r"(?:up to|at most) (" + _NUM + ")", lambda a: (1, a)),
            (r"greater than (" + _NUM + ")", lambda a: (a + 1, None)), (r"at least (" + _NUM + ")", lambda a: (a, None))]
    for p, f in pats:
        m = _re.fullmatch(p, t)
        if m:
            return f(_int(m.group(1)))
    m = _re.fullmatch(r"(?:from|between) (" + _NUM + ") (?:to|and) (" + _NUM + ")", t)
    if m:
        return _int(m.group(1)), _int(m.group(2))
    raise ValueError(f"no reading of the range {text!r}")


def _property(text):
    """A test for the property the claim says every such number has."""
    t = text.strip()
    neg = False
    if t.startswith("is not "):
        neg, t = True, "is " + t[7:]
    if t.startswith("is "):
        u = t[3:]
        u = _re.sub(r"^an? ", "", u)
        tests = {"odd": lambda n: n % 2 == 1, "even": lambda n: n % 2 == 0, "prime": _is_prime,
                 "prime number": _is_prime, "composite": lambda n: n > 1 and not _is_prime(n),
                 "composite number": lambda n: n > 1 and not _is_prime(n),
                 "odd number": lambda n: n % 2 == 1, "even number": lambda n: n % 2 == 0}
        if u in tests:
            f = tests[u]
        elif _re.fullmatch(r"multiple of (" + _NUM + ")", u):
            k = _numbers(u)[0]
            f = lambda n: n % k == 0  # noqa: E731
        elif _re.fullmatch(r"factor of (" + _NUM + ")", u):
            k = _numbers(u)[0]
            f = lambda n: k % n == 0  # noqa: E731
        elif _re.fullmatch(r"(?:less than|smaller than) (" + _NUM + ")", u):
            k = _numbers(u)[0]
            f = lambda n: n < k  # noqa: E731
        elif _re.fullmatch(r"(?:greater than|more than|larger than) (" + _NUM + ")", u):
            k = _numbers(u)[0]
            f = lambda n: n > k  # noqa: E731
        else:
            raise ValueError(f"no reading of the property {text!r}")
    elif _re.fullmatch(r"has factors? (.+)", t):
        fs = _numbers(t)
        f = lambda n: all(n % x == 0 for x in fs)  # noqa: E731
    else:
        raise ValueError(f"no reading of the property {text!r}")
    return (lambda n: not f(n)) if neg else f


def _read_claim(claim):
    """(kind, least, greatest or None, property) for a claim 'every <kind> [<range>] <property>'."""
    t = " ".join(claim.lower().replace("every ", "", 1).split()) if claim.lower().startswith("every ") else None
    if t is None:
        raise ValueError(f"not a claim about every number of a kind: {claim!r}")
    m = _re.search(r" (is|has) ", t)
    if not m:
        raise ValueError(f"no property in {claim!r}")
    subj, prop = t[:m.start()], t[m.start() + 1:]
    r = _re.search(r" (less than|up to|at most|greater than|at least|from|between) ", " " + subj + " ")
    kind, rng = (subj[:r.start()].strip(), subj[r.start():]) if r else (subj, "")
    lo, hi = _range(rng)
    return _kind(kind), lo, hi, _property(prop)


def _reach(claim, lo, hi):
    """The numbers searched for a counterexample: every number in a bounded range; otherwise far past every
    number the claim names, which covers every claim built from factors (they repeat with the numbers' common
    multiple) and the primes' and parities' claims of the skill."""
    if hi is not None:
        return range(lo, hi + 1)
    ns = _numbers(claim) or [1]
    period = 1
    for k in ns:
        period = period * k // _math.gcd(period, k)
    return range(lo, max(lo, 1000, 2 * period * max(ns)) + 1)


def _claim_check(result, claim):
    """True where result is the claim's truth: [true] if every such number has the property; otherwise false with
    one number of the kind, in the range, that lacks it."""
    kind, lo, hi, prop = _read_claim(claim)
    fails = any(kind(n) and not prop(n) for n in _reach(claim, lo, hi))
    if not fails:
        return result == [True]
    if not (isinstance(result, list) and len(result) == 2 and result[0] is False and isinstance(result[1], int) and not isinstance(result[1], bool)):
        return False
    n = result[1]
    return n >= lo and (hi is None or n <= hi) and kind(n) and not prop(n)


def _takes(claim):
    """A claim that every number with one factor has some other factors, with no range."""
    t = " ".join(claim.lower().split())
    return _re.fullmatch(r"every (?:whole )?numbers? with factor " + _NUM + r" has factors? .+", t) is not None


def _sub_product(f, factors):
    """Whether f is the product of some of the factors (each used at most once)."""
    def go(i, left):
        if left == 1:
            return True
        return i < len(factors) and ((left % factors[i] == 0 and go(i + 1, left // factors[i])) or go(i + 1, left))
    return go(0, f)


def _product_check(result, n, factors):
    if not (isinstance(result, list) and len(result) >= 2 and all(isinstance(x, int) and x > 1 for x in result)):
        return False
    p = 1
    for x in result:
        p *= x
    return p == n and all(_sub_product(f, result) for f in factors)


RULES = {
    "all_claim_test": {
        "result": {
            "words": "whether the property holds for every whole number of the stated kind in the range: [true] if "
                     "it does; otherwise [false, n] with n any one number of that kind, in the range, without the "
                     "property",
            "check": _claim_check,
            "takes": _takes,
        },
        "product": {
            "words": "the factor every such number has, written as a product of whole numbers greater than 1, so "
                     "that each factor the claim concludes is the product of some of them (any such product is "
                     "right)",
            "check": _product_check,
        },
        "conclude": {
            "words": "for a claim that every number with one factor also has some other factors: [true] when each "
                     "of those factors goes into the first factor exactly; otherwise [false, n] with n the first "
                     "factor itself, which has that factor and lacks the other",
            "run": lambda n, factors: [True] if all(n % f == 0 for f in factors) else [False, n],
        },
    },
}
