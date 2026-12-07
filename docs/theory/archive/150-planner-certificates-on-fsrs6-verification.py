#!/usr/bin/env python3
"""Outward-rounded certificates for the exact model in note 150.

Run: python3 150-planner-certificates-on-fsrs6-verification.py
Python 3.10+; standard library only. No binary floating-point arithmetic.

Decimal +,-,*,/ use separate downward/upward contexts. Decimal exp and ln
are correctly rounded to nearest (Python's documented guarantee); taking
their adjacent representable values encloses the exact answer. Powers are
implemented as exp(exponent * ln(base)), never Decimal's power operation.

The infinite-product enclosure uses an analytic tail bound, not truncation
without an error estimate. It encloses a comparison product, not the exact
probability under an arbitrary scheduling policy.
"""

from __future__ import annotations

from dataclasses import dataclass
from decimal import (
    Context, Decimal, ROUND_CEILING, ROUND_FLOOR, ROUND_HALF_EVEN,
)
from fractions import Fraction
from typing import Union


PRECISION = 90
PREFIX_LENGTH = 4096
DOWN = Context(prec=PRECISION, rounding=ROUND_FLOOR,
               Emin=-999999, Emax=999999)
UP = Context(prec=PRECISION, rounding=ROUND_CEILING,
             Emin=-999999, Emax=999999)
NEAR = Context(prec=PRECISION, rounding=ROUND_HALF_EVEN,
               Emin=-999999, Emax=999999)
Scalar = Union[int, str, Decimal]


@dataclass(frozen=True)
class Interval:
    lo: Decimal
    hi: Decimal

    def __post_init__(self) -> None:
        if not self.lo.is_finite() or not self.hi.is_finite():
            raise ArithmeticError("Nonfinite interval endpoint")
        if self.lo > self.hi:
            raise ArithmeticError("Reversed interval")

    @staticmethod
    def exact(value: Scalar) -> "Interval":
        d = Decimal(value)
        return Interval(d, d)

    @staticmethod
    def coerce(value: Union["Interval", Scalar]) -> "Interval":
        return value if isinstance(value, Interval) else Interval.exact(value)

    def __add__(self, other: Union["Interval", Scalar]) -> "Interval":
        b = self.coerce(other)
        return Interval(DOWN.add(self.lo, b.lo), UP.add(self.hi, b.hi))

    __radd__ = __add__

    def __neg__(self) -> "Interval":
        # Unary Decimal minus can round in the ambient context; copy_negate
        # is exact and avoids that hidden dependency.
        return Interval(self.hi.copy_negate(), self.lo.copy_negate())

    def __sub__(self, other: Union["Interval", Scalar]) -> "Interval":
        return self + (-self.coerce(other))

    def __rsub__(self, other: Union["Interval", Scalar]) -> "Interval":
        return self.coerce(other) - self

    def __mul__(self, other: Union["Interval", Scalar]) -> "Interval":
        b = self.coerce(other)
        pairs = ((self.lo, b.lo), (self.lo, b.hi),
                 (self.hi, b.lo), (self.hi, b.hi))
        return Interval(min(DOWN.multiply(a, z) for a, z in pairs),
                        max(UP.multiply(a, z) for a, z in pairs))

    __rmul__ = __mul__

    def reciprocal(self) -> "Interval":
        if self.lo <= 0 <= self.hi:
            raise ArithmeticError("Division by an interval meeting zero")
        return Interval(DOWN.divide(Decimal(1), self.hi),
                        UP.divide(Decimal(1), self.lo))

    def __truediv__(self, other: Union["Interval", Scalar]) -> "Interval":
        return self * self.coerce(other).reciprocal()

    def __rtruediv__(self, other: Union["Interval", Scalar]) -> "Interval":
        return self.coerce(other) / self

    def exp(self) -> "Interval":
        lower_nearest = NEAR.exp(self.lo)
        upper_nearest = NEAR.exp(self.hi)
        return Interval(NEAR.next_minus(lower_nearest),
                        NEAR.next_plus(upper_nearest))

    def ln(self) -> "Interval":
        if self.lo <= 0:
            raise ArithmeticError("Logarithm needs a strictly positive interval")
        lower_nearest = NEAR.ln(self.lo)
        upper_nearest = NEAR.ln(self.hi)
        return Interval(NEAR.next_minus(lower_nearest),
                        NEAR.next_plus(upper_nearest))

    def power(self, exponent: Union["Interval", Scalar]) -> "Interval":
        return (self.ln() * self.coerce(exponent)).exp()

    def outward(self, places: int = 15) -> str:
        unit = Decimal((0, (1,), -places))
        lo = DOWN.quantize(self.lo, unit)
        hi = UP.quantize(self.hi, unit)
        return f"[{lo}, {hi}]"


I = Interval.exact
C = I(3650)
c = I("0.1542")
h = I("0.5425") * I("0.0912")
lam = (-h).exp()
z = (-h * c).exp()
F = I("0.9").power(-1 / c) - 1
LN2 = I(2).ln()


def recall(stability: Interval, age: Union[Interval, Scalar]) -> Interval:
    return (1 + F * Interval.coerce(age) / stability).power(-c)


def integral(stability: Interval, days: int = 1, units: int = 1) -> Interval:
    """Exact antiderivative, enclosed: integral_0^days R(S,t)^units dt."""
    exponent = 1 - c * units
    base = 1 + F * days / stability
    if exponent.lo == exponent.hi == 0:
        return stability / F * base.ln()
    return stability / (F * exponent) * (base.power(exponent) - 1)


def lesson_stability() -> Interval:
    stability = I("0.212")
    for _ in range(2):
        factor = h.exp() * stability.power("-0.0658")
        assert factor.lo > 1, "The same-day multiplier must exceed one"
        stability = stability * factor
    return stability


def log2_comparison_product(stability: Interval,
                            count: int = PREFIX_LENGTH) -> Interval:
    """Enclose log2 product_{m>=0} [1-R(S*lambda^m,1)].

    v=(S*lambda^count/F)^c bounds the first omitted success probability.
    Subsequent probabilities are at most v*z^k. For v<1,
      sum_{k>=0} -ln(1-p_k) <= v / ((1-v)*(1-z)).
    The partial log sum is an upper bound; subtracting this tail gives
    a lower bound. Interval arithmetic also encloses S0's exact value.
    """
    current = stability
    prefix = I(0)
    for _ in range(count):
        failure = 1 - recall(current, 1)
        assert failure.lo > 0
        prefix = prefix + failure.ln()
        current = current * lam
    v = (current / F).power(c)
    assert 0 < v.lo <= v.hi < 1
    tail = v / ((1 - v) * (1 - z))
    lower = prefix - tail
    result = Interval(lower.lo, prefix.hi) / LN2
    assert result.hi < 0
    return result


def require_range(name: str, interval: Interval, lower: str,
                  upper: str, places: int = 15) -> None:
    assert Decimal(lower) < interval.lo, (name, interval, lower)
    assert interval.hi < Decimal(upper), (name, interval, upper)
    print(f"{name}: {interval.outward(places)}")


def course_values(sizes: list[int], depths: list[int]) -> tuple[Interval, Interval]:
    assert len(sizes) == len(depths)
    ceilings = [integral(C, units=size) for size in sizes]
    total_ceiling = sum(ceilings, I(0))
    supplied_lower = sum((g * d for g, d in zip(ceilings, depths)), I(0)) / I("0.9")
    return total_ceiling, supplied_lower


def counterexample_budgets() -> None:
    """Exact rational arithmetic for both readings of prerequisite closure."""
    # Literal stated axioms: edgeless DAG, nested unit sets of sizes 1..4.
    sizes = [1, 2, 3, 4]
    costs = [Fraction(3, 2) + Fraction(k, 2) for k in sizes]
    lesson = max(Fraction(8) + Fraction(k, 2) for k in sizes)
    budget = Fraction(10)
    assert lesson <= budget < sum(costs)
    assert sum(costs[:3]) <= budget < sum(costs)
    assert costs[3] <= budget
    claimed = Fraction(4) - sum(sizes) * Fraction(1, 100)
    assert claimed == Fraction(39, 10)
    print("Literal four-node L example: B_lesson=10, B=10, B_hold=11, P=4, old gain=3.9")
    # No n<=3 course satisfies L under even the literal axioms.
    for n in range(1, 4):
        for k in range(1, n + 1):
            assert n * (Fraction(3, 2) + Fraction(k, 2)) < 8 + Fraction(k, 2)
    # If every contained unit is an ancestor's unit, no n<=4 course has L.
    for n in range(1, 5):
        for maximal in range(1, n + 1):
            upper = maximal * (2 + Fraction(n - maximal, 2))
            assert upper <= 8 < Fraction(17, 2)
    for n, baskets, old_gain in [(5, 2, Fraction(495, 100)),
                                  (9, 3, Fraction(891, 100))]:
        budget = Fraction(17, 2)
        assert budget < 2 * n
        assert (n + 3) // 4 == baskets
        assert Fraction(n) - Fraction(n, 100) == old_gain
        print(f"Independent {n}-node L example: B=8.5, B_hold={2*n}, P={2*baskets}, old gain={old_gain}")


def main() -> None:
    print(f"Decimal precision={PRECISION}; infinite-product prefix={PREFIX_LENGTH}")
    print("All displayed brackets are rounded outward.")
    require_range("F", F, ".980346494413479", ".980346494413481")
    require_range("lambda", lam, ".951727999334350", ".951727999334352")
    require_range("1-lambda^c", 1-z, ".007600170728023", ".007600170728026")
    assert h.lo == h.hi == Decimal("0.049476")
    s0 = lesson_stability()
    require_range("S0", s0, ".284206359275894", ".284206359275896")
    gc = integral(C)
    gs = integral(s0)
    require_range("G1(C)", gc, ".999979293998542", ".999979293998544")
    require_range("G1(S0)", gs, ".868737096476887", ".868737096476890")
    gap = gc - gs
    assert gap.lo > Decimal("0.13")
    print(f"G1(C)-G1(S0): {gap.outward()}; certified greater than 0.13")

    for name, stability, lo, hi in [
        ("log2 q(S0)", s0, "-211.343451", "-211.343450"),
        ("log2 q(C)", C, "-1734.641388", "-1734.641387"),
    ]:
        enclosure = log2_comparison_product(stability)
        require_range(name, enclosure, lo, hi, 12)
        if name == "log2 q(S0)":
            assert enclosure.lo > -212
        else:
            assert enclosure.lo > -1735
    print("Certified: q(S0)>2^-212 and q(C)>2^-1735")
    print("Certified expected T-day deficit from fresh S0: >0.13*2^-212*T for integer T>=1")

    # A negative drift upper bound uniformly over all D in [1,10], at S=1e-20.
    small = I("1e-20")
    maximum_coefficient = I(10) * I("1.8722").exp() * (I("0.796").exp() - 1)
    probability = recall(small, 1)
    log_gain_bound = (1 + maximum_coefficient * small.power("-0.1666")).ln()
    drift_upper_expression = probability * log_gain_bound - (1-probability) * h
    require_range("Uniform drift upper expression at S=1e-20", drift_upper_expression,
                  "-.039480", "-.039479", 12)

    print("Sharp uniform interval deficit: perfect-recall baseline / cap baseline")
    for j in range(2, 7):
        print(f"j={j}: {j} exactly / {(j*gc).outward(12)}")

    for name, sizes, depths, h_lo, h_hi, l_lo, l_hi in [
        ("H1", [1, 2, 1, 2, 3, 2, 4], [1, 2, 1, 2, 2, 2, 3],
         "6.999689416837", "6.999689416839", "14.443708250113", "14.443708250115"),
        ("H2", list(range(1, 21)), list(range(1, 21)),
         "19.995652499864", "19.995652499866", "233.267317287046", "233.267317287048"),
    ]:
        total_ceiling, supplied_lower = course_values(sizes, depths)
        require_range(name + " H", total_ceiling, h_lo, h_hi, 12)
        require_range(name + " supplied L(empty)", supplied_lower, l_lo, l_hi, 12)
        print(f"{name}: total expected H-deficit=+infinity; log2=+infinity (proved in report)")

    counterexample_budgets()
    print("PASS: all outward-rounded numerical and exact rational assertions")


if __name__ == "__main__":
    main()
