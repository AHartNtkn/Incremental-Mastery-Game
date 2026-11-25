"""Outward verification of the hold and maintenance bounds in research note 49.

Run with python3. Decimal's ln and exp are correctly rounded to nearest.
Every endpoint is widened by one representable number after each operation.
The cap, grid cell ends, FSRS parameters and comparisons are exact decimals.
"""

from decimal import Decimal, ROUND_CEILING, getcontext
from fractions import Fraction
from math import ceil

getcontext().prec = 36


class Interval:
    def __init__(self, lo, hi=None):
        self.lo = Decimal(lo)
        self.hi = self.lo if hi is None else Decimal(hi)

    @classmethod
    def enclose(cls, lo, hi):
        return cls(lo.next_minus(), hi.next_plus())

    def __add__(self, other):
        return self.enclose(self.lo + other.lo, self.hi + other.hi)

    def __sub__(self, other):
        return self.enclose(self.lo - other.hi, self.hi - other.lo)

    def __mul__(self, other):
        vals = [a*b for a in (self.lo, self.hi) for b in (other.lo, other.hi)]
        return self.enclose(min(vals), max(vals))

    def __truediv__(self, other):
        assert other.lo > 0
        return self * self.enclose(1 / other.hi, 1 / other.lo)

    def exp(self):
        return self.enclose(self.lo.exp(), self.hi.exp())

    def ln(self):
        return self.enclose(self.lo.ln(), self.hi.ln())

    def power(self, exponent):
        return (exponent * self.ln()).exp()

    def minimum(self, other):
        return Interval(min(self.lo, other.lo), min(self.hi, other.hi))


I = Interval
one = I(1)
cap = I(3650)
growth = I("1.6474").exp()
lapse = I("2.1072") * I(10).power(I("-0.0793"))


def recall(s, age, game):
    if game:
        return (one + I(19)*age/(I(81)*s)).power(I("-0.5"))
    return one / (one + age/(I(9)*s))


def certify(game):
    upper = {j: Decimal("-Infinity") for j in range(2, 7)}
    left = Decimal("0.05")
    while left < cap.lo:
        right = min(cap.lo, left * Decimal("1.025"))
        a, b = I(left), I(right)
        growth_ratio = growth * b.power(I("-0.1367"))
        lapse_ratio = lapse * ((one + a).power(I("0.3246")) - one) / b
        for j in upper:
            r = recall(a, I(j-1), game)
            miss = one - recall(b, I(j-1), game)
            up = (one + growth_ratio * ((I("1.0461") * miss).exp() - one)).minimum(cap / b)
            down = one.minimum(lapse_ratio * (I("1.587") * miss).exp())
            drift = r * up.ln() + (one-r) * down.ln()
            deficit = one - recall(a, I(j)/I(2), game)
            bound = deficit - I(24)*drift/I(j)
            upper[j] = max(upper[j], bound.hi)
        left = right
    print("game" if game else "C2", [str(v) for v in upper.values()])
    assert max(upper.values()) < Decimal("0.01")


def verify_review_order():
    # Uniform derivatives in the 301-day comparison. All endpoints round
    # outwards. No memory state or age is sampled in these checks.
    b, w, q, ell = I("1.0461"), I("0.1367"), I("0.3246"), I("1.587")
    curvature = (one-w)*b/I(2) - (b-one)
    assert curvature.lo > Decimal("0.4")
    assert (I("0.35")*curvature - w).lo > 0
    assert (b*w*w/(I(4)*curvature)).hi < Decimal("0.013")
    assert I("0.17").power(I(0)-w).hi < Decimal("1.29")
    assert (I(10)*growth).hi < 52
    assert (one - I("0.013")*I(52)*I("1.29")).lo > 0

    assert (q*I(100)/I(101)*I(5)/I(4) - ell/I(4)).lo > 0
    assert (q - I(3)*ell/I(16)).lo > 0
    assert (q - I(10)*ell/I(49)).lo > 0
    assert (q - ell/(I(3)*I(3).power(I("0.5")))).lo > 0
    assert (I(3601).power(q)).lo > 10
    assert (q/(one-I("0.1")) - ell/I(4)).hi < 0
    assert (I(2)*(one-I("0.031"))*I("0.8975")).lo > 1
    print("C2 order: increasing at review ages 0..300; negative lapse derivative at S=3600, age=32400")


def verify_reachable_lapse_reversal():
    anchor = I("5.1618")
    kappa = I("0.969")
    again_shift = I(2)*I("0.8975")

    def practice(state, age, good):
        stability, difficulty = state
        miss = one - recall(stability, I(age), False)
        if good:
            update = growth * (I(11)-difficulty) * stability.power(I("-0.1367"))
            stability = cap.minimum(stability*(one + update*((I("1.0461")*miss).exp()-one)))
        else:
            update = I("2.1072") * difficulty.power(I("-0.0793"))
            update *= ((one+stability).power(I("0.3246"))-one) * (I("1.587")*miss).exp()
            stability = stability.minimum(update)
            difficulty += again_shift
        difficulty = I(10).minimum(anchor + kappa*(difficulty-anchor))
        return stability, difficulty

    def prepare(extra_lapse):
        state = (I("3.7145"), anchor)
        if extra_lapse:
            state = practice(state, 1, False)
        for _ in range(3):
            state = practice(state, 10000, True)
        assert state[0].lo == cap.lo
        state = practice(state, 1, False)
        stability, difficulty = practice(state, 10000, True)
        # At zero age each Good leaves stability unchanged. Iterate the affine
        # difficulty update in closed form to retain its strict separation.
        return stability, anchor + kappa.power(I(1000))*(difficulty-anchor)

    better = prepare(False)
    worse = prepare(True)
    assert better[1].hi < worse[1].lo
    assert Decimal("628.63") < better[0].lo <= better[0].hi < Decimal("628.64")
    assert Decimal("395.56") < worse[0].lo <= worse[0].hi < Decimal("395.58")
    after_better = practice(better, 4600, False)[0]
    after_worse = practice(worse, 4600, False)[0]
    assert Decimal("26.76") < after_better.lo <= after_better.hi < Decimal("26.78")
    assert Decimal("27.02") < after_worse.lo <= after_worse.hi < Decimal("27.05")
    print("Reachable L1 histories: common lapse at age 4600 reverses the stability order")


def verify_quit_witness():
    s = Fraction(1, 2**4096)
    p = 9 * s / (1 + 9*s)
    # Bound 7 p B_s using s^(1-alpha) < 2^-559 and the post-growth bound.
    upper = 63 * (Fraction(6, 2**559) + s * 2**194)
    assert upper < Fraction(1, 2) - 9*s*4097
    for h in [Fraction(1, 1334), Fraction(1, 667), Fraction(2, 667)]:
        beta = 1 - h
        loss = h * beta * (1-p) / (1 - beta**2 * (1-p))
        assert loss > Fraction(497, 1000)
        print("S1", "hazard", h, "loss exceeds", loss.numerator * 100000 // loss.denominator / 1000, "%")


def verify_game_exponent():
    # For one unit, the squared reciprocal of the block probability is a
    # rational product. All 22 stage sizes and exponents are exact here.
    left = Fraction(1, 1000)
    block = 0
    reciprocal = Fraction(1)
    while left < 3650:
        right = min(2 * left, 3650)
        count = ceil(4 * (81 * right + 19) / 285)
        reciprocal *= (1 + 19 / (81 * left)) ** count
        block += count
        left = right
    assert block == 8935 and reciprocal < 2**48


def node_ceiling(size, game):
    scale = I(81)*cap/I(19) if game else I(9)*cap
    exponent = Decimal(1) - Decimal(size) / (2 if game else 1)
    log_ratio = (one + one/scale).ln()
    if not exponent:
        return scale * log_ratio
    difference = (I(exponent) * log_ratio).exp() - one
    if exponent < 0:
        difference = I(0) - difference
    return scale * difference / I(abs(exponent))


def verify_hold(game):
    floor = I("0.001")
    left = floor
    block = 0
    log_probability = I(0)
    while left.lo < cap.lo:
        right = I(min(cap.lo, 2 * left.lo))
        increment = growth * right.power(I("-0.1367")) * (
            (I("1.0461") * (one - recall(right, one, game))).exp() - one)
        counts = (right/left).ln() / (one + increment).ln()
        count = int(counts.hi.to_integral_value(rounding=ROUND_CEILING))
        assert count - 1 < counts.lo
        block += count
        log_probability += I(count) * recall(left, one, game).ln()
        left = right

    rho = I("0.9")
    checks = [
        ([1], [1], "12.89342" if game else "13.07572"),
        ([1, 2, 1, 2, 3, 2, 4], [1, 2, 1, 2, 2, 2, 3], "62.43878" if game else "85.32373"),
        (list(range(1, 21)), list(range(1, 21)), "169.61723" if game else "234.95924"),
    ]
    assert block == (21666 if game else 22868)
    for sizes, depths, reported in checks:
        n = len(sizes)
        ceilings = [node_ceiling(k, game) for k in sizes]
        gain = sum(ceilings, I(0))
        lower = sum((g * I(depth) / rho for g, depth in zip(ceilings, depths)), I(0))
        training = I(2*block) * (I(-n) * log_probability).exp()
        if n == 1:
            single = one/rho + I(65701) * I(1 + 12 * 4**12)
            days = single.minimum(one/rho + one + training)
        else:
            repeated_pass = rho * recall(floor, I(n), game).power(I(max(sizes)-1))
            days = I(n*(n+1))/repeated_pass + one + training
        upper = gain * days
        log_ratio = (upper/lower).ln()/I(10).ln()
        assert log_ratio.lo > Decimal(reported) - Decimal("0.000005")
        assert log_ratio.hi < Decimal(reported) + Decimal("0.000005")
        print("game" if game else "C2", n, "log10(U/L)", log_ratio.lo, log_ratio.hi)


if __name__ == "__main__":
    verify_review_order()
    verify_reachable_lapse_reversal()
    verify_quit_witness()
    verify_game_exponent()
    for game_curve in (False, True):
        verify_hold(game_curve)
        certify(game_curve)
