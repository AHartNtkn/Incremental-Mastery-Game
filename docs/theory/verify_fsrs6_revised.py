#!/usr/bin/env python3
"""Outward-rounded certificates for revised FSRS-6 note 150.

Run: python3 verify_fsrs6_revised.py
Python 3.10+; standard library only; no binary floating-point arithmetic.
Arithmetic uses directed Decimal contexts. Correctly rounded exp and ln
are expanded to their adjacent representable values. All interval powers
use exp(exponent*ln(base)). The adaptive cell proof checks complete real
intervals, not a finite grid of sample values.
"""

from __future__ import annotations

from dataclasses import dataclass
from decimal import (
    Context, Decimal, ROUND_CEILING, ROUND_FLOOR, ROUND_HALF_EVEN,
)
from functools import lru_cache
from fractions import Fraction
from typing import Union


PRECISION = 90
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


FLOOR = I("0.001")


def minimum(*values: Interval) -> Interval:
    return Interval(min(v.lo for v in values), min(v.hi for v in values))


def maximum(*values: Interval) -> Interval:
    return Interval(max(v.lo for v in values), max(v.hi for v in values))


@lru_cache(maxsize=None)
def endpoint(s: Decimal, gap: int, difficulty: int) -> tuple[Interval, ...]:
    """Return p, log(success ratio), log(lapse ratio), exact interval loss."""
    stability = I(s)
    p = recall(stability, gap)
    growth = (I("1.8722").exp() * (11-difficulty)
              * stability.power("-0.1666")
              * ((I("0.796") * (1-p)).exp()-1))
    ratio_success = minimum(C/stability, 1+growth)
    ratio_lapse_long = (
        I("1.4835") * I(difficulty).power("-0.0614")
        * ((stability+1).power("0.2629")-1) / stability
        * (I("1.6483")*(1-p)).exp())
    ratio_lapse = maximum(FLOOR/stability, minimum(lam, ratio_lapse_long))
    # These sign constraints are exact mathematical properties on [floor,C].
    log_success = maximum(I(0), ratio_success.ln())
    log_lapse = minimum(I(0), ratio_lapse.ln())
    loss = I(gap)-integral(stability, gap)
    return p, log_success, log_lapse, loss


def rotation_certificate(gap: int, difficulty: int, beta: str,
                         alpha: str) -> tuple[int, Decimal]:
    """Certify loss <= alpha*gap + beta*E[log S' - log S] on [floor,C].

    Recall increases with S. Both logarithmic update ratios decrease with
    S; success log ratio is nonnegative, lapse log ratio nonpositive.
    On [lo,hi], an exact lower bound on drift is
      p(lo)*log_success(hi) + (1-p(lo))*log_lapse(hi).
    The loss decreases with S, so its upper bound is loss(lo).
    Every accepted cell therefore certifies all of its real stabilities.
    """
    pending = [(FLOOR.lo, C.hi, 0)]
    count = 0
    largest_upper = Decimal("-Infinity")
    while pending:
        lo, hi, depth = pending.pop()
        p, _, _, loss = endpoint(lo, gap, difficulty)
        _, log_plus, log_minus, _ = endpoint(hi, gap, difficulty)
        drift_bound = p*log_plus + (1-p)*log_minus
        residual = loss-I(beta)*drift_bound
        if residual.hi <= (I(alpha)*gap).lo:
            count += 1
            largest_upper = max(largest_upper, residual.hi)
            continue
        if depth >= 60:
            raise AssertionError(
                f"Uncertified cell: j={gap}, D={difficulty}, "
                f"beta={beta}, alpha={alpha}, [{lo},{hi}], bound={residual.hi}")
        # A rounded geometric mean is just a chosen exact decimal split
        # point. No claim that it equals the real geometric mean is needed.
        mid = NEAR.sqrt(NEAR.multiply(lo, hi))
        assert lo < mid < hi
        pending.append((lo, mid, depth+1))
        pending.append((mid, hi, depth+1))
    return count, largest_upper


def display(name: str, value: Interval, places: int = 15) -> None:
    print(f"{name}: {value.outward(places)}")


def total_deficit_obstruction() -> None:
    """Certify a uniform positive next-day expected deficit for every policy."""
    gc = integral(C)
    s0 = lesson_stability()
    r = recall(C, 1)
    no_review_gap = 2*gc-integral(C, 2)
    elementary_lapse_gap = (1-r)*(gc-integral(lam*C))
    new_unit_gap = gc-integral(s0)
    assert FLOOR.hi < (lam*C).lo < C.lo
    basic_delta = minimum(no_review_gap, elementary_lapse_gap, new_unit_gap)
    assert basic_delta.lo > Decimal("4.3e-11")
    display("daily lapse probability at C", 1-r, 18)
    display("gap if no practice", no_review_gap, 18)
    display("elementary uniform deficit coefficient", basic_delta, 20)

    # D=1 maximizes the long-term lapse expression; R>=0 and S<=C.
    universal_lapse_maximum = (
        I("1.4835")*((C+1).power("0.2629")-1)*I("1.6483").exp())
    assert FLOOR.hi < universal_lapse_maximum.lo
    assert universal_lapse_maximum.hi < C.lo
    uniform_lapse_gap = (1-r)*(gc-integral(universal_lapse_maximum))
    strong_delta = minimum(no_review_gap, uniform_lapse_gap, new_unit_gap)
    assert strong_delta.lo > Decimal("5.19e-8")
    display("uniform post-lapse upper bound M", universal_lapse_maximum, 12)
    display("strong uniform deficit coefficient", strong_delta, 18)

    for name, sizes, depths in [
        ("H1", [1,2,1,2,3,2,4], [1,2,1,2,2,2,3]),
        ("H2", list(range(1,21)), list(range(1,21))),
    ]:
        ceiling = sum((integral(C, units=k) for k in sizes), I(0))
        supplied_lower = sum((integral(C, units=k)*d
                              for k,d in zip(sizes,depths)), I(0))/I(".9")
        multiplier = sum((r.power(k-1) for k in sizes), I(0))
        display(name+" H", ceiling, 12)
        display(name+" supplied L(empty)", supplied_lower, 12)
        display(name+" uniform positive deficit rate lower expression",
                strong_delta*multiplier, 15)
        print(name+": total expected H-deficit=+infinity; log2=+infinity "
              "(analytic theorem in the report)")


def first_cap_stages(difficulty: int) -> tuple[int, Interval, list[int]]:
    """An all-success daily block; difficulty is the maximum allowed D."""
    lower = FLOOR
    steps = []
    log_probability = I(0)
    while lower.hi < C.lo:
        upper = minimum(2*lower, C)
        b = (I("1.8722").exp()*(11-difficulty)*upper.power("-.1666")
             *((I(".796")*(1-recall(upper,1))).exp()-1))
        quotient = (upper/lower).ln()/(1+b).ln()
        j = int(quotient.hi.to_integral_value(rounding=ROUND_CEILING))
        assert j >= 1
        # Check the actual inequality; this also certifies ceiling rounding.
        assert ((1+b).ln()*j).lo >= (upper/lower).ln().hi
        steps.append(j)
        log_probability = log_probability+recall(lower,1).ln()*j
        lower = upper
    return sum(steps), log_probability.exp(), steps


def first_cap_certificates() -> None:
    """Fixed-D and difficulty-uniform finite first-hitting-time certificates."""
    r_floor = recall(FLOOR, 1)
    entry = 1/(1-r_floor)
    display("R(floor,1)", r_floor, 15)
    display("expected entry time bound for arbitrary 0<S<floor", entry, 12)
    assert entry.hi < Decimal("1.529")
    above_cap_entry = 1+1/recall(C,1)
    display("expected normalization bound for initial S>C", above_cap_entry,12)
    assert above_cap_entry.hi < Decimal("2.001")
    for difficulty in [5,10]:
        count, q, stages = first_cap_stages(difficulty)
        bound = count/q
        print(f"daily first-cap block D<={difficulty}: M={count}, stages={stages}")
        display(f"D<={difficulty} block success q lower expression", q, 18)
        display(f"D<={difficulty} M/q days", bound, 6)
        integer_bound = int(bound.hi.to_integral_value(rounding=ROUND_CEILING))
        empty_bound = int((bound+1/I(".9")).hi.to_integral_value(rounding=ROUND_CEILING))
        all_positive_bound = int((bound+above_cap_entry).hi.to_integral_value(rounding=ROUND_CEILING))
        print(f"D<={difficulty}: fresh learned time <= {integer_bound}; "
              f"arbitrary legal age <= {integer_bound+1}; "
              f"empty <= {empty_bound}; all positive inputs <= {all_positive_bound} days")


def adaptive_first_cap(difficulty: int, eta_text: str) -> None:
    """Certified first-cap bound for reviewing after ceil(eta*S) days."""
    eta = I(eta_text)
    alpha = I(".1666")
    target_recall = (1+F*eta).power(-c)
    coefficient = (I("1.8722").exp()*(11-difficulty)
                   *((I(".796")*(1-target_recall)).exp()-1))
    state = FLOOR
    log_q = I(0)
    count = 0
    while state.lo < C.lo:
        probability = (1+F*(eta+1/state)).power(-c)
        log_q = log_q+probability.ln()
        state = minimum(C,state+coefficient*state.power(1-alpha))
        count += 1
        assert count < 1000
    q = log_q.exp()
    b = coefficient*C.power(-alpha)
    g = 1+b
    duration_expression = eta*C*g/b+count
    duration = int(duration_expression.hi.to_integral_value(rounding=ROUND_CEILING))
    bound = I(duration)/q
    integer_bound = int(bound.hi.to_integral_value(rounding=ROUND_CEILING))
    empty_bound = int((bound+1/I(".9")).hi.to_integral_value(rounding=ROUND_CEILING))
    small_bound = int((bound+1/(1-recall(FLOOR,1))).hi.to_integral_value(rounding=ROUND_CEILING))
    above_bound = int((bound+1+1/recall(C,1)).hi.to_integral_value(rounding=ROUND_CEILING))
    print(f"adaptive first-cap D<={difficulty}, eta={eta_text}, "
          f"J={count}, attempt duration<={duration} days")
    display("adaptive q lower expression",q,18)
    display("adaptive expected fresh-cap time bound",bound,6)
    print(f"adaptive integer bounds: fresh={integer_bound}, "
          f"arbitrary valid age={integer_bound+1}, empty={empty_bound}, "
          f"input 0<S<floor={small_bound}, input S>C={above_bound}")


def all_finite_rotation_fallback() -> None:
    for gap in [6,10,42,44,100]:
        display(f"all-finite-P floor recall P={gap}", recall(FLOOR,gap), 12)
    for gap in range(2,7):
        display(f"sharp conditional deficit at floor, j={gap}",
                I(gap)-integral(FLOOR,gap), 12)


def main() -> None:
    print(f"Decimal precision={PRECISION}; all numerical brackets rounded outward")
    display("F",F)
    display("lambda",lam)
    display("S0",lesson_stability())
    total_deficit_obstruction()
    first_cap_certificates()
    adaptive_first_cap(5,"1")
    adaptive_first_cap(10,"2")
    for difficulty,beta,alpha,last in [
        (5,"3.51",".001",6),
        (5,"37.2",".01",43),
        (10,"5.64",".016",6),
    ]:
        total_cells=0
        print(f"rotation certificate: D<={difficulty}, beta={beta}, alpha={alpha}, P<={last}")
        for gap in range(2,last+1):
            count,upper=rotation_certificate(gap,difficulty,beta,alpha)
            total_cells+=count
            if last==6:
                display(f"j={gap} certified residual upper enclosure",
                        Interval(upper,upper),12)
                print(f"j={gap} cells={count}; target alpha*j={(I(alpha)*gap).outward(6)}")
        print(f"PASS rotation range: {total_cells} complete real cells")
        display("initial potential from floor", I(beta)*(C/FLOOR).ln(),12)
        display("initial potential from lesson", I(beta)*(C/lesson_stability()).ln(),12)
    all_finite_rotation_fallback()
    print("PASS: all outward-rounded numerical, stage, and continuum-cell certificates")


if __name__ == "__main__":
    main()


