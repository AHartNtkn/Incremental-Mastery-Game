#!/usr/bin/env python3
"""Write the game's constants (docs/audit-workflow-tools.md T8; CLAUDE.md rule 12).

    python3 procedure/pipeline.py run game constants      # the only way to run it (note 66)

Reads game/constants.inputs.json (chosen inputs: sourced values and labelled stopgaps) and the
research certificates' transcripts (docs/theory/certificates/runs/, written by the research
pipeline), computes every value a rule determines, and writes game/src/core/constants.generated.ts.
Core modules import their constants from that file and type none themselves.

Three kinds of constant, each marked in the generated file:

  sourced      fixed by a governing document or by the model the scheduler plans over;
  derived      computed here by the function that implements its rule (below), from sourced values
               and certificate transcripts; provisional when any of its inputs is;
  provisional  a stopgap no result derives, listed with the game/README.md 'Choices made here' item
               it comes from (the coordinator's brief: delta and the like stay labelled).

It refuses, writing nothing, when an input's source does not resolve to a file or a decisions.md
heading, when a provisional value names no README choice that exists, when a bound a derivation
uses does not hold, or when the research script a value depends on has no transcript. A refusal is fixed in the inputs or the research, never by editing the output.
"""
import ast, json, math, pathlib, re, sys
from decimal import Decimal, getcontext
from fractions import Fraction

ROOT = pathlib.Path(__file__).resolve().parents[2]

GAME = ROOT / "game"
INPUTS = GAME / "constants.inputs.json"
OUT = GAME / "src" / "core" / "constants.generated.ts"
README = GAME / "README.md"


class Refuse(Exception):
    pass


# ---------------------------------------------------------------- inputs

def number(v):
    if isinstance(v, list):
        return [number(x) for x in v]
    if isinstance(v, bool) or not isinstance(v, (int, float, str)):
        raise Refuse(f"{v!r}: a value is a number, an exact rational string or a list of numbers")
    return Fraction(str(v))


def exact(node):
    """An exact rational (or list) from a literal arithmetic expression: numbers, + - * / **, unary minus.
    Anything else is refused, so reading a source never runs its code."""
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)) and not isinstance(node.value, bool):
        return Fraction(str(node.value))
    if isinstance(node, ast.List):
        return [exact(e) for e in node.elts]
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.UAdd)):
        v = exact(node.operand)
        return -v if isinstance(node.op, ast.USub) else v
    if isinstance(node, ast.BinOp):
        a, b = exact(node.left), exact(node.right)
        ops = {ast.Add: lambda: a + b, ast.Sub: lambda: a - b, ast.Mult: lambda: a * b, ast.Div: lambda: a / b,
               ast.Pow: lambda: a ** b}
        if type(node.op) in ops:
            return ops[type(node.op)]()
    raise Refuse(f"not a literal arithmetic expression: {ast.unparse(node)}")


def read_module_value(path, name):
    """The value bound to `name` at module level in a Python source (plain or tuple assignment)."""
    tree = ast.parse((ROOT / path).read_text())
    for node in tree.body:
        if not isinstance(node, ast.Assign) or len(node.targets) != 1:
            continue
        t, v = node.targets[0], node.value
        if isinstance(t, ast.Name) and t.id == name:
            return exact(v)
        if isinstance(t, ast.Tuple) and isinstance(v, ast.Tuple):
            for ti, vi in zip(t.elts, v.elts):
                if isinstance(ti, ast.Name) and ti.id == name:
                    return exact(vi)
    raise Refuse(f"{path} binds no module-level {name}")


def source_resolves(source):
    """A source is a '## ' heading of docs/decisions.md or a file in the repository (optionally path#anchor)."""
    if not source:
        return False
    if source in {m.strip() for m in re.findall(r"^##\s+(.+)$", (ROOT / "docs" / "decisions.md").read_text(), re.M)}:
        return True
    return (ROOT / source.split("#")[0]).is_file()


def readme_choices():
    text = README.read_text()
    sec = text.split("## Choices made here", 1)
    if len(sec) < 2:
        raise Refuse("game/README.md has no 'Choices made here' section")
    body = sec[1].split("\n## ", 1)[0]
    return {int(m) for m in re.findall(r"^(\d+)\. \*\*", body, re.M)}


def load_inputs():
    spec = json.loads(INPUTS.read_text())
    choices = readme_choices()
    vals, kind, meta = {}, {}, {}
    for k in ("sourced", "provisional"):
        for e in spec.get(k, []):
            name = e["name"]
            if name in vals:
                raise Refuse(f"{name}: declared twice")
            if not source_resolves(e.get("source", "")):
                raise Refuse(f"{name}: source '{e.get('source')}' is neither a file in the repository nor a "
                             f"'## ' heading of docs/decisions.md")
            if not e.get("why"):
                raise Refuse(f"{name}: say why the value is what it is")
            if k == "provisional":
                if e.get("readme_choice") not in choices:
                    raise Refuse(f"{name}: a provisional value names the game/README.md 'Choices made here' item it "
                                 f"comes from; {e.get('readme_choice')!r} is not one of {sorted(choices)}")
            elif "readme_choice" in e:
                raise Refuse(f"{name}: a sourced value is not a README choice; move it to 'provisional'")
            if "read" in e:
                if "value" in e:
                    raise Refuse(f"{name}: a value read from its source is not also copied here")
                if not e["source"].endswith(".py"):
                    raise Refuse(f"{name}: 'read' takes a Python source file, not {e['source']}")
                value = read_module_value(e["source"], e["read"])
            else:
                value = number(e["value"])
            vals[name], kind[name], meta[name] = value, k, e
    return vals, kind, meta


# ---------------------------------------------------------------- derivations (one function per rule)

def fsrs_target(fact, decay):
    """memory.ts: R(S, S) = (1 + FACT)^DECAY, the recall at an interval equal to the stability.
    Exact when (1 + FACT)^DECAY is rational (19/81, -1/2 gives 9/10)."""
    base = 1 + fact
    if decay.denominator == 1:
        return base ** decay.numerator
    if decay.denominator != 2:
        raise Refuse(f"DECAY {decay}: only integer and half-integer exponents give an exact target")
    n, d = math.isqrt(base.numerator), math.isqrt(base.denominator)
    if n * n != base.numerator or d * d != base.denominator:
        raise Refuse(f"1 + FACT = {base} is not a rational square; the target is not exact")
    return Fraction(n, d) ** decay.numerator


def fsrs_initial_stability(w):
    """FSRS-4.5: the stability after a first 'Good' is w[2] (memory.ts S0)."""
    return w[2]


def recall_window(max_guess, fact, decay, s):
    """Days after a problem's exposure at stability s until the model's recall of it is max_guess:
    R(s, t) = (1 + fact t / s)^decay <= max_guess exactly when t >= (max_guess^(1/decay) - 1) s / fact."""
    return (float(max_guess) ** (1 / float(decay)) - 1) * float(s) / float(fact)


def posings_within_recall(w, diff, cap, hard, target, lesson, max_guess, fact, decay):
    """Theory/129 §3 (locked "A skill's problems": "no problem comes back while the player could still remember
    it"): the distinct problems a skill needs so that, for every player who never fails, no problem's first
    repeat comes while its recall exceeds max_guess. A problem solved at its first posing has stability at most
    w[3] (Easy), so its recall stays above max_guess for recall_window(w[3]) days. The densest never-failing
    schedule is the lesson's posings on day 0, then the all-Hard path (first stability w[1], each success at the
    Hard factor, each review at the target recall, where the interval equals the stability, memory.ts sSuccess).
    With N problems in rotation a problem's next posing is at least N posings later, so N is the number of
    posings that schedule makes in that window."""
    window = recall_window(max_guess, fact, decay, w[3])
    s, t, n = float(w[1]), 0.0, int(lesson)
    inc = math.exp(float(w[8])) * (11 - float(diff)) * (math.exp(float(w[10]) * (1 - float(target))) - 1) * float(hard)
    while t + s < window:
        t += s
        n += 1
        s = min(float(cap), s * (1 + inc * s ** (-float(w[9]))))
    return n


def release_threshold(ratio):
    """Note 42 Q1: release when the first spaced use succeeds with probability p* = C_P / (C_P + C_F)."""
    cp, cf = ratio
    return cp / (cp + cf)


def max_scored(agreeing):
    """Note 42 Q2: a items must agree; a split takes more until one side has a, so at most 2a - 1."""
    return 2 * agreeing - 1


def lesson_wrong_answers(questions, agreeing):
    """Math Academy's window (decision 2026-12-01 "A lesson ends at its third wrong answer, from Math Academy's
    question window"): the lesson fails once it can no longer show mastery within `questions` answers. An answer
    is a fresh problem answered once, as Math Academy counts it (theory/127). After w wrong practice instances
    the earliest pass is w wrong, one right, then `agreeing` scored items: w + 1 + agreeing answers. That fits
    the window while w <= questions - 1 - agreeing, so the practice ends, failed, at its
    (questions - agreeing)-th wrong instance."""
    w = questions - agreeing
    if w < 1:
        raise Refuse(f"a window of {questions} questions leaves no try for a lesson that needs {agreeing} agreeing scored items")
    return w


def dec(f):
    return Decimal(f.numerator) / Decimal(f.denominator)


def hold_block(w, fact, diff, cap, floor, growth_lower, cap_power_lower):
    """Note 49's day-log bound for the implemented curve. Each success at age one below t multiplies S
    by at least 1 + x(t), x(t) = k FACT / (2 (t + FACT)) with k = growth_lower (11 - D) cap_power_lower,
    using e^w8 > growth_lower, C^-w9 > cap_power_lower, w10 >= 1, e^z - 1 >= z and
    1 - R >= (1 - R^2) / 2. Doubling stages from the floor to C, each of ceil(1 / x(t)) successes,
    t = min(2 s, C). Returns (sum of stage lengths, success bits b with prod (1/R)^2 < 2^(2b))."""
    getcontext().prec = 60
    if not dec(w[8]).exp() > dec(growth_lower):
        raise Refuse(f"HOLD_GROWTH_LOWER {growth_lower} is not below e^{w[8]}")
    if not (dec(cap).ln() * -dec(w[9])).exp() > dec(cap_power_lower):
        raise Refuse(f"HOLD_CAP_POWER_LOWER {cap_power_lower} is not below {cap}^-{w[9]}")
    if w[10] < 1:
        raise Refuse(f"w10 = {w[10]} < 1: the bound drops w10 and needs it at least 1")
    k = growth_lower * (11 - diff) * cap_power_lower
    left, block, reciprocal, stages = floor, 0, Fraction(1), []
    while left < cap:
        right = min(2 * left, cap)
        count = math.ceil(2 * (right + fact) / (k * fact))
        reciprocal *= (1 + fact / left) ** count    # (1 / R(left, 1))^2, the stage's worst success
        block += count
        stages.append((right, count))
        left = right
    bits = 0
    while reciprocal >= Fraction(4) ** bits:
        bits += 1
    return block, bits, stages


def matches_certificate(cert, floor, cap, block, bits, stages):
    """Refuse unless the game claims exactly what the certificate certified: same floor and cap, the
    same length for every stage, the same block, and success bits b with 2b equal to its exponent."""
    if cert["floor"] != floor or cert["cap"] != cap:
        raise Refuse(f"HOLD_BASE_FLOOR {floor} and S_MAX {cap} differ from the certificate's floor {cert['floor']} "
                     f"and cap {cert['cap']}: no certificate covers these day-log values")
    for right, n in stages:
        if cert["count"](right) != n:
            raise Refuse(f"the stage ending at {right} has {n} successes here and {cert['count'](right)} in the certificate")
    if block != cert["block"] or 2 * bits != cert["exponent"]:
        raise Refuse(f"derived {block} reviews and {bits} success bits; the certificate certifies {cert['block']} "
                     f"and a product below 2^{cert['exponent']}")


CERT_SCRIPT = "docs/theory/certificates/49-course-bounds.py"


def certified_day_log(source):
    """What 49-course-bounds.py's verify_game_exponent certifies, read from its source (not run here):
    the floor, the cap, the stage-length rule, the block length and the exponent e of the claim
    product < 2^e. The research stage being current means that source ran and its assertion held."""
    tree = ast.parse(source)
    f = next((n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "verify_game_exponent"), None)
    if f is None:
        raise Refuse(f"{CERT_SCRIPT} has no verify_game_exponent: the day-log values have no certificate")
    try:
        start = next(n.value for n in f.body if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "left")
        if not (isinstance(start, ast.Call) and getattr(start.func, "id", "") == "Fraction" and len(start.args) == 2):
            raise TypeError("the floor is not Fraction(p, q)")
        floor = exact(start.args[0]) / exact(start.args[1])
        loop = next(n for n in f.body if isinstance(n, ast.While))
        cap = exact(loop.test.comparators[0])
        count_expr = next(n.value for n in loop.body if isinstance(n, ast.Assign) and n.targets[0].id == "count")
        claim = next(n for n in f.body if isinstance(n, ast.Assert)).test.values
        block = exact(claim[0].comparators[0])
        bound = claim[1].comparators[0]
        exponent = exact(bound.right) if exact(bound.left) == 2 else None
    except (StopIteration, AttributeError, IndexError, TypeError) as e:
        raise Refuse(f"{CERT_SCRIPT}: verify_game_exponent no longer has the shape this reader knows ({e!r})")
    if exponent is None:
        raise Refuse(f"{CERT_SCRIPT}: the product bound is not a power of two")
    if not (isinstance(count_expr, ast.Call) and getattr(count_expr.func, "id", "") == "ceil"):
        raise Refuse(f"{CERT_SCRIPT}: the stage length is not ceil(...)")
    inner = count_expr.args[0]

    def count(right):  # the certificate's own stage-length rule, evaluated exactly
        expr = ast.fix_missing_locations(_substitute(inner, "right", right))
        return math.ceil(exact(expr))
    return {"floor": floor, "cap": cap, "count": count, "block": int(block), "exponent": int(exponent)}


def _substitute(node, name, value):
    """A copy of the expression with `name` replaced by the exact rational `value`."""
    import copy

    class Sub(ast.NodeTransformer):
        def visit_Name(self, n):
            if n.id == name:
                return ast.BinOp(ast.Constant(value.numerator), ast.Div(), ast.Constant(value.denominator))
            return n
    return Sub().visit(copy.deepcopy(node))


def rotate_certificate(transcript, bound):
    """Note 49's rotation bound, game curve: the per-incidence gain loss for review intervals
    j = 2 .. P is at most `bound`. The certificate prints the certified upper values for
    j = 2, 3, ... on the line starting 'game ['. Returns P, the longest interval it covers."""
    lines = [l for l in transcript.splitlines() if l.startswith("game [")]
    if len(lines) != 1:
        raise Refuse("the 49-course-bounds transcript has no single 'game [...]' line (note 49 rotation bound)")
    values = [Decimal(v) for v in json.loads(lines[0][5:].replace("'", '"'))]
    if not values or max(values) >= dec(bound):
        raise Refuse(f"ROTATE_INCIDENCE_BOUND {bound} is not above the certified values {values}")
    if bound.numerator != 1:
        raise Refuse(f"ROTATE_INCIDENCE_BOUND {bound}: the course schedule scales by 1/bound, an integer")
    return 1 + len(values)


PREFIX_LINE = re.compile(r"^game prefix capped-frame cost <= (\S+) mean frames <= (\S+) "
                         r"initial potentials \(floor, lesson\) <= (\S+) (\S+)$", re.M)


def prefix_bounds(transcript):
    """Note 49 Q1 (decision 'Problem 49 answered'): the game curve's prefix-continuation bounds, as the
    certificate's verify_prefix_table prints them after asserting them: the price per capped frame, the
    mean number of frames, and the initial potentials from the floor and from a lesson. All are upper
    bounds (outward-rounded interval ends)."""
    found = PREFIX_LINE.findall(transcript)
    if len(found) != 1:
        raise Refuse("the 49-course-bounds transcript has no single 'game prefix capped-frame cost' line (note 49 Q1)")
    vals = [Fraction(Decimal(x)) for x in found[0]]
    if not all(x > 0 for x in vals):
        raise Refuse(f"note 49 Q1 prefix bounds must be positive: {found[0]}")
    return dict(zip(["PREFIX_FRAME_COST", "PREFIX_MEAN_FRAMES", "PREFIX_V_FLOOR", "PREFIX_V_LESSON"], vals))


# Upper bounds are written as the smallest double at or above the certified value, so the game never
# uses a number below what the certificate allows.
UPPER = set()


def certificate(stage):
    """A research script's transcript, as its last run wrote it (docs/theory/certificates/pipeline.json)."""
    base = ROOT / "docs" / "theory" / "certificates"
    spec = json.loads((base / "pipeline.json").read_text())
    st = next((s for s in spec["stages"] if s["id"] == stage), None)
    if st is None:
        raise Refuse(f"the research pipeline declares no stage {stage}")
    out = base / st["stdout"]
    if not out.is_file():
        raise Refuse(f"{out} is missing: run `python3 procedure/pipeline.py run research {stage}` first")
    return out.read_text()


def derive(v, kind):
    """name -> (value, rule, inputs). Every derived constant is listed here and nowhere else."""
    out = {}
    def put(name, value, rule, uses):
        out[name] = (value, rule, uses)
    put("TARGET", fsrs_target(v["FACT"], v["DECAY"]), "R(S, S) = (1 + FACT)^DECAY: the interval at this target equals the stability", ["FACT", "DECAY"])
    put("S0", fsrs_initial_stability(v["W"]), "FSRS-4.5 first-Good stability w[2]", ["W"])
    put("S0_HARD", v["W"][1], "FSRS-4.5 first-Hard stability w[1]", ["W"])
    put("S0_EASY", v["W"][3], "FSRS-4.5 first-Easy stability w[3]", ["W"])
    put("P_STAR", release_threshold(v["LESSON_COST_RATIO"]), "note 42 Q1: p* = C_P / (C_P + C_F)", ["LESSON_COST_RATIO"])
    put("MAX_SCORED", Fraction(max_scored(int(v["LESSON_AGREEING_SCORED"]))), "note 42 Q2: at most 2a - 1 scored items", ["LESSON_AGREEING_SCORED"])
    put("LESSON_WRONG_ANSWERS", Fraction(lesson_wrong_answers(int(v["MA_KP_QUESTIONS"]), int(v["LESSON_AGREEING_SCORED"]))),
        "Math Academy's window: the practice ends, failed, at the first wrong instance (a fresh problem answered once, theory/127) after which no pass fits in MA_KP_QUESTIONS answers (MA_KP_QUESTIONS - a)",
        ["MA_KP_QUESTIONS", "LESSON_AGREEING_SCORED"])
    target = fsrs_target(v["FACT"], v["DECAY"])
    lesson = 1 + lesson_wrong_answers(int(v["MA_KP_QUESTIONS"]), int(v["LESSON_AGREEING_SCORED"])) + max_scored(int(v["LESSON_AGREEING_SCORED"]))
    put("POOL_PROBLEMS", Fraction(posings_within_recall(v["W"], v["DIFF"], v["S_MAX"], v["FSRS_HARD_PENALTY"], target, lesson,
                                                        v["MAX_GUESS"], v["FACT"], v["DECAY"])),
        "theory/129 §3: the posings of the densest never-failing schedule (the longest lesson on day 0, then the all-Hard path at TARGET) within the days a problem solved Easy stays above MAX_GUESS recall",
        ["W", "DIFF", "S_MAX", "FSRS_HARD_PENALTY", "FACT", "DECAY", "MA_KP_QUESTIONS", "LESSON_AGREEING_SCORED", "MAX_GUESS"])
    block, bits, stages = hold_block(v["W"], v["FACT"], v["DIFF"], v["S_MAX"], v["HOLD_BASE_FLOOR"],
                                     v["HOLD_GROWTH_LOWER"], v["HOLD_CAP_POWER_LOWER"])
    hold_uses = ["W", "FACT", "DIFF", "S_MAX", "HOLD_BASE_FLOOR", "HOLD_GROWTH_LOWER", "HOLD_CAP_POWER_LOWER"]
    certificate("49-course-bounds")  # current: the source below ran and its assertion held
    matches_certificate(certified_day_log((ROOT / CERT_SCRIPT).read_text()),
                        v["HOLD_BASE_FLOOR"], v["S_MAX"], block, bits, stages)
    put("HOLD_BASE_REVIEWS", Fraction(block), "note 49 day-log bound: the doubling stages' lengths from the floor to C", hold_uses)
    put("HOLD_BASE_SUCCESS_BITS", Fraction(bits), "note 49 day-log bound: one unit's block succeeds with probability at least 2^-bits", hold_uses)
    period = rotate_certificate(certificate("49-course-bounds"), v["ROTATE_INCIDENCE_BOUND"])
    put("ROTATE_CERTIFIED_PERIOD", Fraction(period), "note 49 rotation bound: the longest review interval the certificate covers (docs/theory/certificates/runs/49-course-bounds.out)", ["ROTATE_INCIDENCE_BOUND"])
    put("ROTATE_INCIDENCE_SCALE", 1 / v["ROTATE_INCIDENCE_BOUND"], "note 49 rotation bound: 1 / the per-incidence bound", ["ROTATE_INCIDENCE_BOUND"])
    rules = {"PREFIX_FRAME_COST": "price per capped frame (node-days), upper bound",
             "PREFIX_MEAN_FRAMES": "mean number of frames, upper bound",
             "PREFIX_V_FLOOR": "initial potential from the floor, upper bound",
             "PREFIX_V_LESSON": "initial potential from a lesson, upper bound"}
    for name, val in prefix_bounds(certificate("49-course-bounds")).items():
        UPPER.add(name)
        put(name, val, f"note 49 Q1 prefix continuation, game curve: {rules[name]}, asserted and printed by "
                       f"verify_prefix_table (docs/theory/certificates/runs/49-course-bounds.out)", [])
    return out


# ---------------------------------------------------------------- writing

def ts(x):
    if isinstance(x, Decimal):  # an irrational derived value: the nearest double
        return repr(float(x))
    if isinstance(x, list):
        return "[" + ", ".join(ts(y) for y in x) + "]"
    if x.denominator == 1:
        return str(x.numerator)
    d = x.denominator
    while d % 2 == 0: d //= 2
    while d % 5 == 0: d //= 5
    if d == 1:  # a terminating decimal: write it exactly
        s = format(dec(x), "f").rstrip("0")
        return s
    return f"{x.numerator} / {x.denominator}"


def ts_upper(x):
    """The smallest double >= x, written so JavaScript reads back that double."""
    f = float(x)
    if Fraction(f) < x:
        f = math.nextafter(f, math.inf)
    return repr(f)


def render(v, kind, meta, derived):
    entries = []  # (name, value, kind, comment)
    for name, val in v.items():
        e = meta[name]
        c = f"{e['why']} Source: {e['source']}."
        if kind[name] == "provisional":
            c = f"PROVISIONAL (game/README.md choice {e['readme_choice']}). " + c
        entries.append((name, val, kind[name], c))
    for name, (val, rule, uses) in derived.items():
        prov = sorted(u for u in uses if kind.get(u) == "provisional")
        k = "provisional" if prov else "derived"
        c = f"{rule}. From {', '.join(uses)}." if uses else f"{rule}."
        if prov:
            c = f"PROVISIONAL (derived from provisional {', '.join(prov)}). " + c
        entries.append((name, val, k, c))
    lines = [
        "// GENERATED by `python3 procedure/pipeline.py run game constants` (game/tools/constants.py) from",
        "// game/constants.inputs.json and the research certificates. Do not edit: change the inputs and rerun.",
        "// sourced: fixed by a governing document. derived: computed by the rule named. PROVISIONAL: a stopgap",
        "// (game/README.md 'Choices made here'), or computed from one.",
        "",
    ]
    groups = {}
    for name, val, k, c in entries:
        if "." in name:
            g, f = name.split(".", 1)
            groups.setdefault(g, []).append((f, val, k, c))
            continue
        lines += [f"/** {k}: {c} */", f"export const {name} = {ts_upper(val) if name in UPPER else ts(val)};", ""]
    for g, fields in groups.items():
        lines.append(f"export const {g} = {{")
        for f, val, k, c in sorted(fields):
            lines += [f"  /** {k}: {c} */", f"  {f}: {ts(val)},"]
        lines += ["} as const;", ""]
    prov = sorted(n for n, _, k, _ in entries if k == "provisional")
    lines += ["/** Every constant marked provisional above. */",
              "export const PROVISIONAL = " + json.dumps(prov) + " as const;", ""]
    return "\n".join(lines)


def main():
    try:
        v, kind, meta = load_inputs()
        derived = derive(v, kind)
        clash = set(derived) & set(v)
        if clash:
            raise Refuse(f"{sorted(clash)}: a derived value cannot also be written as an input")
    except Refuse as e:
        sys.exit(f"game/constants: refused, nothing written: {e}")
    OUT.write_text(render(v, kind, meta, derived))
    print(f"game/constants: wrote {OUT.relative_to(ROOT)} ({len(v)} inputs, {len(derived)} derived)")


if __name__ == "__main__":
    main()
