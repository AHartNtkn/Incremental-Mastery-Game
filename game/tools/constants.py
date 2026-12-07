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

def fsrs_fact(decay):
    """FSRS-6: R(S, t) = (1 + FACT t / S)^DECAY with FACT = 0.9^(1/DECAY) - 1, so R(S, S) = 0.9 exactly
    and the interval at the target 0.9 equals the stability. Irrational: the nearest double is written."""
    getcontext().prec = 60
    return Decimal("0.9") ** (Decimal(1) / dec(decay)) - 1


FSRS_TARGET = Fraction(9, 10)  # FSRS-6 defines FACT so that R(S, S) is exactly this


def lesson_stability(w, scored):
    """Note 146: the stability a passed lesson leaves on a new skill. Its first rating is Again (the skill is
    taught before anything is scored, so it was not recalled at its first presentation): w[0]. Each passing
    scored item is a same-day review at Good: S <- S e^(w17 (G - 3 + w18)) S^(-w19), never lowered."""
    getcontext().prec = 60
    s = dec(w[0])
    for _ in range(scored):
        s = s * max(Decimal(1), (dec(w[17]) * dec(w[18])).exp() * (s.ln() * -dec(w[19])).exp())
    return s


def mastered_stability(w, diff, s0, fact, decay):
    """The stability of a skill just mastered after its taught lesson (design.md "Philosophy: mastery learning"):
    its first review, planned when recall reaches the target (an interval equal to the stability) but no sooner
    than the next day, solved at Good: S <- S (1 + e^w8 (11 - D) S^-w9 (e^(w10 (1 - R)) - 1)), R the recall then
    (memory.ts sSuccess). Irrational: the nearest double is written."""
    getcontext().prec = 60
    s = s0 if isinstance(s0, Decimal) else dec(s0)
    t = max(s, Decimal(1))
    r = ((1 + (fact if isinstance(fact, Decimal) else dec(fact)) * t / s).ln() * dec(decay)).exp()
    grow = dec(w[8]).exp() * (11 - dec(diff)) * (s.ln() * -dec(w[9])).exp() * ((dec(w[10]) * (1 - r)).exp() - 1)
    return s * (1 + grow)


def recall_window(bound, fact, decay, s):
    """Days after a problem's exposure at stability s until the model's recall of it is bound:
    R(s, t) = (1 + fact t / s)^decay <= bound exactly when t >= (bound^(1/decay) - 1) s / fact."""
    return (float(bound) ** (1 / float(decay)) - 1) * float(s) / float(fact)


def densest_schedule(w, diff, hard, target, lesson, horizon):
    """The days of every posing a skill makes on its densest schedule for a player who never fails, up to
    `horizon` days: the longest lesson's `lesson` posings on day 0, then reviews on the all-Hard path (first
    stability w[0], a new skill's first rating Again, note 146; each success at the Hard factor, each review at
    the target recall, where the interval equals the stability, but no sooner than the next day, since reviews
    are planned by the day; memory.ts sSuccess). Any other never-failing player is posed no more often."""
    s, t, days = float(w[0]), 0.0, [0.0] * int(lesson)
    inc = math.exp(float(w[8])) * (11 - float(diff)) * (math.exp(float(w[10]) * (1 - float(target))) - 1) * float(hard)
    while t + max(s, 1.0) <= horizon:
        t += max(s, 1.0)
        days.append(t)
        s = s * (1 + inc * s ** (-float(w[9])))
    return days


def posings_within_recall(w, diff, hard, target, lesson, bound, fact, decay, horizon):
    """The problems a skill needs (locked "A skill's problems", "Memory can't stand in for skill"; theory/129 §3,
    theory/159). The standard: a problem comes back only once the memory model's recall of its answer is at most
    `bound`. Its parts, each a parameter:
      - the memory of one problem's answer is an FSRS-6 card solved once at its first posing; the most it can
        be remembered is as a first rating Easy, stability w[3], so its recall falls to `bound` after
        recall_window(bound, w[3]) days;
      - where that is longer than `horizon` days (the model's recall never falls that far within the time the
        scheduler plans over), the standard becomes: no problem comes back within `horizon` days;
      - one problem per posing ("one problem, one result"), and the problems are posed in rotation, so with N
        problems a problem's next posing is at least N posings later.
    N is the number of posings densest_schedule makes within that window: no never-failing player meets a
    problem again sooner."""
    window = min(recall_window(bound, fact, decay, w[3]), float(horizon))
    return len(densest_schedule(w, diff, hard, target, lesson, window))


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


# Upper bounds are written as the smallest double at or above the certified value, so the game never
# uses a number below what the certificate allows.
UPPER = set()


def derive(v, kind):
    """name -> (value, rule, inputs). Every derived constant is listed here and nowhere else."""
    out = {}
    def put(name, value, rule, uses):
        out[name] = (value, rule, uses)
    put("FACT", fsrs_fact(v["DECAY"]), "FSRS-6: 0.9^(1/DECAY) - 1, so R(S, S) = 0.9", ["DECAY"])
    put("TARGET", FSRS_TARGET, "FSRS-6: R(S, S) = 0.9 by FACT's definition; the interval at this target equals the stability", ["DECAY"])
    put("S0", lesson_stability(v["W"], int(v["LESSON_AGREEING_SCORED"])),
        "note 146: a new skill's lesson, first rating Again (w0), then each agreeing scored item a same-day Good review",
        ["W", "LESSON_AGREEING_SCORED"])
    put("S_MASTERED", mastered_stability(v["W"], v["DIFF"], lesson_stability(v["W"], int(v["LESSON_AGREEING_SCORED"])),
                                         fsrs_fact(v["DECAY"]), v["DECAY"]),
        "design.md mastery learning: a taught skill is mastered at its first review rated Good, planned at the target recall but no sooner than the next day, from S0",
        ["W", "DIFF", "DECAY", "LESSON_AGREEING_SCORED"])
    put("S0_AGAIN", v["W"][0], "FSRS-6 first-Again stability w0", ["W"])
    put("S0_HARD", v["W"][1], "FSRS-6 first-Hard stability w1", ["W"])
    put("S0_GOOD", v["W"][2], "FSRS-6 first-Good stability w2", ["W"])
    put("S0_EASY", v["W"][3], "FSRS-6 first-Easy stability w3", ["W"])
    put("MAX_GUESS", 1 - v["DESIRED_RETENTION"],
        "constraints L9 (the project lead's goal, 2026-12-07 02:49; theory/154): a player without the skill passes a scored problem no more often than FSRS expects a player with it to fail a review, 1 - DESIRED_RETENTION; it bounds the best skill-free strategy computed for a posing, with no reserve",
        ["DESIRED_RETENTION"])
    put("MAX_SCORED", Fraction(max_scored(int(v["LESSON_AGREEING_SCORED"]))), "note 42 Q2: at most 2a - 1 scored items", ["LESSON_AGREEING_SCORED"])
    put("LESSON_WRONG_ANSWERS", Fraction(lesson_wrong_answers(int(v["MA_KP_QUESTIONS"]), int(v["LESSON_AGREEING_SCORED"]))),
        "Math Academy's window: the practice ends, failed, at the first wrong instance (a fresh problem answered once, theory/127) after which no pass fits in MA_KP_QUESTIONS answers (MA_KP_QUESTIONS - a)",
        ["MA_KP_QUESTIONS", "LESSON_AGREEING_SCORED"])
    lesson = 1 + lesson_wrong_answers(int(v["MA_KP_QUESTIONS"]), int(v["LESSON_AGREEING_SCORED"])) + max_scored(int(v["LESSON_AGREEING_SCORED"]))
    put("POOL_PROBLEMS", Fraction(posings_within_recall(v["W"], v["DIFF"], v["W"][15], FSRS_TARGET, lesson,
                                                        v["REMEMBER_BOUND"], fsrs_fact(v["DECAY"]), v["DECAY"], v["POOL_HORIZON_DAYS"])),
        "theory/129 §3, theory/159: the posings of the densest never-failing schedule (the longest lesson on day 0, then the all-Hard path at TARGET, no sooner than daily, from a new skill's w0) within the days a problem solved Easy stays above REMEMBER_BOUND recall, or within POOL_HORIZON_DAYS where it stays above it longer (`python3 game/tools/constants.py pool` shows the calculation)",
        ["W", "DIFF", "DECAY", "MA_KP_QUESTIONS", "LESSON_AGREEING_SCORED", "REMEMBER_BOUND", "POOL_HORIZON_DAYS"])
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


def explain_pool():
    """Print the problems-per-skill calculation: the standard, every parameter, the schedule it counts, and what
    the other standards on the table would give."""
    v, _, _ = load_inputs()
    w, fact, decay = v["W"], fsrs_fact(v["DECAY"]), v["DECAY"]
    lesson = 1 + lesson_wrong_answers(int(v["MA_KP_QUESTIONS"]), int(v["LESSON_AGREEING_SCORED"])) + max_scored(int(v["LESSON_AGREEING_SCORED"]))

    def n(bound, horizon):
        return posings_within_recall(w, v["DIFF"], w[15], FSRS_TARGET, lesson, bound, fact, decay, horizon)
    bound, horizon = v["REMEMBER_BOUND"], v["POOL_HORIZON_DAYS"]
    win = recall_window(bound, fact, decay, w[3])
    used = min(win, float(horizon))
    print("Problems per skill (game/tools/constants.py posings_within_recall)\n")
    print("Standard: a problem comes back only once the memory model's recall of its answer is at most")
    print(f"REMEMBER_BOUND; where recall stays above that for more than POOL_HORIZON_DAYS, no problem comes back")
    print("within POOL_HORIZON_DAYS.\n")
    print("Parameters")
    print(f"  REMEMBER_BOUND        {bound}  (constants.inputs.json; decisions.md, 'unlikely' read as less likely than not)")
    print(f"  POOL_HORIZON_DAYS     {horizon} days  (constants.inputs.json; the project lead, 12-07: ten years is past any time that matters)")
    print(f"  memory of an answer   FSRS-6 card rated Easy once: stability w3 = {float(w[3])} days, decay w20 = {float(-decay)}")
    print(f"  lesson posings        {lesson} on day 0  (1 + LESSON_WRONG_ANSWERS + MAX_SCORED)")
    print(f"  reviews               all rated Hard (w15 = {float(w[15])}), each at recall {FSRS_TARGET}, at least a day apart")
    print(f"  problems per posing   1  ('one problem, one result'); posed in rotation\n")
    print(f"Recall of an answer falls to {bound} after {win:,.0f} days; the window used is {used:,.0f} days.")
    days = densest_schedule(w, v["DIFF"], w[15], FSRS_TARGET, lesson, used)
    print("Posings in the window, by day: " + ", ".join(f"{d:.0f}" for d in days))
    print(f"\nPOOL_PROBLEMS = {len(days)}\n")
    print("Other standards")
    print(f"  {'recall bound':>12}  {'horizon':>14}  {'recall reaches the bound after':>32}  problems")
    for b in (Fraction(1, 2), 1 - v["DESIRED_RETENTION"]):
        for h, name in ((365, "1 year"), (3650, "10 years"), (36500, "100 years")):
            wb = recall_window(b, fact, decay, w[3])
            print(f"  {str(b):>12}  {name:>14}  {wb:>27,.0f} days  {n(b, h):>8}")


def main():
    if sys.argv[1:] == ["pool"]:
        try:
            explain_pool()
        except Refuse as e:
            sys.exit(f"game/constants: refused: {e}")
        return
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
