"""Outward verification of the hold and maintenance bounds in research note 49.

Run with python3. Decimal's ln and exp are correctly rounded to nearest.
Every endpoint is widened by one representable number after each operation.
The cap, grid cell ends, FSRS parameters and comparisons are exact decimals.
"""

from bisect import bisect_right
from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, getcontext
from fractions import Fraction
from math import ceil, comb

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

    def maximum(self, other):
        return Interval(max(self.lo, other.lo), max(self.hi, other.hi))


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


def verify_first_cap_probability():
    initial = I("3.7145")
    w, b = I("0.1367"), I("1.0461")
    coefficient = growth * (I(11) - I("5.1618"))
    assert (coefficient / cap.power(w)).lo > 1 and (w*b).hi < 1
    upper = (I(0) - (cap.power(w) - initial.power(w)) / (w*coefficient*b)).exp()
    strength, probability = initial, one
    reviews = 0
    while strength.lo < cap.lo:
        assert strength.hi < cap.lo
        probability = probability * recall(strength, one, False)
        miss = one / (one + I(9)*strength)
        increment = coefficient * strength.power(one-w) * ((b*miss).exp()-one)
        successor = (strength + increment).minimum(cap)
        assert successor.lo > strength.hi
        strength = successor
        reviews += 1
    assert reviews == 2795
    assert probability.lo > Decimal("0.63996") and upper.hi < Decimal("0.64934")
    assert (one-upper).power(I(5)).lo > Decimal("0.00530")
    assert (one-upper).power(I(20)).lo > Decimal("7.9e-10")

    # At lesson strength, a sufficiently old Again changes only difficulty.
    preserved = lapse * ((one+initial).power(I("0.3246"))-one) * (I("1.587")*I("0.99")).exp()
    assert preserved.lo > Decimal("5.52") > initial.hi
    age, anchor = I(100000), I("5.1618")
    assert recall(initial, age, False).power(I(2)).lo > Decimal("1e-7")
    for seed, first_floor in ((6, 152), (7, 122)):
        strength, difficulty = initial, I(seed)
        for step in (1, 2):
            miss = one-recall(strength, age, False)
            strength = strength + growth*(I(11)-difficulty)*strength.power(one-w)*((b*miss).exp()-one)
            difficulty = anchor + I("0.969")*(difficulty-anchor)
            if step == 1:
                assert first_floor < strength.lo and strength.hi < first_floor+1
        if seed == 6:
            assert strength.lo > 3768
        else:
            assert strength.hi < 2555
    print("First cap before a lapse, C2: probability between", probability.lo, "and", upper.hi)


def verify_anchor_trial():
    """Bound the best first-cap script, including every possible integer test age."""
    initial, w, b = I("3.7145"), I("0.1367"), I("1.0461")
    coefficient = growth * (I(11) - I("5.1618"))
    scale = w * coefficient * b
    cap_power = cap.power(w)

    def test(s, age):
        miss = I(age) / (I(9)*s + I(age))
        raw = s + coefficient*s.power(one-w)*((b*miss).exp()-one)
        return one-miss, raw.minimum(cap)

    def relaxed(s):
        return ((s.power(w)-cap_power)/scale).exp()

    # Lower bounds on hazard cost per increment of S^w / scale.
    edges = [initial.lo]
    weights = []
    while edges[-1] < cap.lo:
        left = I(edges[-1])
        right = I(min(cap.lo, left.lo*Decimal("1.005")))
        q_lo = one/(one+I(9)*right)
        q_hi = one/(one+I(9)*left)
        x_lo = coefficient*right.power(I(0)-w)*((b*q_lo).exp()-one)
        weight = ((one/(one-q_lo)).ln()/q_lo) * (b*q_hi/((b*q_hi).exp()-one))
        weight *= w*x_lo/((one+x_lo).power(w)-one)
        weight = weight.maximum(one)
        if weights:
            weight = weight.minimum(weights[-1])
        weights.append(I(weight.lo))
        edges.append(right.lo)

    powers = [I(edge).power(w) for edge in edges]
    remaining = [I(0)] * len(edges)
    for i in reversed(range(len(weights))):
        remaining[i] = remaining[i+1] + weights[i]*(powers[i+1]-powers[i])/scale

    def survival_upper(s):
        strength = I(s.hi)
        i = min(bisect_right(edges, strength.hi)-1, len(weights)-1)
        integral = remaining[i+1] + weights[i]*(powers[i+1]-strength.power(w))/scale
        return (I(0)-integral).exp()

    cutoff = Decimal("0.63996938")
    cutoff_upper = Decimal("0.63998")
    strength, probability = initial, one
    early_departure = Decimal(0)
    upper = Decimal(0)
    prefix = 0
    while strength.lo < cap.lo:
        assert strength.hi < cap.lo
        coarse = (probability*relaxed(strength)).hi
        if prefix >= 32 and coarse < cutoff_upper:
            upper = max(upper, coarse)
        else:
            # The relaxed bound is decreasing in age beyond the last age tested.
            age = 2
            while True:
                success, successor = test(strength, age)
                tail = (probability*success*relaxed(successor)).hi
                bound = tail if tail < cutoff else (probability*success*survival_upper(successor)).hi
                upper = max(upper, bound)
                if prefix < 32:
                    early_departure = max(early_departure, bound)
                if tail < cutoff or successor.lo == cap.lo:
                    break
                age += 1
        success, strength = test(strength, 1)
        probability *= success
        prefix += 1

    assert prefix == 2795 and early_departure < cutoff < probability.lo
    assert max(upper, probability.hi) < cutoff_upper
    # Probability of at most three passes in 24 independent attempts.
    tail = sum(Fraction(comb(24, j)*9**j, 10**24) for j in range(4))
    assert tail == Fraction(1498069, 10**24)
    print("Virgin cap trial: age-one prefix of 32 forced; probability between",
          probability.lo, "and", max(upper, probability.hi),
          "; L1 concurrent training timeout", tail)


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


share_knots = [(I("0.25"), I("2.132")), (I(1), I("0.403")), (I(3), I("0.254")),
               (I(8), I("0.294")), (I(20), I("0.0565"))]
high_knots = [(I(150), I("0.0172")), (I(400), I("0.0318"))]
share_slope, share_bonus = I("0.191"), I("0.001")
linear_d, cubic_d = I("0.00405"), I("0.00602")


def share_upper(s, offset):
    total = share_slope*(cap/s).ln()+share_bonus+linear_d*offset+cubic_d*(offset*offset*offset)
    for knot, weight in share_knots:
        total += weight*(knot/s).ln().maximum(I(0))
    for knot, weight in high_knots:
        total += weight*(cap/s.maximum(knot)).ln()
    return total


def share_cell_distances(a, b):
    share_distances = [(weight, I(max(0, (knot/b).ln().lo)), I(max(0, (a/knot).ln().lo)))
                       for knot, weight in share_knots]
    high_distances = [(weight, (a/knot).ln(), (b/knot).ln().maximum(I(0)))
                      for knot, weight in high_knots]
    return share_distances, high_distances


def share_strength_drop(odds, log_good, log_again, distances):
    share_distances, high_distances = distances
    share_drop = share_slope*(odds*log_good+log_again)
    for weight, below, above in share_distances:
        share_drop += weight*(odds*log_good.minimum(below)
                              +I(0).minimum(log_again+above))
    for weight, offset, width in high_distances:
        good = log_good.minimum((log_good+offset).maximum(I(0)))
        again = log_again.maximum(I(0)-width)
        share_drop += weight*(odds*good+again)
    return share_drop


def verify_reserved_root():
    # Potential differences use log ratios, preserving accuracy near the cap.
    slope, extra_slope, breakpoint = I("0.65"), I("1.95"), I(20)
    anchor, contraction, shift = I("5.1618"), I("0.969"), I("1.795")
    difficulty_cost, cap_bonus = I("0.2"), I("0.01")
    minimum = Decimal("Infinity")
    minimum_time_drift = Decimal("Infinity")
    share_margin = Decimal("Infinity")
    k3 = contraction.power(I(3))
    scale = I(9)*cap
    fresh = scale*(one+one/scale).ln()
    left = Decimal("0.05")
    while left < cap.lo:
        right = min(cap.lo, left * Decimal("1.015"))
        a, b = I(left), I(right)
        miss = one / (one + I(9)*b)
        good_factor = growth * b.power(I("-0.1367")) * ((I("1.0461")*miss).exp()-one)
        lapse_factor = I("2.1072")*((one+a).power(I("0.3246"))-one)*(I("1.587")*miss).exp()/b
        below_break = I(max(0, (breakpoint/b).ln().lo))
        above_break = I(max(0, (a/breakpoint).ln().lo))
        distances = share_cell_distances(a, b)
        block_cost = (I(2)*fresh-I(9)*a*(one+I(2)/(I(9)*a)).ln())*(one+I(9)*b)
        low_d = anchor.lo
        while low_d < 10:
            high_d = min(Decimal(10), low_d + Decimal("0.25"))
            good_increment = (I(11)-I(high_d))*good_factor
            again_ratio = one.minimum(lapse_factor*I(high_d).power(I("-0.0793")))
            log_good = (one + good_increment).ln()
            log_again = again_ratio.ln()
            good_drop = slope*log_good + extra_slope*log_good.minimum(below_break)
            again_drop = slope*log_again + extra_slope*I(0).minimum(log_again+above_break)
            d_drop = (one-contraction)*(I(low_d)-anchor)*(one+I(9)*a) - contraction*shift
            scaled_drop = I(9)*a*good_drop + again_drop + difficulty_cost*d_drop
            minimum = min(minimum, scaled_drop.lo)
            yl, yh = I(low_d)-anchor, I(high_d)-anchor
            cubic_drop = (one-k3)*(one+I(9)*a)*yl*yl*yl
            cubic_drop -= k3*shift*(I(3)*yh*yh+I(3)*shift*yh+shift*shift)
            share_drop = share_strength_drop(I(9)*a, log_good, log_again, distances)
            share_drop += linear_d*d_drop+cubic_d*cubic_drop
            share_margin = min(share_margin, (share_drop-block_cost).lo)
            # Lower bound on the absolute growth of strength on either branch.
            good_time = I("1.1")*a*good_increment + I(50)*log_good
            again_time = I("1.1")*b*(again_ratio-one) + I(50)*log_again
            time_drift = miss*(I(9)*a*good_time + again_time + I(8)*d_drop)
            minimum_time_drift = min(minimum_time_drift, time_drift.lo)
            low_d = high_d
        left = right
    assert minimum > 2
    assert share_margin > Decimal("0.022")
    assert minimum_time_drift > Decimal("1.05")
    print("C2 prefix subcap scaled deficit margin >", share_margin,
          "time potential drop >", minimum_time_drift)
    miss = one / (one + I(9)*cap)
    overshoot = I(10)*growth*cap.power(I("-0.1367"))*((I("1.0461")*miss).exp()-one)
    assert (slope*(one+overshoot).ln()).hi < cap_bonus.lo
    top_slope = share_slope+sum((weight for _, weight in high_knots), I(0))
    assert (top_slope*(one+overshoot).ln()).hi < share_bonus.lo
    assert (I("1.1")*cap*overshoot + I(50)*(one+overshoot).ln()).hi < 3
    strength = I("2.1072")*((one+cap).power(I("0.3246"))-one)*(I("1.587")*miss).exp()
    assert (strength*I(10).power(I("-0.0793"))).lo > 23
    log_cost = slope*(cap/I(23)).ln()+cap_bonus
    aged = I(9)*cap*(one + miss).ln()
    missed_day = fresh-aged
    loan_cost = missed_day + miss*(log_cost+difficulty_cost*(I(10)-anchor))
    alternating = missed_day + miss*(log_cost+difficulty_cost*contraction*shift)
    peak_high_terms = sum((weight*(cap/knot).ln() for knot, weight in high_knots), I(0))
    assert (linear_d*(one+scale)*(one-contraction)).lo > (
        I(3)*cubic_d*k3*shift*(shift+I(10)-anchor)).hi
    jump = contraction*shift
    sharing = missed_day + miss*(share_slope*(cap/I(23)).ln()+peak_high_terms+share_bonus
                                 +linear_d*jump+cubic_d*jump.power(I(3)))
    max_share_u = share_slope*(cap/I("0.05")).ln()+peak_high_terms+share_bonus
    max_share_u += sum((weight*(knot/I("0.05")).ln() for knot, weight in share_knots), I(0))
    max_share_u += linear_d*(I(10)-anchor)+cubic_d*(I(10)-anchor).power(I(3))
    assert max_share_u.hi < 11
    assert sharing.hi < Decimal("0.000064921")
    assert (I(5)*fresh-sharing).lo > Decimal("4.9998589")
    lesson_scale = I(9)*I("3.7145")
    lesson_reward = lesson_scale*(one+one/lesson_scale).ln()
    assert (I(5)*fresh-sharing-lesson_reward).lo > Decimal("4.01452")
    assert (scale*(fresh-sharing)/sharing).lo > 505000000
    print("C2 cost per day with only one pair slot <=", sharing.hi,
          "and scaled subcap drift margin >", share_margin)
    assert loan_cost.hi < Decimal("0.000161")
    assert alternating.hi < Decimal("0.000142")
    # Whole burst, including its test day, followed by age-one cap repair.
    for days, upper in ((1, "0.000142"), (7, "0.001631"), (30, "0.017478")):
        duration = I(days+1)
        passive_deficit = duration*fresh - scale*(one+duration/scale).ln()
        lapse_chance = I(days)/(scale+I(days))
        burst_cost = passive_deficit + lapse_chance*(log_cost+difficulty_cost*contraction*shift)
        assert burst_cost.hi < Decimal(upper)
        print(f"C2 {days}-day extra-slot burst: expected cap deficit <=", burst_cost.hi)
    recovery = log_cost + difficulty_cost*contraction*shift
    for residual, cutoff, cost_bound, frequency_bound in (
            (4, 8000, "0.872", "0.042"), (3, 12000, "0.730", "0.134")):
        served = residual-1
        reciprocal_probability = (I((served-1)*(2*cutoff+1)+cutoff)/scale).exp()
        cost = I(served)/scale * ((reciprocal_probability-one)*I(cutoff+1)/I(2)
                                  + I(2)*recovery*reciprocal_probability)
        frequency_times_span = (fresh-alternating-cost)/I(served)
        assert cost.hi < Decimal(cost_bound)
        assert frequency_times_span.lo > Decimal(frequency_bound)
        print(f"C2 {residual}-root all-Good path: frequency above age {cutoff}"
              " times bias span >", frequency_times_span.lo)
    # Single positive-age label on an all-Good cycle. Compare the chosen
    # test to the feasible test one day earlier with identical peer states.
    age_floor = I(231000000)
    missing_reward = fresh-alternating
    assert (scale*missing_reward/alternating).lo > age_floor.hi
    assert (age_floor*missing_reward).lo > 230000000
    secant_gain = I(2)*fresh-alternating-scale/(scale+age_floor)-I(4)*scale/(age_floor-one)
    log_step = I("1.587")*scale/((scale+age_floor)*(scale+age_floor-one))
    assert secant_gain.lo > Decimal("1.99")
    assert (secant_gain/log_step).lo > 2_000_000_000_000
    base_lapse = I("2.1072")*anchor.power(I("-0.0793"))*((one+cap).power(I("0.3246"))-one)
    lower_miss = (age_floor-one)/(scale+age_floor-one)
    assert (base_lapse*(I("1.587")*lower_miss).exp()).lo > Decimal("120.57")
    assert (base_lapse*I("1.587").exp()).hi < Decimal("120.61")
    print("C2 one rotating label on a deficient cycle: age >", age_floor.lo,
          "and required post-lapse bias slope >", (secant_gain/log_step).lo)
    # A stationary maximizer avoiding this label's difficulty clamp must
    # keep it fresh for three days after two successive lapse exercises.
    clip_offset = (I(10)-anchor)/contraction-shift
    two_lapses = contraction*shift*(one+contraction)
    assert (contraction*contraction*two_lapses).lo > clip_offset.hi
    second_strength = (I("2.1072")*anchor.power(I("-0.0793"))
                       *((one+I(121)).power(I("0.3246"))-one)*I("1.587").exp())
    assert second_strength.hi < 34
    weak_scale = I(9)*I(34)
    forced_daily_loss = fresh-weak_scale*(one+one/weak_scale).ln()-alternating
    assert forced_daily_loss.lo > Decimal("0.0014")
    print("C2 daily loss during the three forced fresh reviews >", forced_daily_loss.lo)
    assert missed_day.lo > Decimal("0.0000304")
    assert (alternating-missed_day).hi < Decimal("0.000112")
    full_slot_rise = I(400)-I(82125)*(alternating-missed_day)-one/(I(18)*I(121))
    assert full_slot_rise.lo > 390
    anchor_l1 = I(9)*cap*(fresh-alternating)/I(4)
    anchor_l2 = I(9)*cap*(I("19.80")-I(19)*fresh)/I(19)
    assert anchor_l1.lo > 8211 and anchor_l2.lo > 1383
    print("C2 joint-anchor thresholds exceed", anchor_l1.lo, "on L1 and", anchor_l2.lo, "on L2")
    print("C2 full-slot potential increase before an order-risky test >", full_slot_rise.lo)
    print("C2 released slot: expected loss <=", loan_cost.hi)
    print("C2 alternating pair: daily deficit <=", alternating.hi)

    floor = I("0.05")
    max_u = slope*(cap/floor).ln() + extra_slope*(breakpoint/floor).ln() + cap_bonus
    max_u += difficulty_cost*(I(10)-anchor)
    assert (one+max_u).hi < 21
    first_lapse = strength*anchor.power(I("-0.0793"))
    first_good = I(25) + growth*(I(11)-anchor)*I(25).power(I("0.8633"))*((I("1.0461")).exp()-one)
    assert first_lapse.hi < 25 and first_good.hi < 927
    remaining_attempt_cost = (max_u + I(2)*I(29)*I(100)/(I(9)*I(99))
                              + I(891*25+1) + I(891*927+1)/I(100)
                              + (I(891)*cap+one)/I(9900))
    word_cost = missed_day + miss*remaining_attempt_cost
    assert word_cost.hi < Decimal("0.941")
    print("C2 one capped root: expected cost of trying any specified grade word <=", word_cost.hi)
    max_w = I("1.1")*cap + I(50)*(cap/floor).ln() + I(3) + I(8)*(I(10)-anchor)
    assert (one + I(4)*max_w/I("1.05")).hi < 17589
    cap_risk = miss*(I("1.1")*(cap-I(23)) + I(50)*(cap/I(23)).ln() + I(3) + I(8)*contraction*shift)
    cooling = 51
    assert (contraction.power(I(cooling))*(I(10)-anchor)).hi < 1
    success = (one-miss).power(I(5*cooling))
    frames = (I(5)*max_w/(I("1.05")-I(4)*cap_risk) + I(cooling))/success
    deficit = I(12) + I(5)*max_u + I(5)*alternating*frames
    assert frames.hi < 44000 and deficit.hi < 143
    print("C2 five-root preparation: mean frames <=", frames.hi, "mean node-days lost <=", deficit.hi)

    # The extra root and one virtual label share at least one daily slot.
    # The same two-day frame potentials apply with one root in each phase.
    pair_success = (one-miss).power(I(2*cooling))
    pair_frames = (I(2)*max_w/(I("1.05")-cap_risk)+I(cooling))/pair_success
    pair_reset_loss = I(5)+I(2)*max_u+I(2)*alternating*pair_frames
    assert pair_reset_loss.hi < 48
    assert (I(2)+I(2)*pair_frames).hi < 20500
    assert (I(7)+I(2)*max_u).hi < 47
    cutoff_age = I(8192)
    scale = I(9)*cap
    long_loss = cutoff_age*(fresh-alternating)-scale*(one+cutoff_age/scale).ln()
    marked_loss = I(399)-cutoff_age*(alternating-missed_day)
    assert min(long_loss.lo, marked_loss.lo) > 398
    initial_good = recall(cap, cutoff_age+one, False)
    completion = initial_good*initial_good/(one+initial_good)
    assert initial_good.lo > Decimal("0.79") and completion.lo > Decimal("0.34")
    retry_loss = I(49)/completion
    assert retry_loss.hi < 138
    assert (I(47)+retry_loss).hi < 185
    print("C2 pair reset deficit <", pair_reset_loss.hi,
          "and recovery-attempt completion probability >", completion.lo,
          "giving expected retry cost <", retry_loss.hi)

    # Pool adjacent alternating days even across changes in the virtual plan.
    # At a retry the representative has just lapsed from C and is fresh.
    weak_u = log_cost + difficulty_cost*(I(10)-anchor)
    bank_u = difficulty_cost + miss*weak_u
    external_start = I(5)+max_u+bank_u
    retry_start = I(5)+weak_u+bank_u
    nonfailure = (one-miss)/I(2)
    preparation_days = I(2)+I(2)*pair_frames
    charge = external_start+(retry_start*(one-nonfailure)+one
                             +alternating*preparation_days)/nonfailure
    assert initial_good.lo > Decimal("0.5")
    assert external_start.hi < 26 and retry_start.hi < 10
    assert charge.hi < 43
    # A tie forces the integrated omission tail to decay through level 398.
    trigger_cost = I(43)
    tail_rate = alternating/trigger_cost * (one-I(398)/trigger_cost).exp()
    assert tail_rate.hi < Decimal("0.00000000086")
    print("C2 pooled intervention charge <", charge.hi,
          "and total flagged reviews/day at a four/five-root tie <", tail_rate.hi)

    # A swapped bank can start an externally triggered preparation at difficulty 10.
    # Failed enrollment retries still start with the original cooled bank.
    exchange_charge = charge + difficulty_cost*(I(10)-anchor-one)
    reward_slope = recall(I(23), one, False)/(I(4)*(I(9)*I(121)+one))
    difficulty_bonus = reward_slope*I("0.0793")/I(10)
    lost_opportunities = one+(I(5)+preparation_days/I(20500))/nonfailure
    max_bonus = I("0.000001")*(I(10)-anchor)/I(2)
    total_charge = exchange_charge + max_bonus*lost_opportunities
    assert difficulty_bonus.lo > Decimal("0.000001")
    assert nonfailure.lo > Decimal("0.49") and exchange_charge.hi < Decimal("43.2")
    assert total_charge.hi < 44
    assert (I(2)*max_w/I("1.05")).hi < 20500
    usable_bank = one-miss
    reversal_charge = (I(49)+weak_u)/usable_bank + max_bonus*(one+I(8)/usable_bank)
    assert reversal_charge.hi < 54
    print("C2 cap exchange: reward gain per unit of difficulty advantage >",
          difficulty_bonus.lo, "and total charges for triggers and reversing lapses <",
          total_charge.hi, reversal_charge.hi)

    # In a warm two-day frame the cap-omission indicators telescope
    # to the initial cap count, up to one endpoint per warming phase.
    charged_omissions = I(2)+(I(2)*max_w/(I("1.05")-cap_risk)+one+I(2*cooling))/pair_success
    reset_charge = sharing*charged_omissions
    assert reset_charge.hi < Decimal("0.661")

    assert (lapse*((one+I(121)).power(I("0.3246"))-one)).lo > 6
    maximum_offset = I(10)-anchor
    low_cost = share_upper(I(6), maximum_offset)
    good_cost = share_upper(I(121), maximum_offset)
    swap_cost = share_upper(I(23), contraction*(one+shift))
    assert low_cost.hi < Decimal("2.205") and good_cost.hi < Decimal("1.48")
    assert swap_cost.hi < Decimal("1.225")
    ratio = I("1.2")
    assert (I(9*121)*(ratio*(fresh-sharing)-(one+ratio).ln())-one).lo > 398
    assert (fresh-sharing-one/(one+ratio)).lo > 0
    oldest = ratio+I(2)/I(9*121)
    miss_limit = oldest/(one+oldest)
    start_charge = I(2)*miss_limit+(one-miss_limit)*good_cost+miss_limit*low_cost
    assert low_cost.lo > good_cost.hi and start_charge.hi < Decimal("2.970")
    trigger = start_charge+(reset_charge+swap_cost+I(3)*miss)/(one-miss)
    assert trigger.hi < Decimal("4.86")
    high_tail = sharing/I("4.86")*(one-I(398)/I("4.86")).exp()
    assert high_tail.hi < Decimal("1e-40")
    weighted_charge = (I(49)+weak_u)/usable_bank + I(2)*max_bonus*(one+I(8)/usable_bank)
    assert weighted_charge.hi < 54
    offset_floor = maximum_offset*contraction.power(I(20499))
    cap_lapse_floor = I("0.00000478")
    mean_offset = offset_floor+I(54*20500*10**6)*high_tail/cap_lapse_floor
    assert mean_offset.hi < Decimal("2.3e-23")
    assert (mean_offset/(jump*contraction.power(I(1500)))).hi < Decimal("0.0044")
    mean_lower = shift*contraction.power(I(3)/cap_lapse_floor)
    long_grid = 630000
    cooled = maximum_offset*contraction.power(I(long_grid-1))
    necessary_lapses = cap_lapse_floor*(mean_lower-cooled)/I(54*long_grid*10**6)
    assert necessary_lapses.lo > Decimal("1e-8603")
    print("C2 high-strength omission charge <", trigger.hi,
          "tail rate <", high_tail.hi, "and mean difficulty offset at cap lapses <", mean_offset.hi)

    # Count omission days needed to regain the cap after any capped lapse.
    # Compare with a root starting at 121 taking only Goods at anchor difficulty.
    w, h = I("0.1367"), I("1.0461")
    easy = growth*(I(11)-anchor)
    easy_at_floor = easy/I(121).power(w)
    largest_step = I(0)
    for cell in range(1000):
        left, right = I(cell)/I(1000), I(cell+1)/I(1000)
        exponential = (h*right).exp()-one
        step = ((one+w)*easy/I(9)*(one+easy_at_floor*exponential).power(w)
                * (exponential/right)*(one-left))
        largest_step = largest_step.maximum(step)
    cost_to_cap = (cap.power(one+w)-I(121).power(one+w))/largest_step
    assert cost_to_cap.lo > 2485
    assert (I(2485)*I("0.00000564")).lo > Decimal("0.0140")
    cooling_ratio = contraction.power(I(2480))
    residual_fraction = cooling_ratio/(one-cooling_ratio)
    assert residual_fraction.hi < Decimal("1e-33")
    # Count missed cap losses during preparation, enrollment and bank recovery,
    # including the first cap loss in a newly uninterrupted comparison.
    skipped = one + (I(6)+I(2*20500)/I(2480))/(one-miss)
    assert skipped.hi < 32
    # A ready cap can exchange identities without carrying a difficulty charge.
    # Its smaller cap-only potential is enrolled upon entering alternation.
    cap_slope = I("0.00042")
    max_derivative = linear_d+I(3)*cubic_d*maximum_offset*maximum_offset
    assert cap_slope.hi < linear_d.lo
    assert (cap_slope*(one-contraction)).lo > (miss*contraction*max_derivative).hi
    reenroll_cap = cap_slope*maximum_offset
    assert reenroll_cap.hi < Decimal("0.00204")
    withheld = I("0.000001")*maximum_offset*(I(32)+residual_fraction*I(32))
    assert (trigger+reenroll_cap+withheld).hi < Decimal("4.861")
    fresh_reversal = low_cost+(reset_charge+swap_cost+I(3)*miss)/(one-miss)
    assert (fresh_reversal+reenroll_cap+withheld).hi < Decimal("4.10")
    cap_rate = I("0.00000564")  # isolated cap lapses, verified below
    credit = I("0.000001")*(one-residual_fraction)
    integrated_offset = I("4.10")*high_tail/credit
    assert (integrated_offset/cap_rate).hi < Decimal("7.2e-29")
    assert (integrated_offset/(cap_rate*jump*contraction.power(I(1900)))).hi < Decimal("0.004")
    early_first = integrated_offset/(miss*cap_rate*jump*contraction.power(I(1500)))
    assert early_first.hi < Decimal("0.000444")
    first_tests = one+(I(3)-I("0.1854"))/cap_rate
    first_test_offset = miss*cap_rate*shift*contraction.power(first_tests)
    assert (credit*first_test_offset/I("4.10")).lo > Decimal("1e-6842")
    print("C2 omitted days per cap recovery >", cost_to_cap.lo,
          "and mean cap-lapse difficulty offset at a tie <", (integrated_offset/cap_rate).hi)

    outside_margin = alternating + I("0.00000009")
    assert (fresh - I(9)*I(354)*(one+one/(I(9)*I(354))).ln()).lo > outside_margin.hi
    assert (fresh - I(9)*cap*(one+one/(I(9)*cap+I(5))).ln()).lo > outside_margin.hi
    suffix_cost = I(25)*I(5)/(I(9)*cap)
    suffix_success = recall(cap, I(5), False).power(I(5))
    assert ((deficit+suffix_cost)/suffix_success).hi < 143
    return alternating, sharing


class LogStrengthIntegral:
    """Increasing integral of the listed slopes in log strength, starting at the floor."""

    def __init__(self, knots, slopes):
        self.ends = [Decimal(t) for t in knots]
        self.logs = [I(t).ln() for t in self.ends]
        self.ends_hi = [t.hi for t in self.logs]
        self.slopes = [I(w) for w in slopes]
        assert len(self.logs) == len(self.slopes) and all(w.lo >= 0 for w in self.slopes)
        assert self.ends == sorted(set(self.ends)) and self.ends[-1] < cap.lo
        self.prefix = [I(0)]
        for left, right, weight in zip(self.logs, self.logs[1:], self.slopes):
            self.prefix.append(self.prefix[-1]+weight*(right-left))

    def at_log(self, x):
        # Evaluate at log strength. Select a segment only at a certified boundary.
        index = bisect_right(self.ends_hi, x.lo)-1
        index = max(0, index)
        value = self.prefix[index]+self.slopes[index]*(x-self.logs[index])
        for j in range(index+1, len(self.logs)):
            if self.logs[j].lo >= x.hi:
                break
            value += (self.slopes[j]-self.slopes[j-1])*(x-self.logs[j]).maximum(I(0))
        return value

    def cells(self):
        left = self.ends[0]
        for knot in self.ends[1:] + [cap.lo]:
            while left < knot:
                right = min(knot, left*Decimal("1.012"))
                yield I(left), I(right)
                left = right

    def good_range(self, a, b, step):
        # The change is affine between knots of either translated integral.
        points = [a, b]
        for knot in self.logs[1:]:
            shifted = knot-step
            if a.lo <= shifted.hi and shifted.lo <= b.hi:
                points.append(shifted)
        changes = [self.at_log(x+step)-self.at_log(x) for x in points]
        return I(min(v.lo for v in changes), max(v.hi for v in changes))


def verify_l2_rotation():
    anchor, k, j = I("5.1618"), I("0.969"), I("1.795")
    scale = I(9)*cap
    fresh = scale*(one+one/scale).ln()
    price = I("0.0001695")
    upper = LogStrengthIntegral(
        [".05", ".25", "1", "4", "10", "24", "75", "200", "800", "1600", "2400", "3000", "3400"],
        ["10.082188", "2.186444", "1.347075", ".914724", ".435151", ".271588", ".236826",
         ".234495", ".226368", ".182130", ".121960", ".068064", ".028378"])
    poly = [I(".001453"), I(".018804"), I(".006501")]
    k_powers = [k, k*k, k*k*k]

    def difficulty_drop(low, high, odds):
        # Divide the expected drop by the lapse probability.
        yl, yh = low-anchor, high-anchor
        good_powers = [yl, yl*yl, yl*yl*yl]
        lapse_increases = [j, j*(I(2)*yh+j), j*(I(3)*yh*yh+I(3)*j*yh+j*j)]
        return sum((w*((one+odds)*(one-kp)*yp-kp*inc)
                    for w, kp, yp, inc in zip(poly, k_powers, good_powers, lapse_increases)), I(0))

    for a, b in upper.cells():
        la, lb = a.ln(), b.ln()
        odds = I(9)*a/I(2)
        miss = one/(one+I(9)*b/I(2))
        good = growth*b.power(I("-.1367"))*((I("1.0461")*miss).exp()-one)
        again = I("2.1072")*((one+a).power(I(".3246"))-one)*(I("1.587")*miss).exp()
        cost = I(3)*fresh-I(9)*a*(one+I(3)/(I(9)*a)).ln()
        low = anchor.lo
        while low < 10:
            high = min(Decimal(10), low+Decimal(".12"))
            step = (one+(I(11)-I(high))*good).ln()
            fall = a.minimum(again*I(high).power(I("-.0793")))
            drift = odds*I(upper.good_range(la, lb, step).lo) - (upper.at_log(lb)-upper.at_log(fall.ln()))
            drift += difficulty_drop(I(low), I(high), odds)
            assert (drift+(one+odds)*price-cost/miss).lo > 0, (a.lo, low)
            low = high

    # A raw Good can cross the cap by at most this absolute increment.
    increment = (growth*(I(11)-anchor)*I(".05").power(I("-.1367"))
                 *I("1.0461")*I("1.0461").exp()*I(2)/I(9))
    bonus = I(".001")
    assert (upper.slopes[-1]*(one+increment/cap).ln()).hi < bonus.lo
    odds = scale/I(2)
    cap_miss = one/(one+odds)
    cap_lapse = lapse*((one+cap).power(I(".3246"))-one)*(I("1.587")*cap_miss).exp()
    assert cap_lapse.lo > 23
    reentry = upper.at_log(cap.ln())-upper.at_log(I(23).ln())+bonus
    cost = I(3)*fresh-scale*(one+I(3)/scale).ln()
    low = anchor.lo
    while low < 10:
        high = min(Decimal(10), low+Decimal(".025"))
        assert (cost+cap_miss*(reentry-difficulty_drop(I(low), I(high), odds))).hi < price.lo
        low = high

    rate, fee = I(".00014086"), I(".00032390")
    lower = LogStrengthIntegral(
        [".05", "2", "20", "75", "200", "450", "800", "1200", "1600", "2200", "2800", "3200", "3450"],
        [".208647", ".102281", ".108035", ".129220", ".152740", ".171902", ".166489",
         ".153905", ".115806", ".071721", ".038504", ".017275", "0"])
    bands = [(i, i) for i in range(1, 13)] + [
        (13, 15), (16, 20), (21, 27), (28, 38), (39, 55), (56, 80),
        (81, 120), (121, 200), (201, 320), (321, 511)]
    assert [age for a, b in bands for age in range(a, b+1)] == list(range(1, 512))
    for a, b in lower.cells():
        la, lb = a.ln(), b.ln()
        good = growth*(I(11)-anchor)*a.power(I("-.1367"))
        again = I("2.1072")*anchor.power(I("-.0793"))*((one+b).power(I(".3246"))-one)
        for start, end in bands:
            qlo = I(start)/(I(start)+I(9)*b)
            qhi = I(end)/(I(end)+I(9)*a)
            step = (one+good*((I("1.0461")*qhi).exp()-one)).ln()
            fall = b.minimum(again*(I("1.587")*qhi).exp())
            rise = (lower.at_log(la)-lower.at_log(fall.ln())).maximum(I(0))
            drop = (one-qlo)*I(lower.good_range(la, lb, step).hi)-qlo*rise
            days = I(start+1)
            cost = days*fresh-I(9)*b*(one+days/(I(9)*b)).ln()
            assert (cost-drop-I(end+1)*rate+fee).lo > 0, (a.lo, start)
    span = lower.at_log(cap.ln())-lower.at_log(I(".05").ln())
    assert rate.hi < fee.lo
    assert (I(513)*(fresh-rate)-scale*(one+I(513)/scale).ln()-span+fee).lo > 0
    assert (fresh-scale*(one+one/(scale+I(513))).ln()).lo > rate.hi
    feasible = I(6)*price+I(".000059844")
    gap = I(17)*rate-I(4)*fee-feasible
    assert gap.lo > Decimal(".000022")
    assert (gap/fee).lo > Decimal(".0684")
    old = fresh-scale*(one+one/(scale+I(2000))).ln()
    assert ((gap-fee*feasible/old)/(one+fee/old)).lo > Decimal(".000015")
    assert (I(2000)*fee).hi < 1
    print("C2 L2 deficit <=", feasible.hi, "three held roots lose >", gap.lo,
          "and their aggregate omission rate exceeds", (gap/fee).lo)


def verify_omission_price(alternating, sharing):
    # The potential is integrated only over the interval where its density is positive.
    scale = I(9)*cap
    fresh = scale*(one+one/scale).ln()
    age_one = scale*(one+one/(scale+one)).ln()
    age_two = scale*(one+one/(scale+I(2))).ln()
    miss = one/(scale+one)
    base = I("0.00004")
    price_slope = I(2)*(one-fresh)+base
    cutoff = (one/price_slope-one)/I(9)
    exponent = I("0.1367")
    anchor = I("5.1618")
    factor = growth*(I(11)-anchor)*I("1.0461")
    largest_lapse = (I("2.1072")*anchor.power(I("-0.0793"))
                     *((one+cap).power(I("0.3246"))-one)*(I("1.587")/(one+I(9)*cutoff)).exp())
    assert Decimal("0.05") < largest_lapse.lo < largest_lapse.hi < cutoff.lo < cutoff.hi < cap.lo
    recovery = ((one-price_slope)*(cutoff.power(exponent)-largest_lapse.power(exponent))/exponent
                - I(9)*price_slope*(cutoff.power(one+exponent)-largest_lapse.power(one+exponent))
                /(one+exponent))/factor
    price = fresh-age_one+miss*recovery
    assert Decimal("0.00003647") < price.lo < price.hi < base.lo
    full_fraction = I(2)*price/(sharing+price)
    sole_fraction = price/sharing
    assert full_fraction.lo > Decimal("0.7194") and sole_fraction.lo > Decimal("0.5618")
    assert (sharing-price).hi < Decimal("0.00002845")
    assert (I(505000000)*fresh-I(12)).lo > 504000000
    # Four labels give the largest endpoint allowances among the residual systems.
    horizon = I(213000000)
    initial_deficit = I(4*12+4)
    span = initial_deficit+I(4*22)+(sharing-price)*horizon
    horizon_slope = I("8.5")*span+initial_deficit+(sharing+one-fresh)*horizon
    assert horizon_slope.hi < 70000
    print("C2 residual full-slot frequency at a gain tie >", full_fraction.lo,
          "and sole-omission share for each omitted label >", sole_fraction.lo)
    print("C2 maximum finite-horizon log-strength slope at 213 million days <", horizon_slope.hi)
    assert (I(5)*fresh-alternating).lo > Decimal("4.9997823")
    assert (I(5)*fresh-price).hi < Decimal("4.9998875")
    # Until the sixth report the best L1 prefix attempts a new lesson daily.
    lesson_scale = I(9)*I("3.7145")
    lesson_days = [lesson_scale*(one+one/(lesson_scale+I(a))).ln() for a in range(5)]
    rho = I("0.9")
    gain_lower = I(5)*fresh-alternating
    gain_upper = I(5)*fresh-price
    assert (I(5)*(fresh-lesson_days[4])).hi < (rho*fresh).lo
    assert (I(5)*rho*fresh).hi < gain_lower.lo
    weighted = sum((I((5-a)*(6-a))*f for a, f in enumerate(lesson_days)), I(0))
    reward = rho*weighted/I(12)
    report_lo = (reward-I("3.5")*gain_upper).lo
    report_hi = (reward-I("3.5")*gain_lower).hi
    assert Decimal("-12.4700") < report_lo < report_hi < Decimal("-12.4695")
    print("C2 L1 optimal sixth reporting payoff between", report_lo, "and", report_hi)
    for n, ceiling in ((5, "0.000212"), (4, "0.000247")):
        half_count = I(n)/I(2)
        assert ((half_count*alternating-price)/(half_count-one)).hi < Decimal(ceiling)
    assert (fresh-(age_one+age_two)/I(2)).lo > base.hi
    assert (one-fresh+base).hi < Decimal("0.5")
    # There are at most six initial days on which the omission credit exceeds the deficit.
    assert (fresh-scale*(one+one/(scale+I(6))).ln()).lo > Decimal("0.000142")
    assert (I(400)-I(82125)*I("0.000142")).lo > 388
    print("C2 critical omission credit: lower bound", price.lo, "node-days per omitted review")
    return price


def verify_bank_comparison():
    exponent = I("0.3246")
    ell = I("1.587")

    def elasticity(strength):
        return exponent*strength/(one+strength)/(one-(one+strength).power(I(0)-exponent))

    for j in range(200):
        left = one+I(j)/I(25)
        right = one+I(j+1)/I(25)
        root = left.power(I("0.5"))
        slope = elasticity(I(121)*right)-ell*root/((one+root)*(one+root))
        assert slope.lo > Decimal("0.0021")
    assert (exponent-ell*I(3)/I(16)).lo > 0
    largest_lapse = (I("2.1072")*I("5.1618").power(I("-0.0793"))
                     *((one+cap).power(exponent)-one)*ell.exp())
    assert largest_lapse.hi < 121
    after_one_good = I(121) + (growth*(I(11)-I("5.1618"))*I(121).power(I("0.8633"))
                               *(I("1.0461").exp()-one))
    assert after_one_good.hi < 3638
    print("C2 first raw positive-age Good after any lapse <", after_one_good.hi)

    # Follow the raw branch to the final Good. An intermediate cap would
    # prevent this record from starting at the most recent departure.
    anchor, contraction = I("5.1618"), I("0.969")
    def return_output(seed):
        miss = one-recall(cap, one, False)
        strength = (I("2.1072")*seed.power(I("-0.0793"))
                    *((one+cap).power(exponent)-one)*(ell*miss).exp())
        difficulty = anchor+contraction*(seed-anchor+I("1.795"))
        assert difficulty.hi < 10
        for age in (750, 10000):
            assert strength.hi < cap.lo
            miss = one-recall(strength, I(age), False)
            strength = (strength + growth*(I(11)-difficulty)*strength.power(I("0.8633"))
                        *((I("1.0461")*miss).exp()-one))
            difficulty = anchor+contraction*(difficulty-anchor)
        return strength

    left, right = I("6.06207157"), I("6.06207158")
    assert return_output(left).lo > cap.hi and return_output(right).hi < cap.lo
    print("C2 two-Good cap threshold, departure difficulty in", left.lo, right.hi)
    assert (elasticity(I(160))-ell/I(4)).lo > 0
    assert ((ell-I(4)*elasticity(cap)).exp()-one).hi < Decimal("0.213")
    assert (one-I(121)/I(160)).lo > Decimal("0.213")
    print("C2 bank comparison: all ages preserve order up to strength 121; "
          "the first reversing lapse preserves conditional mean inverse strength")


def verify_lapse_reversal_cost():
    ell, exponent = I("1.587"), I("0.3246")
    # G minus the one-day miss is the age-one cap reward.
    aged = I(9)*cap*(one + one/(one+I(9)*cap)).ln()
    left = Decimal(100)
    minimum = Decimal("Infinity")
    minimum_age = Decimal("Infinity")
    while left < cap.lo:
        right = min(cap.lo, left*Decimal("1.005"))
        a, b = I(left), I(right)
        elasticity = exponent*b/(one+b)/(one-(one+b).power(I(0)-exponent))
        lower = I(elasticity.lo)
        if lower.lo < (ell/I(4)).hi and (ell-I(4)*lower).hi > 0:
            # Enclose the smaller root of ell*x/(1+x)^2 = lower.
            discriminant = ell*(ell-I(4)*lower)
            assert discriminant.lo > 0
            ratio = I(2)*lower/(ell-I(2)*lower+discriminant.power(I("0.5")))
            minimum_age = min(minimum_age, (I(9)*a*ratio).lo)
            assert (aged-one/(one+ratio)).lo > 0
            excess_deficit = I(9)*a*(aged*ratio-(one+ratio).ln())
            minimum = min(minimum, excess_deficit.lo)
        left = right
    assert minimum.is_finite() and minimum > 400
    assert minimum_age.is_finite() and minimum_age > 1450
    # At low virtual strength either the common lapse stays ordered or the
    # recall advantage already earned covers its conditional recovery cost.
    s, w, age = I(163), I(188), I(1450)
    q_s = (one+s).power(exponent)-one
    q_w = (one+w).power(exponent)-one
    elasticity_s = exponent*s*(one+s).power(exponent-one)/q_s
    order_margin = (q_w/q_s).ln()-ell/I(4)*(w/s).ln()
    earned = (age*age-one)/(I(2)*age)*I(9)*(w-s)/(I(9)*s+age)
    assert elasticity_s.lo > (ell/I(4)).hi and order_margin.lo > 0
    assert earned.lo > 54
    print("C2 minimum deficit preceding a potentially order-reversing review >", minimum)
    print("C2 reversing tests require age >", minimum_age,
          "and the earned credit at strengths 163 and 188 exceeds", earned.lo,
          "times the common-lapse probability")


def verify_omission_forecast():
    # Upper log-strength Riemann sums for V(s), the miss-probability bound
    # up to a cap. The integrand increases with log strength.
    factor = growth * (I("1.0461").exp()-one)
    w = I("0.1367")
    assert (growth / cap.power(w)).lo > 1

    def remaining(strength):
        left = Decimal(strength)
        total = I(0)
        while left < cap.lo:
            right = min(cap.lo, left*Decimal("1.005"))
            denominator = (one+factor/I(right).power(w)).ln()
            total += (I(right)/I(left)).ln()/denominator
            left = right
        return total

    scale = I(9)*cap
    slope = I("0.1")
    fresh = scale*(one+one/scale).ln()
    eta = I("0.000142")
    # X_j is the cumulative positive credit on omission ages 1 through j.
    # At each endpoint strength, find the first positive term and sum its
    # suffix by integrating the recall curve once over the full interval.
    for strength, crossings in ((I(".05"), (303, 398)), (cap, (4647, 5366))):
        c = I(9)*strength
        first = 1
        while True:
            credit = fresh-eta-c*(one+one/(c+I(first))).ln()
            if credit.lo > 0:
                break
            assert credit.hi <= 0
            first += 1
        for target, crossing in zip((300, 395), crossings):
            for last in (crossing-1, crossing):
                count = I(last-first+1)
                total = count*(fresh-eta)-c*(one+count/(c+I(first))).ln()
                if last < crossing:
                    assert total.hi < target
                else:
                    assert total.lo > target and total.hi < target+1
    assert ((I(94)-I(43))/I(94)).lo > Decimal(".5425")
    for x in (one/I(3), I(8192)/scale):
        assert (fresh-eta-(one+x).ln()/x).lo > slope.hi
    assert (lapse*((one+cap).power(I("0.3246"))-one)).lo > 23
    lapse_charge = I(2)+remaining("23")
    assert lapse_charge.hi < Decimal("5.04")

    def required(rotating_peers):
        return I(398)/I(44)-one-I(rotating_peers)*(one+I(3990)/scale)

    assert remaining("0.05").hi < required(1).lo
    assert (remaining("200")+lapse_charge).hi < required(1).lo
    assert (I(2)*remaining("32")).hi < required(2).lo
    assert (I(3)*remaining("354")).hi < required(3).lo
    # Forecast through the first crossing of 398 at intervention price five.
    # Each realized grade day contributes at most one to the surprise sum.
    surprise = I(398)/I(5)-one
    peer_allowance = remaining("0.05")+one+I(8192)/scale
    assert (I(3)*peer_allowance+I(11)*lapse_charge).hi < surprise.lo
    assert (I(2)*peer_allowance+I(12)*lapse_charge).hi < surprise.lo
    assert (I(3)*(remaining("1215")+one+I(8192)/scale)+I(14)*lapse_charge).hi < surprise.lo
    assert surprise.lo > 78
    print("C2 omitted-root forecast: peer strength charges above",
          *(required(r).lo for r in (1, 2, 3)), "with lapse charge below", lapse_charge.hi)


def verify_lapse_strength_price():
    ell, exponent = I("1.587"), I("0.3246")
    # Only these miss probabilities can make the raw log-lapse slope negative.
    assert (ell*I("0.25")*I("0.75")).hi < exponent.lo
    assert (lapse*((one+I(160)).power(exponent)-one)).lo > 7
    cells = []
    for j in range(250, 750):
        q0, q1 = I(j)/I(1000), I(j+1)/I(1000)
        peak = q1 if j < 500 else q0
        integral = I(0)-(one-q0).ln()-q0
        slope = ell*peak*(one-peak)
        cells.append((q1, integral, slope))
    left = Decimal(160)
    minimum = Decimal("Infinity")
    while left < cap.lo:
        right = min(cap.lo, left*Decimal("1.005"))
        v = I(right)
        elasticity = exponent*v/(one+v)/(one-(one+v).power(I(0)-exponent))
        scale = I(9)*I(left)
        initial_day = one/(I(2)*scale)
        for q1, integral, slope in cells:
            negative = (slope-elasticity).hi
            if negative > 0:
                price = (scale*integral-initial_day)/(q1*I(negative))
                minimum = min(minimum, price.lo)
        left = right
    assert minimum.is_finite() and minimum > 70300
    print("C2 accrued reward per expected unit of reversed log strength >", minimum)


def verify_strength_sensitivity():
    w = I("0.1367")
    h = I("1.0461")
    k = growth * h / cap.power(w)
    half_range = I("0.51")
    assert ((w + one - half_range) * k / (one + k * half_range)).lo > Decimal("0.5")
    small_scale = growth / I(16).power(w)
    small_k = small_scale * h
    large_growth = small_scale * ((I("0.98") * h).exp() - one)
    assert (I("8.5") * (w + I("0.02")) * small_k / (one + small_k)).lo > 1
    assert (I("8.5") * w * large_growth / (one + large_growth)).lo > 1
    exponent = I("0.3246")
    raw_lapse = I("2.1072") * (I(17).power(exponent) - one) * I("1.587").exp()
    elasticity = exponent * I(16) / (I(17) * (one - I(17).power(I(0) - exponent)))
    assert raw_lapse.hi < Decimal("15.55") and elasticity.hi < Decimal("0.51")
    eta = I("0.000142")
    fresh_miss = one / (I(18) * cap)
    span_factor = I("9.5")
    assert (span_factor * I(5000) + (eta + fresh_miss) * I(143000000)).hi < 70000

    def finite_horizon_slope(horizon):
        deficit = I(4) * (I(22) + eta * horizon / I(2))
        return span_factor * deficit + fresh_miss * horizon

    long_slope = finite_horizon_slope(I(25400000))
    discount_slope = finite_horizon_slope(one / (one - (I(-1) / I(180)).exp()))
    assert long_slope.hi < 70000 and discount_slope.hi < 837
    print("C2 one-coordinate slopes at 25.4 million days and the provisional discount <",
          long_slope.hi, discount_slope.hi)

    scale = I(9) * cap
    gain = scale * (one + one / scale).ln()
    age_loss = gain - scale * (one + one / (scale + I(40))).ln()
    interval_days = I(82)
    a = one / age_loss + interval_days / (gain - I("0.5"))
    assert (a * eta).hi < 1
    cap_miss = one / (scale + one)
    span = I(7129)
    weight_sum = (interval_days * (one + I(2) / (cap_miss * (one - cap_miss)))
                  + a * span) / (one - a * eta)
    two_root_slope = span_factor * span + (one - gain + eta) * weight_sum
    assert two_root_slope.hi < 70000
    print("C2 two-root slope at bias oscillation 7129 <", two_root_slope.hi)

    initial = I(350)
    initial_scale = I(9) * initial
    assert (gain - initial_scale * (one + one / initial_scale).ln()).lo > eta.hi
    assert (gain - scale * (one + one / (scale + I(5))).ln()).lo > eta.hi
    q = I("0.15")
    age_ratio = q / (one - q)
    k0 = growth / cap.power(w)
    v = (I(0) - (one - q).ln()) / (one + k0 * ((h * q).exp() - one)).ln()
    assert v.hi < 1
    p = (initial / cap).power(v)
    deadline = (I(18) * (cap - initial) / (k0 * h * (one - q))
                + I(18) * cap * age_ratio + I(4))
    barrier = p * (initial_scale * (age_ratio * gain - (one + age_ratio).ln()) - I(4))
    branch_probability = (one - q) * p * p
    distance = eta * deadline / branch_probability
    assert deadline.hi < 51072 and barrier.lo > Decimal("8.84") > (eta * deadline).hi
    assert branch_probability.lo > Decimal("0.0416") and distance.hi < 175
    print("C2 capped two-root branch: probability >", branch_probability.lo,
          "and bias below the maximum by at most", distance.hi)


def verify_two_root_bias_range():
    c = I(9) * cap
    gain = c * (one + one / c).ln()
    eta, ep = I("0.000142"), I("0.000143")
    anchor, contraction = I("5.1618"), I("0.969")
    low, h, w = I(350), I("1.0461"), I("0.1367")
    k0 = growth / cap.power(w)
    power80 = contraction.power(I(80))
    trained = I(11) - anchor - (I(10) - anchor) * power80
    product_floor = (I(2) / (I(18) * (I(2)*(one-gain) + eta)
                             * (one + one/(I(9)*low)))).power(I(2))
    assert product_floor.lo > 414000
    short_days = I(11+10*80) + I(2)*(cap-low)*(I(9)+I(5)/low)/(k0*h*trained)
    assert (eta * short_days).hi < Decimal("0.992")

    def exponent(q):
        return (I(0) - (one-q).ln()) / (one+k0*((h*q).exp()-one)).ln()

    q0 = I("0.07")
    x = q0 / (one-q0)
    assert exponent(q0).hi < Decimal("0.60") and exponent(I("0.2")).hi < Decimal("0.68")
    p = (low / cap).power(I("0.60"))
    assert (p*(I(9)*low*(x*(gain-eta)-(one+x).ln())-I(4))).lo > Decimal("0.992")
    initial = I("0.992")/(one-q0)*(cap*low/product_floor).power(I("0.60"))
    assert initial.hi < Decimal("2.25")
    assert (gain*c/(c+one)-ep).lo > Decimal("0.999")
    assert (eta*(one+one/c).power(I(2))).hi < ep.lo

    def increment(z):
        return (z+I(6)).power(I(2))/(I("1.8")*c)

    # A positive drift on either run is confined to its first 1000 days.
    assert (gain*c/(c+I(1001))).lo > Decimal("0.96")
    assert (I("0.96")*I(1000)/c).lo > (ep+I(202)/c).hi
    # d(z) <= .004(z+6), so the quadratic allowance also covers its own drift.
    assert (I(206)/(I("1.8")*c)).hi < Decimal("0.004")
    assert (ep*c + I("0.96")).hi < 6
    assert (I("1.004").power(I(2))*I("1.8")).hi < Decimal("1.92")
    assert (I("1.004").power(I(2))).hi < 2

    t = (cap/low).power(I("0.68"))
    b = I("2.25")
    for _ in range(80):
        step = max(increment(b).hi, (increment(b*t)/t).hi)
        b = I((b+I(3)*I(step)).hi)
    assert b.hi < Decimal("2.55")

    # A convex, piecewise linear upper bound on the distance from maximum bias.
    # Using exact Decimal upper endpoints makes adjoining cells share a vertex.
    speed = k0*h*I("0.9")*trained/I(9)
    left_value, previous_rate = I("3.2"), I(0)
    for left in range(350, 3650, 5):
        s = I(left)
        assert left_value.lo > (I("2.55")*((s+I(5))/low).power(I("0.68"))).hi
        z = left_value + I("0.25")
        assert z.hi < (I("0.025")*s).lo
        diff = increment(z)
        peak = z + I(3)*diff
        charge = diff + I(2)*(ep+peak/c) + peak/(I(9)*s)
        rate = I(max(previous_rate.hi, (charge/speed).hi))
        next_value = I((left_value+I(5)*rate).hi)
        assert (next_value-left_value).hi < Decimal("0.25")
        previous_rate = I(((next_value-left_value)/I(5)).hi)
        left_value = next_value
    assert left_value.hi < 33
    capped_weight = (left_value+I(3)*increment(left_value))/I("0.9")
    assert capped_weight.hi < 38 and ((I(13)+I(3)*increment(I(13)))/I("0.8")).hi < 38
    assert (I("2.55")*t).hi < 13
    # The miss threshold forces at least floor(.9s) paid omission days.
    assert (I("0.25")-x-one/(I(9)*low)).lo > Decimal("0.1")
    assert (I(1)/I(9)).lo > Decimal("0.1")
    assert (I("0.025") + I(3)*I("0.004")*(I("0.025")+I(6)/low)).hi < Decimal("0.027")
    barrier_per_strength = I(9)*(I("0.1")*gain-I("1.1").ln()) - one/low
    assert barrier_per_strength.lo > (I("0.027")+I("0.9")*(ep+I("0.027")/I(9))).hi

    weight = I(38)
    for _ in range(312):
        step = (I("2.001")*weight+I(7)).power(I(2))/(I("1.83")*c)
        required = (I("2.001")*(weight+step)+ep*c+I("0.999")).power(I(2))/(I("1.998")*c)
        assert step.lo > required.hi
        weight = I((weight+step).hi)
    assert weight.hi < 300
    days = I(6000)
    assert (I("0.999")*days*(days-one)/(I(2)*c)).lo > (I(300)+days*(ep+I("2.001")*I(300)/c)).hi
    assert (days*(days+one)/(I(2)*c)).hi < 550
    d1 = gain - c*(one+one/(c+one)).ln()
    success = (c/(c+one)).power(I(621))
    assert ((I(48)+I(621)*d1)/success).hi < 50
    error_factor = I(2)*(I(10)-anchor)*contraction.power(I(310))/(one-contraction)
    assert error_factor.hi < Decimal("0.018")
    # The coefficient bounds here reproduce the earlier one-slot slope estimate.
    age_loss = gain - c*(one+one/(c+I(40))).ln()
    a = one/age_loss+I(82)/(gain-I("0.5"))
    cost = (one-gain+eta)/(one-a*eta)
    q_cap = one/(c+one)
    assert (I("9.5")+cost*a).hi < Decimal("9.681")
    assert (cost*I(82)*(one+I(2)/(q_cap*(one-q_cap)))).hi < 986
    assert (I(900)+error_factor*(I("9.681")*I(1120)+I(986))).hi < 1120
    print("C2 two-root bias: joint cap weight <", capped_weight.hi,
          "cooled weight <", weight.hi, "and absolute range < 1120")

    # Compare the best ordered fresh memory with an arbitrary first age.
    old_slope = I("9.681")*I(1120) + I(986)
    assert old_slope.hi < 12000 and (I("1.587")*I(12000)).hi < c.lo
    preparation = (I(48)+I(1000)*d1)*(one+one/c).power(I(1000))
    range_bound = preparation + eta + I(2)*contraction.power(I(500))*old_slope/(one-contraction)
    assert range_bound.hi < 50
    assert (I("9.681")*I(50)+I(986)).hi < 1471
    floor_scale = I(9)*I("0.05")
    age_credit = ((one+floor_scale)/(I(2)+floor_scale)).power(I(2))
    assert age_credit.lo > Decimal("0.35") > (I("1.587")*I(1500)/c).hi

    # Total pair surplus on a run, after charging the missed third root.
    v = gain-eta
    run = I(1900)
    assert (I(50)-v*run+c*(one+run/c).ln()).hi < 0
    assert (c/(c+run)).hi < v.lo  # decreasing for every longer run
    assert (c*(v-one-v.ln())).hi < Decimal("0.001")
    assert (run/c+I(50)/(c+one)).hi < Decimal("0.060")
    assert (I(9)*v-c*(one+I(9)/(c+one)).ln()).lo > 0
    print("C2 ordered two-root maximum: full bias range <", range_bound.hi,
          "and each pair needs joint-review runs shorter than 1900 on three roots")

    q = I("0.1")
    x = q/(one-q)
    price = exponent(q)
    for size, limit in [(3, 26), (4, 53)]:
        m = I(size)
        product_floor = (m/(I(18)*(m*(one-gain)+eta)*(one+one/(I(9)*low)))).power(m)
        budget = eta * (I(405)*m + m*(cap-low)*(I(9)+I(5)/low)/(k0*h*trained))
        weight_at_crossing = (product_floor/(low*cap.power(m-one))).power(price)
        cost = weight_at_crossing * (I(9)*low*(x*(gain-eta)-(one+x).ln())-I(4))
        prob = (product_floor/cap.power(m)).power(price)*(one-q).power(m-one)
        assert price.hi < 1 and cost.lo > budget.hi
        assert (budget/prob).hi < limit
        print("C2", size, "roots, first cap below bias maximum by at most", (budget/prob).hi)


def verify_hold_comparison():
    width = I("0.000001")
    low = cap*(I(-3)*width).exp()
    exponent = I("0.3246")
    elasticity = exponent/(one-(one+low).power(I(0)-exponent))
    assert elasticity.hi < Decimal("0.4")
    assert (I("1.587")/I(4)).hi < Decimal("0.4")
    upper_lapse = I("2.1072")*((one+cap).power(exponent)-one)*I("1.587").exp()
    assert upper_lapse.hi < low.lo
    miss = one/(one+I(9)*cap)
    relative_gain = growth*cap.power(I("-0.1367"))*((I("1.0461")*miss).exp()-one)
    assert (low*(one+relative_gain)).lo > cap.hi
    assert (I(3)*width).exp().hi < Decimal("1.05")
    print("C2 near-cap holds: a positive-age Good caps both copies; a lapse contracts log error by 0.4")


def verify_difficulty_preparation():
    anchor = I("5.1618")
    contraction = I("0.969")
    shift = I("1.795")
    clip_threshold = anchor+(I(10)-anchor)/contraction-shift
    strength, difficulty = I("0.05"), I(10)
    for _ in range(5):
        # Growth at fixed miss probability is increasing in strength.
        strength = cap.minimum(strength + growth*(I(11)-difficulty)
                               *strength.power(I("0.8633"))*((I("1.0461")*I("0.99")).exp()-one))
        difficulty = anchor+contraction*(difficulty-anchor)
    assert strength.lo == cap.lo
    assert anchor.hi < clip_threshold.lo and clip_threshold.hi < difficulty.lo
    assert (contraction*shift).hi < (contraction*(I(10)-anchor)).lo
    assert (contraction*(I(10)-anchor+shift)).lo > (I(10)-anchor).hi
    largest_lapse = (I("2.1072")*clip_threshold.power(I("-0.0793"))
                     *((one+cap).power(I("0.3246"))-one)*I("1.587").exp())
    assert largest_lapse.hi < cap.lo

    k = Fraction("0.969")
    jump = k*Fraction("1.795")
    maximum = 10-Fraction("5.1618")
    assert jump*(1+k) < maximum < jump*(1+k+k*k)
    floor = Fraction(1, 20)
    spaced_good = 9*floor/(900*floor+1)
    age_one_lapse = 1/(9*Fraction(cap.lo)+1)
    assert spaced_good == Fraction(9, 920) and age_one_lapse == Fraction(1, 32851)
    assert age_one_lapse*spaced_good**5 > Fraction(27, 10**16)
    assert jump == Fraction(347871, 200000) and maximum/jump == Fraction(56920, 20463)
    assert k.denominator == 1000 and (maximum/jump).numerator % k.denominator != 0
    prime = 359
    assert all(prime % d for d in range(2, 19))
    assert jump.numerator % prime == 0 and maximum.numerator % prime != 0
    assert all(n % prime for n in (k.numerator, k.denominator, jump.denominator, maximum.denominator))
    print("C2 difficulty: the two exact seed classes are disjoint; five spaced Goods reach the cap")


def recovery_potentials(price, threshold, exception_cost, ceiling, starts):
    """Construct a decreasing density paying for the largest possible Good increment."""
    exponent, anchor = I("0.1367"), I("5.1618")
    factor = growth*(I(11)-anchor)*I("1.0461")
    scale = I(9)*cap
    unfresh = one-scale*(one+one/scale).ln()
    ends = [Decimal("0.05")]
    slopes, areas = [], [I(0)]

    while ends[-1] < ceiling:
        left = ends[-1]
        boundary = min(threshold, ceiling) if left < threshold else ceiling
        right = min(left*Decimal("1.02"), boundary)
        low, high = I(left), I(right)

        def available(age):
            a = I(age)
            ratio = (I(9)*low+a)/(I(9)*low+a+one)
            return ((a+one)*(a+one)/(I(2)*a)*ratio
                    -(a+one)*unfresh-a*price-I(9)*high*((one+one/a)*unfresh+price))

        # Age nine bounds all later ages before crediting the lapse.
        minimum = available(9).lo
        base_lapse = I("2.1072")*anchor.power(I("-0.0793"))*((one+high).power(I("0.3246"))-one)
        for age in range(1, 9):
            lapse_upper = base_lapse*(I("1.587")*I(age)/(I(9)*low+I(age))).exp()
            charge = available(age)
            point = max(ends[0], lapse_upper.hi)
            if point < left:
                j = bisect_right(ends, point)-1
                charge += areas[-1]-areas[j]-slopes[j]*(I(point)-I(ends[j]))
            if age == 1 and left >= threshold:
                charge += exception_cost*(one+I(9)*low)
            minimum = min(minimum, charge.lo)
        assert minimum > 0, (price.lo, threshold, left, minimum)
        density = (I(minimum)/(factor*high.power(one-exponent))).lo
        if slopes:
            density = min(density, slopes[-1].lo)
        slopes.append(I(density))
        areas.append(areas[-1]+I(density)*(high-low))
        ends.append(right)
    # Integrate the piecewise-constant density from each requested start.
    values = []
    for start in starts:
        j = bisect_right(ends, start)-1
        values.append(areas[-1]-areas[j]-slopes[j]*(I(start)-I(ends[j])))
    return values


def verify_two_cooled_caps():
    c = I(9) * cap
    gain = c * (one + one/c).ln()
    loss = I("0.000059844")
    miss_price = gain * (one - one/c)
    assert (I(5)*(gain-loss) - c*(one+I(5)/c).ln()).lo > 0
    end_deficit = I("0.0005")
    duration = I(5*501)*end_deficit/(end_deficit-loss)
    credit = loss*duration
    survival = one-credit/miss_price
    assert survival.lo > Decimal("0.82")
    assert ((one+I(16)/c)*credit/survival).hi < Decimal("0.206")
    assert (gain-c*(one+one/(c+I(17))).ln()).lo > end_deficit.hi
    assert (I("4.8382")*I("0.969").power(I(500))).hi < Decimal("0.00000071")
    assert ((one/(I(2)*(one-gain+loss))-one)/I(9)).lo > 739

    coefficient = growth * cap.power(I("-0.1367")) * (I(11)-I("5.161801"))
    assert (coefficient*I("1.0461")*I("0.9")/I(9)).lo > Decimal("1.03")
    chord = (one/I("0.9")).ln()/(one+coefficient*((I("0.10461")).exp()-one)).ln()
    assert chord.hi < Decimal("0.144")
    for m in (3, 4):
        harmonic = one / (I(18)*(one-gain+loss/I(m))*(one+one/I(9*739)))
        assert (I(m)*(cap-harmonic)/I("1.03")).hi < 7030
        uncut = (harmonic/cap).power(I("0.144")*I(m))
        assert (I("0.9")*uncut).lo > Decimal("0.54")
        # Up to one earlier clip and at most m-1 clips on the terminal day.
        assert (I("0.9").power(I(m))*uncut).lo > Decimal("0.43")

    assert (c*loss*(one+one/c)).hi < 2
    assert (I("0.54")*(gain*c/(c+one)-loss*(one+one/c))).lo > Decimal("0.539")
    assert (I("0.54")*gain*I(20)/(c+I(21))).lo > (I(10)/c).hi
    chunk = (I("10.04") + I("10.58").power(I(2))/I("1.078"))/c
    assert chunk.hi < Decimal("0.04")
    final = one/(one/I("3.326")-I(7300)/(I("1.078")*c))-I("3.12")
    assert final.hi < Decimal("7.5")
    assert (I(369)*(I("0.54")*(I("0.49")/I("9.49")-(one-gain))-I(10)/c)).lo > 8
    assert (I(750)*(I("0.539")*I(750)-I(10))/c).lo > 8
    assert 7030+8*3651+7300*1501+2 < 11_000_000
    assert (survival*I("0.43")*((I(0)-I(11_000_016))/c).exp()).lo > Decimal("1e-146")
    print("cooled cap pair", "initial Good probability >", survival.lo,
          "maximum normalized distance <", final.hi)


def verify_recent_caps():
    """Pay for subcap omissions and count capped mornings of ages zero and one."""
    price, cap_credit = I("0.0000913"), I("0.00003074")
    threshold, reserve, lapse_charge = I(2200), I("0.035"), I("0.49")
    floor, short_lapse, any_lapse = recovery_potentials(
        price, threshold.lo, I(0), threshold.lo,
        [Decimal("0.05"), Decimal(25), Decimal(121)])
    assert floor.hi < Decimal("0.901")
    assert short_lapse.lo > (reserve+lapse_charge).hi and any_lapse.lo > reserve.hi

    scale = I(9)*cap
    fresh = scale*(one+one/scale).ln()
    anchor, kappa = I("5.1618"), I("0.969")
    raw_lapse = I("2.1072")*anchor.power(I("-0.0793"))*((one+cap).power(I("0.3246"))-one)
    assert (raw_lapse*I("1.587").exp()).hi < 121
    assert (raw_lapse*(I("1.587")*I(6)/(I(9)*threshold+I(6))).exp()).hi < 25

    def deficit(s, age):
        length, c = I(age+1), I(9)*s
        return length*fresh-c*(one+length/c).ln()

    assert (deficit(cap, 7)-I(7)*price).lo > 0
    assert (deficit(cap, 8)-deficit(cap, 7)-price).lo > 0
    boundary = max((I(a)*price-deficit(cap, a)).hi for a in range(7))
    assert (price+I(boundary)).hi < Decimal("0.001")

    def excess(s, age):
        a = I(age)
        return (a*price-deficit(s, age)-lapse_charge*a/(I(9)*s+a)).maximum(I(0))

    maximum = I(0)
    for age in range(1, 7):
        extra = excess(cap, age)
        maximum = maximum.maximum(extra)
        assert extra.hi < (I(2)*cap_credit).lo
    area = I(0)
    for right in range(2210, 3651, 10):
        density = max((excess(I(right), a)/I(a)).hi for a in range(1, 7))
        area += I(10)*I(density)
    speed = growth*cap.power(I("-0.1367"))*(I(11)-anchor)*I("1.0461")/(I(9)+I(6)/threshold)
    offset = (I(10)-anchor)/(I(11)-anchor)
    assert (area/speed+maximum*(one+offset/(one-kappa))).hi < reserve.lo
    allowance = floor+reserve+I("0.002")
    assert allowance.hi < Decimal("0.938")
    assert (I("0.938")+cap_credit).hi < Decimal("0.94")
    deficit_bound = I("0.000059844")
    mean_count = (price-deficit_bound)/cap_credit
    assert mean_count.lo > Decimal("1.02329")
    assert ((mean_count-one)/I(8)).lo > Decimal("0.0029")
    assert (price-deficit_bound-cap_credit).lo > Decimal("0.00000071")
    print("C2 recent caps: mean count >", mean_count.lo,
          "and reward penalty before a fresh pair >", (price-deficit_bound-cap_credit).lo)

    # Retain the cost of each capped block instead of assigning it to mornings.
    margin = price-deficit_bound
    for age in range(1, 7):
        miss = I(age)/(scale+I(age))
        credit = excess(cap, age)
        assert credit.hi < (I("1.51")*miss).lo
        for slots, allowance_per_lapse in [(1, 15664), (3, 111096)]:
            assert (I(slots)*credit).hi < (margin*(one+I(allowance_per_lapse)*miss)).lo
    lapse_rate = I("0.00002083")
    assert (margin/I("1.51")).lo > lapse_rate.hi
    cutoff, cooling = 15700, 15760
    jump = I("1.795")*kappa
    offset_floor = jump*kappa.power(I(cutoff))
    assert ((I(10)-anchor)*kappa.power(I(cooling))).hi < (offset_floor/I(2)).lo
    short_phases = lapse_rate*(one-I(15664)/I(cutoff+1))
    exchanges = short_phases/I(2*(cooling+1))
    gain_gap = exchanges*offset_floor/(I(2_000_000)*(scale+one))
    assert gain_gap.lo > Decimal("7.9e-238")
    assert (I("7.9e-238")/(I(50)+deficit_bound)).lo > Decimal("1.57e-239")
    clustered = ((one-I("1e-33"))*I("1.795")*kappa.power(I(111097))*lapse_rate
                 /(I(4_100_000)*(scale+one)))
    assert clustered.lo > Decimal("1e-1535")
    # Omission run ending just before the next nonfresh review.
    peer_rate = fresh-deficit_bound
    peak = scale*((one/peer_rate).ln()-one+peer_rate)
    assert peak.hi < Decimal("0.001")
    penalized_rate = peer_rate-I("0.25")
    tail_peak = scale*((one/penalized_rate).ln()-one+penalized_rate)
    assert (I(50)+deficit_bound+tail_peak).hi < 1400
    separation = I("7.9e-238")
    replay_error = I(6)*(I(10)-anchor)*kappa.power(I(18000))/(one-kappa)
    assert (replay_error*(I(11)+one/separation)).hi < Decimal("0.5")
    print("C2 three-root gain above a daily cap and an optimal pair >", gain_gap.lo,
          "and clustered reversal rate under a five-root tie >", clustered.lo)


def verify_isolated_cap_omissions(sharing):
    price, band_price, charge = I("0.0000494"), I("0.0000634"), I("0.0000155")
    floor = Decimal("0.05")
    singleton, = recovery_potentials(price, cap.lo, I(0), cap.lo, [floor])
    assert singleton.hi < 3
    recovery, = recovery_potentials(band_price, Decimal(3000), charge, cap.lo, [floor])
    assert (recovery+I(12)*band_price).hi < Decimal("0.961")

    scale = I(9)*cap
    fresh = scale*(one+one/scale).ln()
    # The consecutive-Good bounds at strengths 25 and 0.05 are
    # verified in verify_clamp_calendars. Here the starting strength is 3000.
    anchor, kappa = I("5.1618"), I("0.969")
    strength, difficulty = I(3000), I(10)
    tests = 0
    while strength.lo < cap.lo and tests < 586:
        miss = one/(one+I(9)*strength)
        raw = strength+growth*(I(11)-difficulty)*strength.power(I("0.8633"))*((I("1.0461")*miss).exp()-one)
        strength = I(min(cap.lo, raw.lo))
        difficulty = I((anchor+kappa*(difficulty-anchor)).hi)
        tests += 1
    assert strength.lo == cap.lo and tests == 586
    deficit = sharing/(one+I(2787)/(one+scale))
    assert deficit.hi < Decimal("0.000059844")
    assert (deficit-price).hi < Decimal("0.000010444")
    # Pay for subcap tests, multiple omissions on the designated day,
    # and a vacancy on either adjacent day.
    assert (band_price/charge-I(4)-I(tests)*(one-fresh)).lo > 0
    windows = (band_price-deficit)/charge-I(tests)*(deficit+one-fresh)
    assert windows.lo > Decimal("0.1854")
    assert (windows/(one+scale)).lo > Decimal("0.00000564")
    assert (I(2)*price/(sharing+price)).lo > Decimal("0.8642")
    miss = one/(one+scale)
    normalization = one/charge+I(tests)
    boundary = I(5)*(I("0.961")/charge+I(tests)*(I(2)-fresh)+I(2))/normalization
    event_credit = one/(miss*normalization)
    time_price = I("0.1854")/normalization
    assert boundary.hi < Decimal("4.807") and event_credit.hi < Decimal("0.505")
    assert time_price.lo > Decimal("0.000002847")
    assert (boundary+event_credit).hi < Decimal("5.312")
    lapse_rate = deficit*(one+(one-fresh)/price)
    assert lapse_rate.hi < Decimal("0.000079")
    isolated = windows-I(101)*lapse_rate-I("2.3e-23")*lapse_rate/(I("1e-18")*miss)
    assert isolated.lo > Decimal("0.1773")
    first_missing = fresh-scale*(one+one/(scale+one)).ln()
    nominal_good = I("0.99")*(one-miss)
    grade_premium = (first_missing/miss+(one-nominal_good)*I("1.225"))/nominal_good
    assert grade_premium.hi < Decimal("1.024")
    print("C2 stopped excess through first isolated cap lapse <", (boundary+event_credit).hi,
          "and gain-tie cross-grade premium <", grade_premium.hi)
    print("C2 stationary alternating deficit <", deficit.hi,
          "and isolated age-one cap tests in three full days/day >", windows.lo)
    verify_strong_peer_returns(deficit, price)


def verify_strong_peer_returns(deficit, price):
    scale, anchor, kappa = I(9)*cap, I("5.1618"), I("0.969")
    fresh = scale*(one+one/scale).ln()
    miss = one/(one+scale)
    # Only an age-one root with fresh peers can give a day near optimal gain.
    core_deficit, time_credit = I("0.0000608"), I("0.0000006")
    daily = deficit+time_credit

    def day_deficit(strength, age):
        c = I(9)*I(strength)
        return fresh-c*(one+one/(c+I(age))).ln()

    first_missing, age_two, age_three = [day_deficit(3650, age) for age in (1, 2, 3)]
    assert min(age_two.lo, (I(2)*first_missing).lo) > core_deficit.hi > daily.hi
    assert (day_deficit(1215, 0)+first_missing).lo > core_deficit.hi
    assert day_deficit(2190, 1).lo > core_deficit.hi
    # At age three the entire outstanding tag interval already pays its cost.
    assert (first_missing+age_two+age_three-I(3)*daily).lo > 0
    assert (day_deficit(1215, 0)+first_missing).lo > daily.hi
    assert (I(2)*daily-first_missing).hi < Decimal("0.0000913")
    upper_recovery, after_lapse, lesson_recovery = recovery_potentials(
        I("0.0000913"), cap.lo, I(0), Decimal(1215), [Decimal("0.05"), Decimal(25), Decimal("3.7145")]
    )
    assert lesson_recovery.lo > Decimal("0.659")
    assert upper_recovery.hi < Decimal("0.866") and after_lapse.lo > Decimal("0.49")
    lapse_upper = (I("2.1072")*I("5.1618").power(I("-0.0793"))
                   *((one+cap).power(I("0.3246"))-one)*(I("1.587")*I(2)/I(9*2190)).exp())
    lapse_lower = lapse*((one+I(2190)).power(I("0.3246"))-one)
    assert lapse_lower.lo > 18 and lapse_upper.hi < 25
    immediate = (daily-first_missing)/miss-after_lapse
    delayed = (I(2)*daily-first_missing-age_two)*(scale+I(2))/I(2)-after_lapse
    assert delayed.hi < 0 and immediate.hi < Decimal("0.497")
    # An unfinished interval has at most its first day's positive excess.
    assert (upper_recovery+daily-first_missing).hi < Decimal("0.8661")
    # Sum the available credit on subcap tests along a growing strength
    # trajectory. Each lapse restarts the difficulty-cooling allowance.
    def surplus_at(strength):
        c = I(9)*I(strength)
        return (daily-day_deficit(strength, 1)-after_lapse/(c+one)).maximum(I(0))
    assert surplus_at(2800).hi == 0
    growth_floor = (growth*(I(11)-anchor)*cap.power(I("-0.1367"))*I("1.0461")
                    /(I(9)+one/I(2800)))
    cooling = (I(10)-anchor)/((I(11)-anchor)*(one-kappa))
    area = sum((I(5)*surplus_at(right) for right in range(2805, 3651, 5)), I(0))
    subcap_cost = (one+cooling)*surplus_at(3650)+area/growth_floor
    lapse_factor = one+(one-fresh)/price
    adjusted_time = time_credit-subcap_cost*lapse_factor*deficit
    factor = one+subcap_cost*lapse_factor
    boundary_cost = (upper_recovery+daily-first_missing
                     +I(5)*subcap_cost*(one+(one-fresh)*(one+I(5)/price)))
    assert subcap_cost.hi < Decimal("0.00559")
    assert (adjusted_time/factor).lo > Decimal("0.00000016")
    assert (boundary_cost/factor).hi < Decimal("0.93")
    assert (immediate/factor).hi < Decimal("0.492")
    assert (adjusted_time/immediate).lo > Decimal("0.00000032")
    strong_tests = I("0.00000032")/miss
    rejected_tests = I(100)*I("0.000079")+I("2.3e-23")*I("0.000079")/(I("1e-18")*miss)
    assert (strong_tests-rejected_tests).lo > Decimal("0.0025")
    # At full admission the last lesson already has an outstanding
    # recovery. A capped age-one lapse also needs one test per 1/q
    # calendar days in expectation, even for a bounded stopping rule.
    admission_cost = I(5)*(I(5)*fresh-deficit)-I(10)*fresh
    lesson = I(9)*I("3.7145")
    quick_reward = sum((I(4-a)*lesson*(one+one/(lesson+I(a))).ln() for a in range(4)), I(0))
    admission_cost += (I(10)*fresh-quick_reward).minimum(fresh-deficit)
    per_mark = immediate-adjusted_time/miss
    assert per_mark.lo > 0
    assert ((boundary_cost-lesson_recovery+I(31)*per_mark)/factor).hi < admission_cost.lo
    print("C2 accumulated subcap credit per lapse <", subcap_cost.hi,
          "and capped tests with strong peers: required lapse rate >", (adjusted_time/immediate).lo)
    print("C2 high-reward morning: loss needed to recover after a short lapse >", after_lapse.lo,
          "and excess credited per immediate lapse <", immediate.hi)


def verify_clamp_calendars(shared_price, omission_price):
    anchor, kappa = I("5.1618"), I("0.969")
    jump, maximum = kappa*I("1.795"), I(10)-anchor
    power_sum = sum((kappa.power(I(14*j)) for j in range(10)), I(0))
    assert (jump*(power_sum+kappa.power(I(140)))-I("0.0008")*power_sum).lo > maximum.hi
    assert (jump/(one-kappa.power(I(15)))).hi < maximum.lo
    strength, probability = cap, one
    lapse_factor = I("2.1072")*anchor.power(I("-0.0793"))*I("1.587").exp()
    lapse_windows = {}
    for tests in range(1, 18):
        probability *= one/(one+I(9)*strength)
        lapse_windows[tests] = probability
        strength = strength.minimum(lapse_factor*((one+strength).power(I("0.3246"))-one))
        if tests == 7:
            assert strength.hi < 12
    assert (probability/I(17)).lo > Decimal("9.87e-41")

    scale = I(9)*cap
    fresh = scale*(one+one/scale).ln()
    # Charge part of the future strength deficit to its generating test.
    cutoff, exponent = I(800), I("0.1367")
    alpha, price = I("0.22"), I("0.20")
    good_cost = alpha*exponent*growth*(I(11)-anchor)*I("1.0461")
    passive_margin = (one-cutoff/cap)*I("1.5")*scale/(scale+I(2))
    assert passive_margin.lo > (good_cost+price).hi
    upper_lapse = (I("2.1072")*anchor.power(I("-0.0793"))*((one+cap).power(I("0.3246"))-one)
                   *(I("1.587")*I(10)/(I(9)*cutoff+I(10))).exp())
    assert upper_lapse.hi < 26
    assert (alpha*(cutoff.power(exponent)-I(26).power(exponent))).lo > price.hi

    def charged_block(age):
        days = I(age+1)
        deficit = days*fresh-scale*(one+days/scale).ln()
        return deficit+price*I(age)/(scale+I(age)) if age <= 10 else deficit

    slope = charged_block(3)-charged_block(2)
    intercept = I(2)*slope-charged_block(2)
    for age in (1, *range(4, 12)):
        assert charged_block(age).lo > (I(age)*slope-intercept).hi
    assert (fresh-scale*(one+one/(scale+I(12))).ln()).lo > slope.hi
    assert (fresh-scale*(one+one/(scale+I(4))).ln()).lo > slope.hi
    assert (I(4)*slope).hi < 1
    assert (alpha*(cutoff.power(exponent)-I("0.05").power(exponent))).hi < 1
    test_rate = (slope-shared_price)/intercept
    assert test_rate.lo > Decimal("0.3557")
    # Age one and no intervening fresh Goods give a lower strength at
    # each positive-age success. Carry point endpoints to avoid widening.
    strength, difficulty = I("0.05"), I(10)
    successes = 0
    while strength.lo < cap.lo and successes < 2823:
        miss = one/(one+I(9)*strength)
        raw = strength+growth*(I(11)-difficulty)*strength.power(one-exponent)*((I("1.0461")*miss).exp()-one)
        strength = I(min(cap.lo, raw.lo))
        difficulty = I((anchor+kappa*(difficulty-anchor)).hi)
        successes += 1
    assert strength.lo == cap.lo and successes == 2823
    # Converse for the feasible alternating pair: even the fastest
    # sequence at age one, from 25 and anchor difficulty, needs 2787 Goods.
    cap_lapse = (I("2.1072")*anchor.power(I("-0.0793"))*((one+cap).power(I("0.3246"))-one)
                 *(I("1.587")/(one+scale)).exp())
    assert cap_lapse.hi < 25
    upper = I(25)
    for _ in range(2786):
        miss = one/(one+I(9)*upper)
        raw = upper+growth*(I(11)-anchor)*upper.power(one-exponent)*((I("1.0461")*miss).exp()-one)
        upper = I(raw.hi)
    assert upper.hi < cap.lo and (maximum*kappa.power(I(2787))).hi < Decimal("3.71e-38")
    cap_test_rate = (one-I(successes)*(one-fresh))*test_rate-I(successes)*shared_price
    assert cap_test_rate.lo > Decimal("0.1571")
    assert (cap_test_rate/(one+scale)).lo > Decimal("0.00000478")
    print("C2 tests per day at the cap >", cap_test_rate.lo,
          "and cap lapses per day >", (cap_test_rate/(one+scale)).lo)
    assert (test_rate*probability/I(17)).lo > Decimal("3.51e-41")
    assert (I(14)*(fresh-I(108)*(one+one/I(108)).ln()-shared_price)).lo > Decimal("0.063")
    weak_cost = I(14)*(fresh-I(108)*(one+one/I(108)).ln())
    assert (weak_cost/intercept).lo > 703
    assert (weak_cost/(shared_price+omission_price)).lo > 633
    assert ((shared_price-omission_price)/weak_cost).hi < Decimal("0.000444")
    log_step = I(0)-kappa.ln()
    spacing = (maximum/(maximum-jump)).ln()/log_step
    allowance = (maximum/jump).ln()/log_step
    for roots, gaps, rate in ((3, 4, "0.0238"), (4, 6, "0.0121"), (5, 12, "0.0060")):
        cutoff = I(gaps)*spacing-allowance
        forcing = test_rate-I(gaps*(roots-1))/cutoff
        assert forcing.lo > Decimal(rate)
        print(f"C2 {roots}-root maximizing calendar: common-clamp-capable windows/day >", forcing.lo)
        if roots == 5:
            assert (forcing*intercept).lo > Decimal("5.5e-7")
            assert (forcing*lapse_windows[gaps+1]/I(gaps+1)).lo > Decimal("9.1e-35")
    assert spacing.lo > Decimal("14.147")
    print("C2 positive-age tests/day >", test_rate.lo,
          "and 17-lapse window probability >=", probability.lo)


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

    def prepare_cap(extra_lapse):
        state = (I("3.7145"), anchor)
        if extra_lapse:
            state = practice(state, 1, False)
        for _ in range(3):
            state = practice(state, 10000, True)
        assert state[0].lo == cap.lo
        return state

    def cooled_start(state):
        state = practice(state, 1, False)
        stability, difficulty = practice(state, 10000, True)
        # At zero age each Good leaves stability unchanged. Iterate the affine
        # difficulty update in closed form to retain its strict separation.
        return stability, anchor + kappa.power(I(1000))*(difficulty-anchor)

    easy_cap = prepare_cap(False)
    hard_cap = prepare_cap(True)
    assert easy_cap[1].hi < hard_cap[1].lo
    better = cooled_start(easy_cap)
    worse = cooled_start(hard_cap)
    assert better[1].hi < worse[1].lo
    assert Decimal("628.63") < better[0].lo <= better[0].hi < Decimal("628.64")
    assert Decimal("395.56") < worse[0].lo <= worse[0].hi < Decimal("395.58")
    after_better = practice(better, 4600, False)[0]
    after_worse = practice(worse, 4600, False)[0]
    assert Decimal("26.76") < after_better.lo <= after_better.hi < Decimal("26.78")
    assert Decimal("27.02") < after_worse.lo <= after_worse.hi < Decimal("27.05")
    print("Reachable L1 histories: common lapse at age 4600 reverses the stability order")

    # Sum the true grade probabilities on a fixed calendar. Record every
    # endpoint so the comparison also applies to a continuous terminal payoff.
    def calendar(start):
        paths = {(): (start, one)}
        for age in (4600, 100, 720, 3350):
            children = {}
            for history, (memory, mass) in paths.items():
                good_prob = recall(memory[0], I(age), False)
                for grade, prob in ((True, good_prob), (False, one-good_prob)):
                    children[history+(grade,)] = (practice(memory, age, grade), mass*prob)
            paths = children
        cap_mass = I(0)
        for (strength, _), mass in paths.values():
            if strength.lo == cap.lo:
                cap_mass += mass
            else:
                assert strength.hi < Decimal("3649.6")
        return paths, cap_mass

    easy_paths, easy_mass = calendar(better)
    hard_paths, hard_mass = calendar(worse)
    assert Decimal("0.48829") < easy_mass.lo <= easy_mass.hi < Decimal("0.48830")
    assert Decimal("0.57225") < hard_mass.lo <= hard_mass.hi < Decimal("0.57226")
    exceptional = (False, True, True, True)
    all_good = (True,)*4
    for paths, capped in ((easy_paths, {all_good}), (hard_paths, {all_good, exceptional})):
        assert {word for word, ((s, _), _) in paths.items() if s.lo == cap.lo} == capped
    (terminal, _), branch_prob = easy_paths[exceptional]
    assert Decimal("3649.59") < terminal.lo <= terminal.hi < Decimal("3649.60")
    first_lapse_prob = one-recall(cap, one, False)
    next_good_prob = recall(practice(easy_cap, 1, False)[0], I(10000), False)
    hold_prob = first_lapse_prob*next_good_prob*branch_prob

    def fresh_reward(strength):
        c = I(9)*strength
        return c*(one+one/c).ln()

    gain_loss = hold_prob*(fresh_reward(cap)-fresh_reward(terminal))
    assert hold_prob.lo > Decimal("9.74e-8")
    assert Decimal("1.65e-16") < gain_loss.lo <= gain_loss.hi < Decimal("1.66e-16")
    print("C2 four-test cap probability advantage for the weaker start >", (hard_mass-easy_mass).lo,
          "and easier-cap replay gain loss >", gain_loss.lo)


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


def verify_game_prefix_frames():
    """Pay an unlocked two-day frame with the fixed-D game potentials."""
    fresh = node_ceiling(1, True)
    def frame_integral(s):
        return I(4)/(one+(one+I(38)/(I(81)*s)).power(I("0.5")))

    min_deficit_margin = Decimal("Infinity")
    min_time_margin = Decimal("Infinity")
    max_overshoot = I(0)
    left = Decimal("0.05")
    while left < cap.lo:
        right = min(cap.lo, left*Decimal("1.005"))
        a, b = I(left), I(right)
        p = recall(a, one, True)
        q = one-recall(b, one, True)
        odds = p/(one-p)
        good_increment = I(6)*growth*b.power(I("-0.1367"))*((I("1.0461")*q).exp()-one)
        again = I("2.1072")*I(5).power(I("-0.0793"))*((one+a).power(I("0.3246"))-one)
        again_ratio = one.minimum(again*(I("1.587")*q).exp()/b)
        log_good = (one+good_increment).ln()
        log_again = again_ratio.ln()
        drop = share_strength_drop(odds, log_good, log_again, share_cell_distances(a, b))
        cost = I(2)*fresh-frame_integral(a)
        min_deficit_margin = min(min_deficit_margin, (drop-cost/q).lo)
        good_time = I("1.1")*a*good_increment + I(50)*log_good
        again_time = I("1.1")*b*(again_ratio-one) + I(50)*log_again
        min_time_margin = min(min_time_margin, (odds*good_time+again_time-I("1.05")/q).lo)
        increment_upper = I(6)*growth*b.power(I("0.8633"))*((I("1.0461")*(one-p)).exp()-one)
        if (b+increment_upper).hi >= cap.lo:
            max_overshoot = max_overshoot.maximum(increment_upper)
        left = right

    assert min_deficit_margin > Decimal("0.3149") and min_time_margin > Decimal("132.97")
    assert max_overshoot.hi < Decimal("1.248")
    log_clip = (one+max_overshoot/cap).ln()
    top_slope = share_slope + sum((weight for _, weight in high_knots), I(0))
    assert (top_slope*log_clip).hi < share_bonus.lo
    assert (I("1.1")*max_overshoot+I(50)*log_clip).hi < 3
    after_lapse = I("2.1072")*I(5).power(I("-0.0793"))*((one+cap).power(I("0.3246"))-one)
    capped_cost = I(2)*fresh-frame_integral(cap)+(one-recall(cap, one, True))*share_upper(after_lapse, I(0))
    print("game prefix subcap scaled margins >", min_deficit_margin, min_time_margin,
          "clipping increment <=", max_overshoot.hi)
    return capped_cost


def verify_prefix_table(game, capped_cost):
    model = "game" if game else "C2"
    price = I("0.000066836" if game else "0.000064921")
    worst_offset = I(0) if game else I(10)-I("5.1618")
    floor = I("0.05")
    floor_cost = share_upper(floor, worst_offset)
    lesson_cost = share_upper(I("3.7145"), I(0))
    time_potential = I("1.1")*(cap-floor)+I(50)*(cap/floor).ln()+I(3)+I(8)*worst_offset
    mean_frames = time_potential/I("1.05")
    assert capped_cost.hi < price.lo
    assert floor_cost.hi < Decimal("9.775" if game else "10.476")
    assert lesson_cost.hi < Decimal("1.763") and mean_frames.hi < (4360 if game else 4397)
    print(model, "prefix capped-frame cost <=", capped_cost.hi, "mean frames <=", mean_frames.hi,
          "initial potentials (floor, lesson) <=", floor_cost.hi, lesson_cost.hi)

    # Direct predecessors in the question's listing order. Derive all closures,
    # depths, greedy chain ends and prefix locking weights from those edges.
    courses = [
        ("S1", Decimal("8.5"), [()], ("1.11109", "3.160", "2.844"), ("1.11109", "3.168", "2.852")),
        ("H1", Decimal(15), [(), (0,), (), (2,), (2, 0), (2,), (5, 0)],
         ("31.10921", "287.017", "9.227"), ("31.10911", "287.429", "9.240")),
        ("H2", Decimal(18), [()]+[(i,) for i in range(19)],
         ("233.28480", "1254.280", "5.377"), ("233.28210", "1267.247", "5.433")),
    ]
    rho = I("0.9")
    for name, budget, parents, c2_row, game_row in courses:
        closures, depths, ends = [], [], []
        for i, pred in enumerate(parents):
            closure = {i}.union(*(closures[j] for j in pred))
            closures.append(closure)
            depths.append(1+max((depths[j] for j in pred), default=0))
            for chain, end in enumerate(ends):
                if end in closure:
                    ends[chain] = i
                    break
            else:
                ends.append(i)
        assert sum(3+len(closures[i]) for i in ends) <= 2*budget
        assert max(16+len(closure) for closure in closures) <= 2*budget
        n = len(parents)
        ceilings = [node_ceiling(len(closure), game) for closure in closures]
        depth_bound = sum((g*I(d) for g, d in zip(ceilings, depths)), I(0))/rho
        slots = int(budget//Decimal("8.5"))
        lesson_bound = min(ceilings, key=lambda g: g.lo)*I(n*(n+1))/(I(2*slots)*rho)
        lower = depth_bound.maximum(lesson_bound)
        is_chain = len(ends) == 1
        acquisition = I(n)/rho if is_chain else I(2*n)/rho+one
        initial = I("1.763" if is_chain else "10.476")
        upper = I(n)*acquisition
        for i in range(n):
            multiplicity = sum(i in closure for closure in closures)
            upper += I(multiplicity)*(initial+price*I((i+1)*4397))
        ratio = upper/lower
        assert ratio.hi <= 10
        expected = game_row if game else c2_row
        row = (lower.lo.quantize(Decimal("0.00001"), rounding=ROUND_FLOOR),
               upper.hi.quantize(Decimal("0.001"), rounding=ROUND_CEILING),
               ratio.hi.quantize(Decimal("0.001"), rounding=ROUND_CEILING))
        assert row == tuple(map(Decimal, expected)), (model, name, row, expected)
        print(f"{model} prefix {name}: L >= {row[0]}, U <= {row[1]}, U/L <= {row[2]}")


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
    verify_l2_rotation()
    verify_first_cap_probability()
    verify_anchor_trial()
    verify_review_order()
    alternating, sharing = verify_reserved_root()
    verify_lapse_reversal_cost()
    verify_lapse_strength_price()
    verify_strength_sensitivity()
    verify_two_root_bias_range()
    verify_omission_forecast()
    verify_bank_comparison()
    omission_price = verify_omission_price(alternating, sharing)
    verify_hold_comparison()
    verify_difficulty_preparation()
    verify_clamp_calendars(sharing, omission_price)
    verify_isolated_cap_omissions(sharing)
    verify_recent_caps()
    verify_two_cooled_caps()
    verify_reachable_lapse_reversal()
    verify_quit_witness()
    verify_game_exponent()
    verify_prefix_table(False, sharing)
    verify_prefix_table(True, verify_game_prefix_frames())
    for game_curve in (False, True):
        verify_hold(game_curve)
        certify(game_curve)
