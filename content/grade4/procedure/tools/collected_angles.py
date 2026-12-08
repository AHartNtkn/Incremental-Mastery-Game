"""Grade 4's collected forms on angles, turns and clock hands."""
from teacher import Ref, ans, multiply, quotient, divide, add_many, sub_any, missing_part_of, of_parts, compare, P
from collected import form, says, amount, items, add_amounts, sub_amounts, compare_amounts, times_amount, fsay
from collected_measure import as_amount


def full_turn(t):
    return t.step("ang.full_turn", [t.g("turn")], "a full turn is 360°")


def kind_of(t, d):
    return t.step("ang.kind", [d], f"{d.value}°: {P._kind_exact(d.value)}")


# ---------------------------------------------------------------- measures from parts
@form("angle_missing_part", "angle_missing_part")
def _angle_missing_part(t):
    w, n = t.g("whole"), t.g("n")
    known = items(t, "known")
    rest = w if not known else missing_part_of(t, w, known, "the known parts", missing=True) if len(known) > 1 else \
        sub_any(t, w, known[0], "the whole angle", "the known part")
    return ans(t, [rest if n.value == 1 else quotient(t, rest, n, "what the equal parts make together")])


@form("angle_whole_from_parts", "angle_sum_parts")
def _angle_whole_from_parts(t):
    return ans(t, [add_many(t, items(t, "parts"), "the parts")])


@form("angle_classify_parts", "angle_kind_parts")
def _angle_classify_parts(t):
    return ans(t, [kind_of(t, add_many(t, items(t, "parts"), "the parts"))])


@form("angle_classify", "angle_kind_d")
def _angle_classify(t):
    return ans(t, [kind_of(t, t.g("d"))])


@form("angle_units", "angle_units")
def _angle_units(t):
    return ans(t, [multiply(t, t.g("k"), t.g("u"), "the angles", "each one's measure")])


@form("angles_fill_turn", "angles_fill_turn", says(turn="circle"))
def _angles_fill_turn(t):
    full = full_turn(t)
    d = t.g("d")
    if full.value % d.value:
        q, r = divide(t, full, d, "the full turn")
        return ans(t, [q])
    return ans(t, [quotient(t, full, d, "the full turn")])


@form("angle_turn_fraction", "turn_fraction", says(turn="circle"))
def _angle_turn_fraction(t):
    full = full_turn(t)
    d = t.g("d")
    return ans(t, [of_parts(t, d, full, f"{d.value} of the 360 one-degree turns: {d.value}/360 of a turn")])


@form("turn_fraction_angle", "turn_degrees_f", says(lambda g: {"f": amount(g["f"])}, turn="circle"))
def _turn_fraction_angle(t):
    full, f = full_turn(t), t.g("f")
    one = quotient(t, full, f[1], "the full turn")
    return ans(t, [one if f.value[0] == 1 else multiply(t, f[0], one, "the parts", "each part's degrees")])


@form("crossing_lines_angles", "crossing_angles", says(straight="straight"))
def _crossing_lines_angles(t):
    s = t.step("ang.straight_is", [t.g("straight")], "the angles on one side of a line make a straight angle, 180°")
    nxt = sub_any(t, s, t.g("d"), "the straight angle", "the angle given")
    opp = sub_any(t, s, nxt, "the straight angle", "the angle next to it")
    return ans(t, [nxt, opp, nxt], "the other three angles, going round")


@form("angles_on_ray", "angles_on_ray")
def _angles_on_ray(t):
    return ans(t, [t.step("ang.sides_of_ray", [t.g("d")], f"a {t.givens['d']}° angle can open on either side of the ray: 2")])


# ---------------------------------------------------------------- drawn angles and protractors
@form("protractor_read", "protractor_read")
def _protractor_read(t):
    r = t.g("rays")
    v = t.givens["rays"]
    if isinstance(v[0], int):
        a, b = r[0], r[1]
    else:
        # the scale on which one ray reads 0, if there is one; otherwise the first scale
        s = next((k for k in (0, 1) if v[0][k] == 0 or v[1][k] == 0), 0)
        a, b = (r[0][s], r[1][s]) if v[0][s] <= v[1][s] else (r[1][s], r[0][s])
    if a.value == 0:
        return ans(t, [t.step("ang.read_scale", [a, b], f"one ray is at 0: read the other on that scale, {b.value}°")])
    lo, hi = (a, b) if a.value < b.value else (b, a)
    return ans(t, [sub_any(t, hi, lo, "the larger reading", "the smaller reading")])


@form("angle_measure_drawn", "angle_measure_drawn", lambda g: {"angle": dict(g)})
def _angle_measure_drawn(t):
    return ans(t, [t.step("ang.read_protractor", [t.g("angle")], "lay the protractor on the angle and read it")])


@form("angle_classify_drawn", "angle_kind_drawn")
def _angle_classify_drawn(t):
    return ans(t, [t.step("ang.kind_seen", [t.g("angle")], "compare the angle with a square corner")])


@form("draw_angle", "draw_angle")
def _draw_angle(t):
    return ans(t, [t.step("draw.angle", [t.g("d")], f"from the endpoint, draw a ray at {t.givens['d']}° on the protractor")])


@form("draw_angle_between", "draw_angle_between")
def _draw_angle_between(t):
    s = add_many(t, [t.g("lo"), t.g("hi")], "the two measures")
    q, r = divide(t, s, Ref("place:2", 2), "their sum")
    return ans(t, [t.step("draw.angle", [q], f"halfway between: draw a {q.value}° angle")])


@form("is_angle", "is_angle")
def _is_angle(t):
    return ans(t, [t.step("geo.is_angle", [t.g("figure")], "an angle is two rays from one shared endpoint")])


@form("angle_of_measure_among", "angles_of_measure", lambda g: {"angles": [[k, v] for k, v in g["angles"].items()], "d": g["d"]})
def _angle_of_measure_among(t):
    keep = []
    for a in items(t, "angles"):
        if t.step("test.equal", [a[1], t.g("d")], f"angle {a.value[0]} measures {a.value[1]}°").value:
            keep.append(a[0])
    return ans(t, keep, "the angles of that measure")


@form("angles_of_kind_among", "angles_of_kind")
def _angles_of_kind_among(t):
    keep = []
    for a in items(t, "angles"):
        k = t.step("ang.kind_seen", [t.g("figure"), a], f"angle {a.value} against a square corner")
        if t.step("test.same", [k, t.g("kind")], f"it is {k.value}").value:
            keep.append(a)
    return ans(t, keep, "the angles of that kind")


@form("count_angles", "count_corners")
def _count_angles(t):
    return ans(t, [t.step("cnt.corners", [t.g("shape")], "count the corners: one angle at each")])


@form("count_angle_kind", "count_corner_kind")
def _count_angle_kind(t):
    sh = t.g("shape")
    hits = []
    for i in range(len(t.givens["shape"]["polygon"])):
        k = t.step("ang.kind_seen", [sh, Ref(f"place:{i}", i)], f"corner {i + 1} against a square corner")
        if t.step("test.same", [k, t.g("kind")], f"it is {k.value}").value:
            hits.append(k)
    return ans(t, [t.step("cnt.listed", hits, f"{len(hits)} of them") if hits else Ref("place:0", 0)])


# ---------------------------------------------------------------- clock hands
def per_minute(t):
    return quotient(t, full_turn(t), t.step("clock.minutes_in_turn", [t.g("minute_hand")], "the minute hand goes round once in 60 minutes"), "a full turn")


def per_hour(t):
    return quotient(t, full_turn(t), t.step("clock.hours_in_turn", [t.g("hour_hand")], "the hour hand goes round once in 12 hours"), "a full turn")


def minutes_between(t, a, b):
    """The minutes from time a to time b (each [hours, minutes], b later the same morning or afternoon)."""
    if a.value[0] == b.value[0]:
        return sub_any(t, b[1], a[1], "the later minutes", "the earlier minutes")
    hrs = sub_any(t, b[0], a[0], "the later hour", "the earlier hour")
    m = multiply(t, hrs, Ref("place:60", 60), "the hours", "minutes in an hour")
    m = add_many(t, [m, b[1]], "the minutes") if b.value[1] else m
    return sub_any(t, m, a[1], "the minutes", "the earlier minutes") if a.value[1] else m


@form("minute_turn", "minute_turn", says(lambda g: {**g, "amount": str(g["amount"]) if isinstance(g.get("amount"), str) else g.get("amount")} if "amount" in g else dict(g), turn="circle", minute_hand="minute_hand"))
def _minute_turn(t):
    if "amount" in t.givens:
        a = t.g("amount")
        if t.givens["unit"] == "hours":
            full = full_turn(t)
            return ans(t, [times_amount(t, full, as_amount(t, a)) if isinstance(a.value, str) else multiply(t, a, full, "the hours", "a full turn")])
        return ans(t, [multiply(t, a, per_minute(t), "the minutes", "the degrees each minute")])
    a = t.step("clock.read", [t.g("start")], "read the start time")
    b = t.step("clock.read", [t.g("end")], "read the end time")
    return ans(t, [multiply(t, minutes_between(t, a, b), per_minute(t), "the minutes", "the degrees each minute")])


@form("hour_turn", "hour_turn", says(turn="circle", hour_hand="hour_hand"))
def _hour_turn(t):
    a = t.step("clock.read", [t.g("start")], "read the start time")
    b = t.step("clock.read", [t.g("end")], "read the end time")
    hrs = sub_any(t, b[0], a[0], "the later hour", "the earlier hour")
    return ans(t, [multiply(t, hrs, per_hour(t), "the hours", "the degrees each hour")])


@form("minutes_for_minute_turn", "minutes_for_turn_d", says(turn="circle", minute_hand="minute_hand"))
def _minutes_for_minute_turn(t):
    return ans(t, [quotient(t, t.g("d"), per_minute(t), "the degrees")])


@form("minutes_for_turn", "minutes_for_turn_time", says(turn="circle", minute_hand="minute_hand"))
def _minutes_for_turn(t):
    m = quotient(t, t.g("d"), per_minute(t), "the degrees")
    a = t.step("clock.read", [t.g("start")], "read the start time")
    mins = add_many(t, [a[1], m], "the minutes") if a.value[1] else m
    return ans(t, [t.step("clock.write", [a[0], mins], f"{m.value} minutes later")])


def hands_angle(t, time):
    """The smaller angle between the hands at a time: each hand's turn from 12, their difference, and the
    rest of the full turn where that is more than half."""
    c = t.step("clock.read", [time], f"read {time.value}")
    h = c[0] if c.value[0] != 12 else Ref("place:0", 0)
    hour = multiply(t, h, per_hour(t), "the hours past 12", "the degrees each hour") if h.value else h
    if c.value[1]:
        half = of_parts(t, c[1], Ref("place:2", 2), f"the hour hand turns half a degree each minute: {c.value[1]}/2")
        hour = add_amounts(t, [hour, half]) if hour.value else half
        minute = multiply(t, c[1], per_minute(t), "the minutes", "the degrees each minute")
    else:
        minute = Ref("place:0", 0)
    r = compare_amounts(t, hour, minute)
    d = sub_amounts(t, hour, minute) if r.value == ">" else sub_amounts(t, minute, hour) if r.value == "<" else Ref("place:0", 0)
    if compare_amounts(t, d, t.step("ang.straight_is", [t.g("straight")], "half a turn is 180°")).value == ">":
        d = sub_amounts(t, full_turn(t), d)
    return d


@form("clock_angle", "clock_angle", says(turn="circle", straight="straight", minute_hand="minute_hand", hour_hand="hour_hand"))
def _clock_angle(t):
    return ans(t, [hands_angle(t, t.g("t"))])


@form("clock_angle_compare", "clock_angle_compare", says(turn="circle", straight="straight", minute_hand="minute_hand", hour_hand="hour_hand"))
def _clock_angle_compare(t):
    a, b = hands_angle(t, t.g("t1")), hands_angle(t, t.g("t2"))
    r = compare_amounts(t, a, b)
    if r.value == "=":
        raise ValueError("equal angles")
    out = ans(t, [t.g("t1") if r.value == ">" else t.g("t2")], "the time with the larger angle")
    t.steps[-1]["after"] = [r.ref]
    return out
