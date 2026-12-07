"""The solver: worked solutions written step by step, as a careful teacher
writes them for a 4th grader (note 15 §7.3: "the solver can be a program").

A `Trace` records each step with its inputs (references), the one
registered production it applies, its result (computed by running the
production, so a step can never state a result its rule does not give)
and its reason in the learner's terms. The methods below are the ones this
solver writes for each kind of problem; a family's solution composes them.
Where several apply, each is written (`Trace.pick`, `solve_all`) and the
skill bag keeps the ones the problems need (procedure/dag.py
`choose_methods`, note 144); no source's grade level or wording selects a
method. Multiplication is by partial products, division place by place,
addition and subtraction by columns. A method this solver does not write
cannot be chosen, so the set written bounds the bag (note 144 §4). A
choice between options that the values settle is a decision step with its
options and the feature that settles it (§7.16 rule 10). Which values a
step takes, where the method fixes them, is recorded on the step as its
place in the method's layout, and is a where-step (note 151 §4).
"""
import re
import sys
import functools
import importlib.util, pathlib

_spec = importlib.util.spec_from_file_location("productions", pathlib.Path(__file__).resolve().parents[1] / "productions.py")
P = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(P)

NAMES = {2: "halves", 3: "thirds", 4: "fourths", 5: "fifths", 6: "sixths", 7: "sevenths", 8: "eighths", 9: "ninths",
         10: "tenths", 12: "twelfths", 100: "hundredths"}


_TEENS = {11: "elevenths", 13: "thirteenths", 14: "fourteenths", 15: "fifteenths", 16: "sixteenths", 17: "seventeenths",
          18: "eighteenths", 19: "nineteenths"}
_TENS = {2: "twent", 3: "thirt", 4: "fort", 5: "fift", 6: "sixt", 7: "sevent", 8: "eight", 9: "ninet"}
_UNIT = {1: "first", 2: "second", 3: "third", 4: "fourth", 5: "fifth", 6: "sixth", 7: "seventh", 8: "eighth", 9: "ninth"}


def parts_name(d):
    """The name of the parts of a whole cut into d (thirds, twentieths, twenty-fourths)."""
    if d in NAMES:
        return NAMES[d]
    if d in _TEENS:
        return _TEENS[d]
    if 20 <= d <= 99:
        tens, u = divmod(d, 10)
        return _TENS[tens] + ("ieths" if u == 0 else "y-" + _UNIT[u] + "s")
    return f"parts of size 1/{d}"


PLACE = ["ones", "tens", "hundreds", "thousands", "ten-thousands", "hundred-thousands", "millions"]


class Ref:
    """A reference to a value on the display, with the value it holds."""
    def __init__(self, ref, value):
        self.ref, self.value = ref, value

    def __getitem__(self, k):
        assert "#" not in self.ref, self.ref
        return Ref(f"{self.ref}#{k}", self.value[k])

    def __repr__(self):
        return f"{self.ref}={self.value}"


_SING = re.compile(r"(?<![\d.,])1 (hundred-thousands|ten-thousands|thousands|hundreds|tens|ones|hundredths|tenths|parts|wholes|groups|are)\b")


def _grammar(text):
    """One of a unit is singular: 1 ten, 1 hundredth, 1 is left (review 3 L3)."""
    text = _SING.sub(lambda m: "1 " + ("is" if m.group(1) == "are" else m.group(1)[:-1]), text)
    return re.sub(r"(?<![\d.,])1 (part|whole|group|ten|one|hundred|thousand|tenth|hundredth) are\b", r"1 \1 is", text)


def _refs(v):
    if isinstance(v, Ref):
        yield v
    elif isinstance(v, (list, tuple)):
        for x in v:
            yield from _refs(x)


def helper(op):
    """An operation the methods' text calls, which picks its form by the values (a fact or a column method, one
    digit or several): `op` names it as the text calls it, by its fact (note 151 §4: the rule cannot look at
    values). A call from a method's text (or from outside every method) is one choice of inputs, whatever form
    the values give the operation: its where-step is keyed by `op` and the inputs' positions, and is written on
    the first step the call writes. Steps the operation writes itself on those inputs carry no where-step of
    their own; a taught method run inside it places its steps in its own layout. What the call hands back
    stands in the caller's layout by `op`, however it was made."""
    def deco(fn):
        @functools.wraps(fn)
        def run(t, *a, **k):
            here = t.stack[-1] if t.stack else None
            if t.calls and t.calls[-1]["run"] == here:      # called by an operation in its own form: the same call
                return fn(t, *a, **k)
            ins = [x for x in a if isinstance(x, Ref)]
            call = {"run": here, "first": len(t.steps), "binding": t._binding(op, ins)}
            t.calls.append(call)
            try:
                out = fn(t, *a, **k)
            finally:
                t.calls.pop()
            if call["binding"] and len(t.steps) > call["first"]:
                # the call's operands, what it hands back and how many steps it took, for its anchor
                # (split_anchor.where_step), which poses the choice with the operation done on it
                outs = [r.ref for r in _refs(out)]
                call["binding"]["call"] = {"inputs": [i.ref for i in ins], "out": outs[0] if len(outs) == 1 else None,
                                           "span": len(t.steps) - call["first"]}
                t.steps[call["first"]].setdefault("aux", []).insert(0, call["binding"])
            if t.stack:
                for r in _refs(out):
                    t.came[(here, r.ref)] = ("part", op)
            return out
        run.op = op
        return run
    return deco


def taught(fn=None, *, same=(), layout=None):
    """A taught method: every step its run writes records the method (note 151 §4 (a)). The solution writer
    knows which taught method it is running, so nothing about it is inferred. The step's inputs are placed
    in the method's layout by `Trace._where`. `same`: groups of parameters the method treats alike (the two
    numbers compared), whose positions are one class: the rule that takes the first takes the second.
    `layout`: methods written on one layout by the same rules (adding and subtracting in columns) are keyed by
    the layout, so a rule they share is one where-step."""
    if fn is None:
        return lambda f: taught(f, same=same, layout=layout)
    alike = {j: min(g) for g in same for j in g}
    @functools.wraps(fn)
    def run(t, *args, **kw):
        parent = t.stack[-1] if t.stack else None
        rid = len(t.runs)
        # a run started by an operation the caller passed in stands, for the caller, in that parameter's place
        tag = t.tags[-1][1] if t.tags and t.tags[-1][0] == parent else None
        t.runs.append({"name": fn.__name__, "layout": layout or fn.__name__, "code": fn.__code__, "params": args,
                       "parent": parent, "tag": tag, "alike": alike})

        def given_op(j, f):
            """An operation passed to the method (the comparison an insertion makes): what it makes is the
            parameter's result, whatever operation the caller passed."""
            def op(*a, **k):
                t.tags.append((rid, f"p{j}"))
                try:
                    return f(*a, **k)
                finally:
                    t.tags.pop()
            return op
        args = tuple(given_op(j, a) if callable(a) else a for j, a in enumerate(args))
        outer = sys.getprofile()
        if parent is None:
            sys.setprofile(t._returned)
        t.stack.append(rid)
        try:
            out = fn(t, *args, **kw)
        finally:
            t.stack.pop()
            if parent is None:
                sys.setprofile(outer)
        if t.stack:      # what the run hands back stands, for the run that called it, in the place of that run's result
            for r in _refs(out):
                t.came[(t.stack[-1], r.ref)] = ("run", tag or fn.__name__)
        if isinstance(out, list):       # a row the method wrote, lowest place first: its cells keep their places
            for k, c in enumerate(out):
                if isinstance(c, Ref):
                    t.place.setdefault(c.ref, k)
        return out
    run.taught = True
    return run


class Trace:
    def __init__(self, givens):
        self.givens = givens
        self.steps = []
        self.charts = {}   # number ref -> its place-value chart (cells, lowest place first)
        self.rows = {}     # (run, number ref) -> the row that run reads it as (a one-digit factor), for positions only
        self.wholes = {}   # number ref -> the chart as one displayed value (the split step)
        self.places = {}   # number ref -> the step that counted its places
        self.answer = None # the refs that hold the answer, once it is stated
        self.forced = {}   # method choices fixed for this trace: key -> option (see pick)
        self.taken = []    # method choices made on the way: (key, option, options, label)
        self.pending = None  # the decision just written, until the step it settles is written
        self.vals = {}       # step id -> the values of its inputs (build.py's free-choice rule reads them; never stored)
        # where a step's inputs come from (note 151 §4): the taught-method runs, the run each step was made in,
        # the rule as the writer wrote it, the cell an in-place change stands in, and the place of each cell
        self.runs, self.stack, self.made, self.raw, self.origin, self.place = [], [], {}, {}, {}, {}
        self.tags, self.tagged = [], {}     # an operation passed to a method, while it runs; the steps it made
        # (run, value) -> what handed the value to the run, the last to hand it on: ("run", a method run inside it
        # or an operation passed to it) or ("part", a helper the run's text calls)
        self.came = {}
        self.calls = []    # the operation calls open (`helper`): the run whose text made each, and its where-step

    def pick(self, key, options, label):
        """Where more than one taught method applies, the trace follows one; solve_all runs each."""
        if len(options) == 1:
            return options[0]
        # each occurrence of a choice is its own: a trace that compares twice chooses a method for each
        # (a forced choice for the first comparison need not be an option of the second)
        key = f"{key}#{sum(1 for k, *_ in self.taken if k.partition('#')[0] == key)}"
        o = self.forced.get(key, options[0])
        self.taken.append((key, o, list(options), label))
        return o

    def g(self, name):
        return Ref(f"given:{name}", self.givens[name])

    def _returned(self, frame, event, value):
        """What an operation passed to a method (the comparison an insertion makes) hands back stands, for the
        method, in that parameter's place, whatever the operation was. Set while a taught method runs, as a
        profile hook on returns. Nothing else is read off the code's frames: a function that is neither a
        taught method nor an operation (`helper`) is how the solver is written, not part of the layout, and
        what it returns stands where the step that made it stands."""
        if event != "return" or not self.stack or frame.f_back is None:
            return
        run = self.stack[-1]
        if frame.f_back.f_code is not self.runs[run]["code"]:
            return
        if frame.f_code.co_qualname.endswith("given_op.<locals>.op"):
            for r in _refs(value):
                self.came[(run, r.ref)] = ("run", f"p{frame.f_locals['j']}")

    def label(self, ref, op):
        """A value the method's text names as an operation's result, where the values decide whether that
        operation is written at all (one whole is 1 × the parts in a whole): it stands where the operation's
        result stands."""
        if self.stack:
            self.came[(self.stack[-1], ref.ref)] = ("run", op)
        return ref

    def _binding(self, op, inputs, pos=None, row=False):
        """The where-step of choosing these inputs for `op` (note 151 §1, §4), or None: none when the statement
        hands them all over, or when they are the method's own parameters taken whole, which its caller chose
        (that choice is the caller's where-step)."""
        if all(self._handed(i.ref) for i in inputs):
            return None
        if not self.stack:
            return {"op": op}
        key = pos if pos is not None else self._key(inputs, row)
        where = [x for x in key.split(":", 1)[1].split(",") if x]
        if where and all(re.fullmatch(r"p\d+", x) for x in where):
            return None
        return {"key": key, "op": op}

    def slot(self, new, old):
        """`new` takes `old`'s place in the method's layout (the last partner found, replaced by the next)."""
        self.origin[new.ref] = self._cell(old.ref)
        if self.stack:
            self.came.pop((self.stack[-1], new.ref), None)
        return new

    def _handed(self, ref):
        """An input the statement hands over: a whole given, or the one part of a given that has one part (a
        story of one sentence); there is no other to choose, so choosing it is no step (note 151 §1)."""
        if ref.startswith("place:"):
            return True
        if not ref.startswith("given:"):
            return False
        name, _, comp = ref[6:].partition("#")
        return not comp or isinstance(self.givens.get(name), (list, tuple)) and len(self.givens[name]) == 1

    def _cell(self, ref):
        """The cell a value stands in: an in-place change (a regrouped digit, a running sum, the next number
        tried) is followed back to the cell it changed."""
        while ref in self.origin:
            ref = self.origin[ref]
        return ref

    def _is_cell(self, ref):
        """Whether a value is one cell of a chart or of a row a method wrote (one digit of a layout)."""
        return ref in self.place or any(self._cell(c.ref) == ref for cells in self.charts.values() for c in cells)

    def _where(self, ref):
        """One input's position in the layout of the innermost method run (note 151 §4 (a)), in this order:
        what a method run inside it or an operation passed to it handed back; a parameter of the run (the
        value, or a cell of it, `[]`); what a helper its text calls handed back; what an operation passed to
        it made; what a method run inside it made; the step its body wrote, by its rule as written."""
        run = self.stack[-1]
        cell = self._cell(ref)
        how, name = self.came.get((run, ref), (None, None))
        if how == "run":
            return name
        for j, p in enumerate(self.runs[run]["params"]):
            jj = self.runs[run]["alike"].get(j, j)
            for x in _refs(p):
                if any(self._cell(c.ref) == cell for c in self.charts.get(x.ref, []) + self.rows.get((run, x.ref), [])):
                    return f"p{jj}[]"
                if self._cell(x.ref) == cell or x.ref in self.wholes and self.wholes[x.ref].ref == cell:
                    return f"p{jj}" + ("[]" if isinstance(p, (list, tuple)) and self._is_cell(cell) else "")
        mark = "[]" if self._is_cell(cell) else ""
        kind, _, rest = cell.partition(":")
        sid, _, comp = rest.partition("#")
        part = f"#{comp}" if comp and not mark else ""      # a part of a result that is not a cell
        if how == "part":      # whether the helper handed back one cell or a number can turn on the values
            return name + part
        if kind != "step":
            return "given" + part + mark
        if self.made.get(sid) == run and sid in self.tagged:
            return self.tagged[sid] + mark
        r = self.made.get(sid)
        while r is not None and r != run and self.runs[r]["parent"] != run:
            r = self.runs[r]["parent"]
        if r is not None and r != run:
            return self.runs[r]["tag"] or self.runs[r]["name"]      # one cell or a number, as the values fall
        return P.RENAMED.get(self.raw[sid], self.raw[sid]) + part + mark

    def _method(self, out):
        """The key's method: the run's layout; a row read whole as one number is read by one rule whatever
        method wrote it (`any`)."""
        return "any" if out == ["row"] else self.runs[self.stack[-1]]["layout"]

    def at(self, *labels):
        """A position named by the method's text, as `_key` writes one: `t.at("left", cell)`."""
        out = sorted({x if isinstance(x, str) else self._where(x.ref) for x in labels})
        return self._method(out) + ":" + ",".join(out)

    def _key(self, inputs, row=False):
        """The method and the positions of a step's inputs in its layout (note 151 §4 (a)), as a set: a position
        repeated (a variable number of inputs) is one position class, and which input of the operation each
        fills is the operation's own skill (a number times 1 puts the 1 second, whichever digit it is). A row
        read whole as one number is one position, the row, however its cells were made."""
        out = sorted({self._where(i.ref) for i in inputs if not i.ref.startswith("place:")})
        if row:
            out = ["row"]
        return self._method(out) + ":" + ",".join(out)

    def step(self, rule, inputs, reason, decision=None, result=None, inplace=False, row=False, site=None, pos=None):
        """`site`: the operation as the method's text names it where the text, not an operation call, picks the
        rule by the values (a digit brought down with nothing, or only 0s, beside it; the sum of numbers that
        share no place, written digit by digit): the where-step is keyed by it, since the rule that chooses the
        inputs cannot look at values (note 151 §4). By default the rule as written; an operation call
        (`helper`) names its own."""
        `pos`: where the inputs stand when the method's text names it and the values would otherwise decide it
        (what is left over in division, whichever way it was left); the inputs that only license the result
        (the 0s beside a digit brought down) are not chosen and stand nowhere."""
        vals = [i.value for i in inputs]
        raw = rule
        rule = P.canonical(rule, vals)      # the one step type for these inputs (P §7.3 "Ingredients")
        prod = P.PRODUCTIONS[rule]
        if "in_bounds" in prod and not prod["in_bounds"](vals):
            raise ValueError(f"{rule} out of bounds on {vals}")
        if "run" in prod:
            result = prod["run"](vals)
        elif not prod["check"](vals, result):
            raise ValueError(f"{rule} does not accept {result} on {vals}")
        reason = _grammar(reason)
        sid = f"s{len(self.steps) + 1}"
        st = {"id": sid, "rule": rule, "inputs": [i.ref for i in inputs], "result": result, "reason": reason}
        if prod.get("role") == "choose":
            assert decision is not None, rule
            options, feature = decision
            if prod.get("picks") is not None and result != prod["picks"]:
                raise ValueError(f"{rule} picks {prod['picks']} but the feature settles {result}")
            if result not in options:
                raise ValueError(f"{rule}: {result} is not among {options}")
            st["kind"] = "decision"
            st["options"] = list(options)
            st["feature"] = feature
        # a decision settles what is done next: the step written next follows it, even when it does not
        # consume its result (review 24 M-2). `after` records that order; the item compiler offers the
        # step only once the decision is committed.
        if self.pending and not any(r.partition("#")[0] == f"step:{self.pending}" for r in st["inputs"]):
            st["after"] = [f"step:{self.pending}"]
        self.pending = sid if st.get("kind") == "decision" else None
        # choosing the inputs is a step of its own (note 151 §1, §4), unless an operation call made here wrote
        # the step on the inputs it was called with: that choice is the call's (`helper`)
        if not (self.calls and self.calls[-1]["run"] == (self.stack[-1] if self.stack else None)):
            # the operation as the text's call names it: re-typing by the values is not the binding's (note 151 §4),
            # but a rename, or a relation read from quantities rather than a clause (another premise sort), is
            op = site or P.RENAMED.get(raw, raw)
            if P.QTY_RELATION.get(raw) == rule:
                op = rule
            b = self._binding(op, inputs, pos, row)
            if b:
                st["aux"] = [b]
        self.vals[sid] = vals
        self.raw[sid] = raw
        if self.stack:
            self.made[sid] = self.stack[-1]
            if self.tags and self.tags[-1][0] == self.stack[-1]:
                self.tagged[sid] = self.tags[-1][1]
        if inplace:
            self.origin[f"step:{sid}"] = self._cell(inputs[0].ref)
        self.steps.append(st)
        return Ref(f"step:{sid}", result)


def ans(t, refs, reason="write the answer"):
    """State the answer. When the answer is the one value the last step just produced, that
    step's output place is the answer place and there is nothing left to state: a commit
    with one possible response carries no evidence (§7.18, e = 1 − a/m = 0), so no step is
    written (LOG item 26). Otherwise the values go into the answer slots (`ans.state`)."""
    if len(refs) == 1 and t.steps and refs[0].ref == f"step:{t.steps[-1]['id']}":
        t.answer = [refs[0].ref]
        return refs[0]
    r = t.step("ans.state", refs, reason)
    # a row built by placing (insert_all) is read off as it stands: the answer follows the placements
    # that built it, so they are wired to it (review 2026-12-06, finding 5)
    rows = t.__dict__.pop("row_steps", [])
    if rows:
        t.steps[-1]["after"] = list(dict.fromkeys(t.steps[-1].get("after", []) + rows))
    t.answer = [r.ref]
    return r


def _n(v):
    return f"{v:,}" if isinstance(v, int) else str(v)


# how a learner reads each situation as a relation (rel.*), in words; v: the known quantities as placed
REL_WHY = {
    "equal_groups_total": lambda v: f"equal groups, {_n(v[0])} and {_n(v[1])}, and the total is wanted: it is the product of the two",
    "area": lambda v: f"a rectangle {_n(v[0])} by {_n(v[1])} is covered by rows of unit squares: its area is the product of the length and the width",
    "join": lambda v: f"{' and '.join(_n(x) for x in v)} are put together: the total is their sum",
    "perimeter": lambda v: f"the distance around is the sum of the {len(v)} sides",
    "take_away": lambda v: f"{' and '.join(_n(x) for x in v[1:])} taken from {_n(v[0])}: what is left is the other part of {_n(v[0])}",
    "missing_part": lambda v: f"{_n(v[0])} in all, and {' and '.join(_n(x) for x in v[1:])} of it known: the rest is the missing part",
    "share_equally": lambda v: f"{_n(v[0])} shared equally among {_n(v[1])}: one share times {_n(v[1])} makes {_n(v[0])}, so the share is the missing factor",
    "how_many_groups": lambda v: f"{_n(v[0])} in groups of {_n(v[1])}: {_n(v[1])} times the number of groups makes {_n(v[0])}, so that number is the missing factor",
    "area_side": lambda v: f"a rectangle covers {_n(v[0])} square units and one side is {_n(v[1])}: that side times the other makes the area, so the other side is the missing factor",
    "square_area": lambda v: f"a square covers {_n(v[0])} square units: its side times itself makes {_n(v[0])}",
    "add_to_make": lambda v: f"what is added to {_n(v[1])} to make {_n(v[0])} is the missing part",
    "equation_addend": lambda v: f"the equation: {_n(v[1])} and the unknown make {_n(v[0])}, so the unknown is the missing part",
    "square_perimeter": lambda v: f"a square has {_n(v[0])} equal sides of {_n(v[1])}: the distance around is {_n(v[0])} times the side",
    "times_as_many": lambda v: f"one quantity is {_n(v[0])} times as many as {_n(v[1])}: it is the product of the two",
    "square_side": lambda v: f"a square's {_n(v[1])} equal sides make {_n(v[0])} around: {_n(v[1])} times the side makes {_n(v[0])}, so the side is the missing factor",
}




class Op:
    """The operation a relation is worked with where only one method applies (no step: a choice with no rival)."""
    def __init__(self, value):
        self.value, self.ref = value, None


def setup(t, part, i=0, extra=(), why=None, show=None, then=None):
    """Read a clause as a relation and put its known quantities in place (rel.*, keyed by the pattern
    sought), then, where two methods are taught, choose one (meth.*). part: the clause (a Ref); i: which
    of its asks; extra: earlier results the clause refers to. Returns (the method, [operand Refs]): the
    operands in the order the method takes them (total first for an inverse operation; the known factor
    or part first for a recalled fact)."""
    ask = part.value["asks"][i]
    sit, q = ask["situation"], list(ask["q"])
    pat = P.PATTERN[sit]
    extra = list(extra)
    ctx = []
    if part.ref.startswith("given:story#") and part.ref.count("#") == 1:
        n = int(part.ref.rsplit("#", 1)[1])
        ctx = [t.g("story")[j] for j in range(n)]   # the earlier clauses it is read with
    if sit == "perimeter" and len(q) == 4:
        sides = t.step("geo.rect_sides", [part, *ctx, *extra], (f"a square has four sides of {q[0]}" if q[0] == q[1] else f"a rectangle has two sides of {q[0]} and two of {q[1]}"), result=q)
        extra = [sides]
    r = t.step(f"rel.{sit}", [part, *ctx, *extra], why or REL_WHY[sit](q) + (f" ({show})" if show else ""), result=[P.INVERSE[pat], *q])
    xs = [r[k + 1] for k in range(len(q))]
    if then:      # what is done with the relation before it is worked (an equation written from it)
        then(Ref(r.ref, r.value), xs)
    return Op(P.INVERSE[pat]), xs


def read_rel(t, sit, refs, why):
    """A relation read from a figure or from quantities already found (review 13 S-2), keyed like the same
    relation read from a clause (rel.*); then, where two methods are taught, the choice (as in setup)."""
    q = [x.value for x in refs]
    r = t.step(f"rel.{sit}", refs, why, result=[P.INVERSE[P.PATTERN[sit]], *q])
    xs = [r[k + 1] for k in range(len(q))]
    ask = {"situation": sit, "q": q}
    return Op(P.INVERSE[P.PATTERN[sit]]), xs


def unknown(t, sym, xs, inverse):
    """The unknown of a missing-factor or missing-part clause, by the inverse operation (inverse(*xs)).
    Recalling `k × ? = total` or `k + ? = total` as a fact is not a second method: it takes the same inputs
    to the same result as the quotient or difference fact, so it is the same step (P §7.3, "Ingredients":
    one schema once the values are abstracted; LOG item 89)."""
    return inverse(*xs)


# ------------------------------------------------------------------ place value
def chart(t, n, what="the number"):
    """The number written in the place-value chart, once per value; later uses read the same chart.
    A list is already a chart (cells, lowest place first)."""
    if isinstance(n, list):
        return n
    if n.ref not in t.charts:
        c = t.step("pv.split", [n], f"write {what}, {n.value:,}, in the place-value chart, one digit per place")
        t.wholes[n.ref] = c
        t.charts[n.ref] = [c[k] for k in range(len(c.value))]
    return t.charts[n.ref]


def compose(t, digits, what):
    """digits: highest place first. Read the number off the chart: a row of digits the work wrote, read whole as
    one number, which is one position however its cells were made and whichever method wrote it."""
    if len(digits) == 1:
        return digits[0]
    n = t.step("pv.compose", digits, f"read {what} off the chart: {''.join(str(d.value) for d in digits)}", row=True)
    t.charts[n.ref] = list(reversed(digits))   # its digits are already in the chart: later work uses them there
    return n


def as_number(t, cells, what):
    """A chart (lowest place first) read as one number; empty places above the highest digit are not written."""
    cells = list(cells)
    while len(cells) > 1 and cells[-1].value == 0:
        cells.pop()
    return compose(t, list(reversed(cells)), what)


def place(k):
    """Place k (counted from the ones), as the column heading the learner reads: an input (`place:k`). It goes
    with the column the step takes, so it is no choice of its own (`Trace._handed`)."""
    return Ref(f"place:{k}", k)


def term(t, digit, k, reason=None):
    """A digit (or a count of units) in place k, written as a number from its place."""
    if k == 0:
        return digit
    return t.step("pv.term", [digit, place(k)], reason or f"{digit.value} {PLACE[k]} is {digit.value * 10 ** k:,}")


@taught
def expanded(t, n, what="the number"):
    """The nonzero terms, highest first, with the decision at each place. Returns [(place, digit, term)]."""
    N = chart(t, n, what)
    terms = []
    opts = (["write a term", "no term"], "the digit in this place is not 0")
    for k in reversed(range(len(N))):
        if N[k].value == 0:
            t.step("pv.decide_no_term", [N[k]], f"0 {PLACE[k]}: nothing to write for this place", opts)
            continue
        t.step("pv.decide_no_term", [N[k]], f"{N[k].value} in the {PLACE[k]}: write its value", opts)
        terms.append((k, N[k], term(t, N[k], k)))
    return terms


def count_places(t, n, what):
    if n.ref not in t.wholes:
        c = t.step("pv.split", [n], f"write {what}, {n.value:,}, in the place-value chart, one digit per place")
        t.wholes[n.ref] = c
        t.charts[n.ref] = [c[k] for k in range(len(c.value))]
    if n.ref not in t.places:
        t.places[n.ref] = t.step("pv.count_places", [t.wholes[n.ref]], f"count the places of {what}: {len(str(n.value))}")
    return t.places[n.ref]


# ------------------------------------------------------------------ addition and subtraction
def _bring_down(t, cell, place, others=(), site="pv.bring_down"):
    """A digit written into the answer row unchanged: nothing, or only 0s, to add to it or take from it.
    Every addition and subtraction writes its answer in a new row, so the digit is always written
    (LOG item 31). The 0s that leave it unchanged are its inputs: they license the result (review 8 L-1)."""
    others = list(others)
    if not others:
        return t.step("copy", [cell], f"nothing else in the {place}: bring the {cell.value} down", site=site, pos=t.at(cell))
    if cell.value == 0:
        return t.step("pv.all_zero", [cell, *others], f"every digit in the {place} is 0: write 0", site=site, pos=t.at(cell))
    zs = "a 0" if len(others) == 1 else "only 0s"
    return t.step("pv.bring_down", [cell, *others], f"{cell.value} and {zs} in the {place}: bring the {cell.value} down", site=site, pos=t.at(cell))


def column_add(t, a, b, wa="the first number", wb="the second number", read=None):
    return column_add_many(t, [a, b], [wa, wb], read)


def _plus(t, x, y, reason):
    """y added on to x inside a column or a running sum: a fact, or a digit added on to a larger number
    (P.canonical; LOG item 47). The sum takes x's place: the column's sum is written where its first digit
    stands, and adding the next digit or the carry onto it is one move whatever was added before."""
    return t.step("add.fact", [x, y], reason, inplace=True)


@taught(layout="columns")
def column_add_many(t, nums, names, read=None):
    """Column addition of two or more numbers stacked once (LOG item 47). nums: numbers (Refs) or charts.
    Returns the sum's chart (lowest place first). Each column's digits are added in turn, then what was
    carried in; a column with one digit and nothing carried brings it down, with no carry to decide (a
    choice with no rival, §7.15 item 13)."""
    C = [chart(t, x, w) for x, w in zip(nums, names)]
    n = max(len(c) for c in C)
    out, carry = [], None
    opts = (["carry", "no carry"], "the sum in this column is 10 or more")
    for k in range(n):
        place = PLACE[k]
        ds = [c[k] for c in C if k < len(c)]
        live = [d for d in ds if d.value != 0]
        s_, added = None, False
        for d in live:
            if s_ is None:
                s_ = d
            else:
                s_ = _plus(t, s_, d, f"add the {place} digits: {s_.value} + {d.value}" if not added else f"and the next {place} digit: {s_.value} + {d.value}")
                added = True
        if carry is not None:
            if s_ is None:      # only 0s here: what was carried is the digit
                out.append(_bring_down(t, carry, place, ds))
                carry = None
                continue
            s_ = _plus(t, s_, carry, f"and the {carry.value} carried into the {place}: {s_.value} + {carry.value}")
            added = True
        if not added:
            cell = s_ or ds[0]
            i = next(j for j, d in enumerate(ds) if d is cell)      # one occurrence: a row added to itself keeps its twin (review 15 L-1)
            out.append(_bring_down(t, cell, place, ds[:i] + ds[i + 1:]))
            carry = None
            continue
        if s_.value >= 10:
            t.step("add.decide_carry", [s_], f"{s_.value} is 10 or more: carry to the {PLACE[k + 1]}", opts)
            out.append(t.step("pv.ones", [s_], f"keep the {s_.value % 10} in the {place}"))
            carry = t.step("pv.tens", [s_], f"the {s_.value // 10} ten{'s' if s_.value >= 20 else ''} of {s_.value} go{'' if s_.value >= 20 else 'es'} to the {PLACE[k + 1]} as {s_.value // 10}")
        else:
            t.step("add.decide_carry", [s_], f"{s_.value} is less than 10: it stays in the {place}", opts)
            out.append(s_)
            carry = None
    if carry is not None:
        out.append(t.step("copy", [carry], f"write the carried {carry.value} in the {PLACE[n]}"))
    # the result read off as one number, by the method that wrote it (its last step, whoever called it)
    return as_number(t, out, read) if read else out


@taught(layout="columns")
def column_sub(t, a, b, wa="the larger number", wb="the number taken away", off=0, read=None):
    """Column subtraction with regrouping. Returns the difference's chart (lowest place first, all places kept).
    A column with nothing taken away (no digit or a 0 below) brings its top digit down; it never needs
    regrouping, so there is nothing to decide (§7.15 item 13)."""
    A, B = chart(t, a, wa), chart(t, b, wb)
    PL = PLACE[off:]      # off: the place of the numbers' ones digit (counts of hundreds inside a division)
    top = list(A)
    out = []
    opts = (["regroup", "no regroup"], "the top digit is smaller than the digit taken away")
    lopts = (["look further left", "take one here"], "the next place holds 0")
    for k in range(len(top)):
        place = PL[k]
        db = B[k] if k < len(B) else None
        if db is None or db.value == 0:
            if db is None and k == len(top) - 1 and k > 0 and top[k].value == 0:
                out.append(top[k])      # a 0 left at the front is not written (review 6 L-6)
                continue
            out.append(_bring_down(t, top[k], place, [db] if db is not None else []))
            continue
        if top[k].value < db.value:
            t.step("sub.decide_no_regroup", [top[k], db], f"{top[k].value} is less than {db.value}, so take a ten from the next place", opts)
            j = k + 1
            while top[j].value == 0:
                t.step("sub.decide_lend_here", [top[j]], f"the {PL[j]} hold 0: look further left", lopts)
                j += 1
            t.step("sub.decide_lend_here", [top[j]], f"the {PL[j]} hold {top[j].value}: take one here", lopts)
            top[j] = t.step("sub.lend", [top[j]], f"take one from the {PL[j]}: {top[j].value} becomes {top[j].value - 1}", inplace=True)
            for i in range(j - 1, k, -1):
                ten = t.step("pv.add_ten", [top[i]], f"that one is ten {PL[i]}: {top[i].value} becomes {top[i].value + 10}", inplace=True)
                top[i] = t.step("sub.lend", [ten], f"lend one of them on to the {PL[i - 1]}: {ten.value} becomes {ten.value - 1}", inplace=True)
            top[k] = t.step("pv.add_ten", [top[k]], f"the ten you took joins the {place}: {top[k].value} becomes {top[k].value + 10}", inplace=True)
        else:
            t.step("sub.decide_no_regroup", [top[k], db], f"{top[k].value} is at least {db.value}, so subtract the {place} as they are", opts)
        out.append(sub_digits(t, top[k], db, f"subtract the {place} digits: "))
    if not isinstance(a, list) and any(x is not y for x, y in zip(top, A)) and t.charts.get(a.ref) is A:
        # the chart now shows crossed-out digits: a later use writes the number afresh (review 21 L-2)
        del t.charts[a.ref]
    # the result read off as one number, by the method that wrote it (its last step, whoever called it)
    return as_number(t, out, read) if read else out


def _fact(rule, *vals):
    """Whether one step of `rule` takes these values: the step type P.canonical makes of them is within its
    bounds (an addition of two digits, or of a digit on to a larger number; a subtraction whose parts are
    digits)."""
    r = P.canonical(rule, list(vals))
    return P.PRODUCTIONS[r].get("in_bounds", lambda v: True)(list(vals))


def disjoint(vals):
    """No two of the numbers have a nonzero digit in the same place (60,000, 300, 80 and 1)."""
    seen = set()
    for v in vals:
        for k, c in enumerate(reversed(str(v))):
            if c != "0":
                if k in seen:
                    return False
                seen.add(k)
    return True


def combine(t, refs, site=None):
    """Numbers whose digits fill different places are added by writing each digit in its place
    (review 3 M5): one step."""
    v = sum(r.value for r in refs)
    return t.step("pv.combine", refs, f"no two of them share a place: write each digit in its place, {v:,}", site=site)


@helper("add.fact")
def add_any(t, a, b, wa="the first number", wb="the second number"):
    if b.value > a.value:      # a digit is added on to the larger number
        a, b, wa, wb = b, a, wb, wa
    if _fact("add.fact", a.value, b.value):
        return t.step("add.fact", [a, b], f"add {wa} and {wb}: {a.value} + {b.value}")
    if disjoint([a.value, b.value]):
        return combine(t, [a, b])
    return column_add(t, a, b, wa, wb, read="the sum")


@helper("sub.fact")
def sub_digits(t, a, b, lead="take one number from the other: "):
    """a − b within the facts; a number minus itself is 0 whatever its size (sub.self; review 3 M6)."""
    if a.value == b.value:
        return t.step("sub.self", [a, b], f"{lead}{a.value} − {a.value}: nothing is left")
    return t.step("sub.fact", [a, b], f"{lead}{a.value} − {b.value}")


@helper("sub.fact")
def sub_any(t, a, b, wa="the larger number", wb="the number taken away", off=0):
    if _fact("sub.fact", a.value, b.value):
        return sub_digits(t, a, b, f"take {wb} from {wa}: ")
    return column_sub(t, a, b, wa, wb, off, read="the difference")


@taught
def sub_many(t, w, parts, what="the parts taken away"):
    """Several numbers taken away in turn; as in add_many, a difference in the chart stays there."""
    x = w
    for k in parts:
        if not isinstance(x, list) and k.value <= x.value and _fact("sub.fact", x.value, k.value):
            x = t.slot(sub_digits(t, x, k, f"take the next of {what} from what is left: "), x)     # what is left, in place
        else:
            x = column_sub(t, x, k, "what is left so far", f"the next of {what}")
    return as_number(t, x, "what is left") if isinstance(x, list) else x


@taught
def add_many(t, refs, what="the parts"):
    """Several numbers added. Numbers filling different places: each digit in its place. One-digit
    numbers: added in turn in the head. Otherwise stacked and added in one column pass (LOG item 47)."""
    if len(refs) == 1:
        return refs[0]
    if disjoint([r.value for r in refs]) and not (len(refs) == 2 and _fact("add.fact", *sorted((r.value for r in refs), reverse=True))):
        return combine(t, refs, site="add.fact")
    if len(refs) == 2:
        return add_any(t, refs[0], refs[1], "the first of " + what, "the second of " + what)
    if all(r.value <= 9 for r in refs):
        s_ = refs[0]
        for x in refs[1:]:
            s_ = _plus(t, s_, x, f"add the next of {what}: {s_.value} + {x.value}")
        return s_
    return column_add_many(t, refs, [f"one of {what}"] * len(refs), read="the sum")


# ------------------------------------------------------------------ multiplication: partial products
def _pow10(x):
    return x in (10, 100, 1000)


def times_one(t, a, b, tail=""):
    """A number times 1, or 1 times a number, is that number (review 3 M5, L2)."""
    one, other = (a, b) if a.value == 1 else (b, a)
    return t.step("mul.one", [other, one], f"{a.value:,} × {b.value:,} is {other.value:,}{tail}")


@helper("mul.fact")
def fact_or_one(t, a, b, reason, tail=""):
    if 1 in (a.value, b.value):
        return times_one(t, a, b, tail)
    return t.step("mul.fact", [a, b], reason)


@helper("mul.fact")
def multiply(t, a, b, wa="the first factor", wb="the second factor"):
    """a × b. A fact when both are one digit; 1 × a number is that number; a number times 10, 100 or
    1,000 shifts it; otherwise partial products: each nonzero place of one factor times each
    nonzero place of the other, then added. Where both places are above the ones, which place the
    product lands in is its own step (tens × tens make hundreds)."""
    if 1 in (a.value, b.value):
        return times_one(t, a, b)
    if a.value <= 9 and b.value <= 9:
        return t.step("mul.fact", [a, b], f"multiply {wa} by {wb}: {a.value} × {b.value}")
    if _pow10(a.value) or _pow10(b.value):
        p, other = (a, b) if _pow10(a.value) else (b, a)
        if other.value <= 9_999:
            return t.step("pv.times_pow10", [other, p], f"{other.value:,} × {p.value:,}: each digit moves {len(str(p.value)) - 1} place{'s' if p.value > 10 else ''} up")
    if b.value > 9 and a.value <= 9:
        a, b, wa, wb = b, a, wb, wa
    return partial_products(t, a, b, wa, wb)


@taught
def partial_products(t, a, b, wa, wb):
    """a × b by partial products, a the factor with more digits (written on top)."""
    A = chart(t, a, wa)
    B = [b] if b.value <= 9 else chart(t, b, wb)
    t.rows[(t.stack[-1], b.ref)] = B       # a one-digit factor is its own one-cell row: its digit is taken by the same rule

    def places(C, what):
        """The places that hold a digit other than 0: a 0 place gives no partial product, with nothing
        to decide (as a 0 column in adding, LOG item 31; review 3 M5)."""
        return [(k, C[k]) for k in reversed(range(len(C))) if len(C) == 1 or C[k].value != 0]
    pa, pb = places(A, wa), places(B, wb)
    terms = {}

    def value(k, d, which):
        key = (which, k)
        if key not in terms:
            terms[key] = term(t, d, k, f"{d.value} {PLACE[k]} is {d.value * 10 ** k:,}")
        return terms[key]
    parts = []
    for ka, da in pa:
        for kb, db in pb:
            p = fact_or_one(t, da, db, f"the {PLACE[ka]} digit of {wa} times the {PLACE[kb]} digit of {wb}: {da.value} × {db.value} = {da.value * db.value}")
            if ka and kb:
                va, vb = value(ka, da, "a"), value(kb, db, "b")
                u = t.step("pv.unit_product", [va, vb], f"{PLACE[ka]} times {PLACE[kb]} make {PLACE[ka + kb]}")
                # a count of the place's units is its term key, with the place found as an input (LOG items 70, 74)
                p = t.step("pv.times_pow10", [p, u], f"{p.value} {PLACE[ka + kb]}: {va.value:,} × {vb.value:,} = {p.value * 10 ** (ka + kb):,}")
            elif ka or kb:
                k = ka + kb
                say = f"{da.value} {PLACE[k]} × {db.value}" if ka else f"{da.value} × {db.value} {PLACE[k]}"   # review 8 L-3
                p = term(t, p, k, f"{say} = {p.value} {PLACE[k]}, which is {p.value * 10 ** k:,}")
            parts.append(p)
    return add_many(t, parts, "the partial products") if len(parts) > 1 else parts[0]


# ------------------------------------------------------------------ division: partial quotients
@taught
def divide(t, a, b, what="the number being divided", need_q=True):
    """a ÷ b (b one digit), place by place from the highest: how many groups of b the units of
    this place make, what they use up, and what is left, which joins the next place's units.
    Returns (quotient, remainder); without need_q, the quotient's digits are left in the chart
    (a list, highest first) and read off only by a caller that uses it."""
    if b.value == 10 and a.value >= 10:
        # dividing by ten: the tens are the groups and the ones digit is what is left (place value)
        D = chart(t, a, what)
        q = t.step("pv.tens_count", [a], f"{a.value:,} has {a.value // 10:,} tens: {a.value // 10:,} groups of ten, and the ones digit, {D[0].value}, is left")
        return q, D[0]
    if a.value < 10 * b.value:
        t.rows[(t.stack[-1], a.ref)] = [a]     # the number divided at its only place, taken by the rule that takes each place's
        q = t.step("div.qdigit", [a, b], f"how many {b.value}s fit in {a.value}? {a.value // b.value}")
        used = fact_or_one(t, q, b, f"{q.value} groups of {b.value} use up {q.value * b.value}", ": that is what is used")
        return q, sub_any(t, a, used, "what there is", "what is used")
    D = chart(t, a, what)
    qdigits, left = [], None
    opts = (["divide", "zero in this place"], "the number of these units is less than the divisor")
    for k in range(len(D) - 1, -1, -1):
        if left is None:
            part = D[k]
        elif left.value == 0:
            # nothing left from the place above: that 0 licenses taking this place's digit as it is (LOG items 57, 77)
            part = t.slot(t.step("pv.compose", [left, D[k]], f"nothing left over, so the {PLACE[k]} are just the {D[k].value} {PLACE[k]}", pos=t.at("left", D[k])), D[k])
        else:
            # the units of this place, with what was left above: the number divided at this place, in place
            part = t.slot(t.step("pv.compose", [left, D[k]], f"{left.value} {PLACE[k + 1]} left and {D[k].value} {PLACE[k]} make {left.value}{D[k].value} {PLACE[k]}", pos=t.at("left", D[k])), D[k])
            if left.value <= 9:
                t.charts[part.ref] = [D[k], left]     # its digits are on the page already
        if part.value < b.value:
            if part.value:     # 0 units: no group is possible, nothing to decide (§7.15 item 13)
                t.step("div.decide_divide", [part, b], f"{part.value} {PLACE[k]} is less than {b.value}: no group of {b.value} {PLACE[k]}", opts)
            if qdigits:
                qdigits.append(t.step("div.qdigit", [part, b], f"so 0 in the {PLACE[k]} of the quotient"))
            left = part
            continue
        t.step("div.decide_divide", [part, b], f"{part.value} {PLACE[k]} is at least {b.value}: make groups of {b.value}", opts)
        q = t.step("div.qdigit", [part, b], f"how many {b.value}s fit in {part.value} {PLACE[k]}? {part.value // b.value}, so {part.value // b.value} in the {PLACE[k]} of the quotient")
        qdigits.append(q)
        used = fact_or_one(t, q, b, f"{q.value} × {b.value} = {q.value * b.value} {PLACE[k]} used", f" {PLACE[k]} used")
        left = sub_any(t, part, used, f"the {PLACE[k]} there are", f"the {PLACE[k]} used", off=k)
    if not need_q:
        return qdigits, left
    q = compose(t, qdigits, "the quotient: the groups from each place")
    return q, left


@helper("div.fact")
def quotient(t, a, b, what="the number being divided"):
    """An exact quotient: by 1, or a number by itself, at once (review 3 M5); a fact when it is one;
    otherwise place by place."""
    if b.value == 1:
        return t.step("div.one", [a, b], f"{a.value} ÷ 1 is {a.value}")
    if a.value == b.value:
        return t.step("div.self", [a, b], f"{a.value} ÷ {a.value} is 1")
    ok = lambda rule, v: P.PRODUCTIONS[rule]["in_bounds"](v)
    if ok("pv.div10", [a.value, b.value]):
        return t.step("pv.div10", [a, b], f"{a.value:,} ÷ 10: each digit moves one place down, {a.value // 10:,}")
    if ok("div.fact", [a.value, b.value]):
        return t.step("div.fact", [a, b], f"{a.value} ÷ {b.value}: {b.value} × {a.value // b.value} = {a.value}")
    q, r = divide(t, a, b, what)
    if r.value:
        raise ValueError(f"{a.value} ÷ {b.value} is not exact")
    return q


@helper("test.divides")
def divides(t, n, k, what="the number"):
    """Whether k divides n: a fact when n is in k's facts; otherwise divide and look at what is left, or,
    for 2, 5 and 10, read the ones digit. Both are written; the skill bag keeps the one the problems need
    (procedure/dag.py choose_methods, note 144; LOG item 30)."""
    if P.PRODUCTIONS["test.divides"]["in_bounds"]([n.value, k.value]):
        return t.step("test.divides", [n, k], f"is {n.value} in the {k.value}s facts?")
    if k.value in (2, 5, 10) and t.pick(f"divides/{n.ref}", ["the ones digit", "divide"], f"whether {k.value} divides {n.value:,}") == "the ones digit":
        ones = chart(t, n, what)[0]
        rule = {2: "test.even", 5: "test.ends_0_or_5", 10: "test.ends_0"}[k.value]
        why = {2: "a number is a multiple of 2 when its ones digit is even",
               5: "a number is a multiple of 5 when its ones digit is 0 or 5",
               10: "a number is a multiple of 10 when its ones digit is 0"}[k.value]
        return t.step(rule, [ones], f"the ones digit is {ones.value}: {why}")
    q, r = divide(t, n, k, what, need_q=False)
    t.last_quotient = q
    return t.step("test.zero", [r], f"{r.value} left over: {'nothing left, so it divides' if r.value == 0 else 'it does not divide'}")


# ------------------------------------------------------------------ factors
@helper("div.fact")
def partner(t, n, K):
    """The other factor of a pair, once K is known to divide n: a fact, or the quotient already found."""
    if P.PRODUCTIONS["div.fact"]["in_bounds"]([n.value, K.value]):
        return t.step("div.fact", [n, K], f"{K.value} × what is {n.value}? {n.value // K.value}")
    if P.PRODUCTIONS["pv.place_ratio"]["in_bounds"]([n.value, K.value]):
        return t.step("pv.place_ratio", [n, K], f"{n.value:,} is {K.value:,} with its digits moved left: {K.value:,} × {n.value // K.value:,} = {n.value:,}")
    q = getattr(t, "last_quotient", None)
    if isinstance(q, list):
        return compose(t, q, "the quotient: the partner")
    return q if q is not None else quotient(t, n, K)


def pair_decision(t, d, K):
    """Whether the number tried starts a pair: the test's answer decides it (§7.16 rule 10)."""
    opts = (["write the pair", "go on"], "the number tried divides with nothing left")
    if d.value:
        t.step("fac.decide_go_on", [d], f"{K.value} divides it: write {K.value} and its partner", opts)
    else:
        t.step("fac.decide_go_on", [d], f"{K.value} does not divide it: no pair, go on", opts)
    return d.value


@taught
def factor_pairs(t, n, first_only=False):
    """Factor pairs: 1 and n, then 2, 3, … in turn. Before each number, decide whether to try
    it: stop when it reaches the partner of the last pair found (every pair from there on is already
    found), or when the times tables are done (10: below 100 every pair other than 1 × n has a member
    of 9 or less; LOG item 29). first_only: stop at the first factor other than 1 (the prime test).
    Returns (factors smallest first, the booleans 'it divides' for the numbers tried after 1)."""
    first = t.step("fac.one", [n], f"1 is a factor of every number: 1 × {n.value} = {n.value}")
    lo, hi = [first[0]], ([first[1]] if n.value != 1 else [])
    tests = []
    K, mate = first[0], first[1]
    opts = (["try it", "stop"], "the number to try is below the last partner found and at most 9")
    while True:
        K = t.step("cnt.next", [K], f"the next number to try: {K.value + 1}", inplace=True)
        if K.value >= mate.value or K.value >= 10:
            why = f"{K.value} has reached the partner {mate.value}: every pair from here on is found" if K.value >= mate.value \
                else "the times tables up to 9 are done: any other pair was found as a partner"
            t.step("fac.decide_stop", [K, mate], why, opts)
            break
        t.step("fac.decide_stop", [K, mate], f"{K.value} is below the partner {mate.value} and at most 9: try it", opts)
        t.last_quotient = None
        d = divides(t, n, K)
        tests.append(d)
        if pair_decision(t, d, K):
            q = partner(t, n, K)
            lo.append(K)
            if q.value != K.value:
                hi.insert(0, q)
            mate = t.slot(q, mate)     # the last partner found: one place in the layout
            if first_only:
                break
    return lo + hi, tests


# ------------------------------------------------------------------ comparing and rounding
@taught(same=((0, 1),))
def compare_big(t, a, b, wa="the first number", wb="the second number"):
    """Compare two whole numbers: first how many places, then place by place from the highest."""
    na, nb = count_places(t, a, wa), count_places(t, b, wb)
    A, B = chart(t, a, wa), chart(t, b, wb)
    rel = t.step("cmp.digits", [na, nb], f"{len(A)} place{'s' * (len(A) != 1)} and {len(B)} place{'s' * (len(B) != 1)}")
    popts = (["more places wins", "line up the places"], "one number has more places")
    if rel.value != "=":
        t.step("cmp.decide_more_places", [rel], "the number with more places is the larger", popts)
        return rel
    t.step("cmp.decide_more_places", [rel], "the same number of places: compare from the highest place", popts)
    opts = (["compare the next place", "settled"], "the digits compared so far are equal")
    for k in reversed(range(len(A))):
        rel = t.step("cmp.digits", [A[k], B[k]], f"compare the {PLACE[k]}: {A[k].value} and {B[k].value}")
        if k == 0:
            # the ones are the last place: nothing is left to compare, so there is no choice to make
            # (§7.15 item 13; LOG item 82)
            return rel
        if rel.value != "=":
            t.step("cmp.decide_next_place", [rel], f"the {PLACE[k]} differ, so that settles it", opts)
            return rel
        t.step("cmp.decide_next_place", [rel], f"the {PLACE[k]} are equal: go to the next place", opts)
    return rel


@helper("cmp.digits")
def compare(t, a, b, why, wa="one number", wb="the other number"):
    """Compare two whole numbers: two digits at once (`cmp.digits`), otherwise by places (`compare_big`).
    Every number of two or more places is compared the one way (P §7.3 "Ingredients": one schema, one step
    type; no source's grade level sets where a number is "known", P "Sources are evidence")."""
    if a.value < 10 and b.value < 10:
        return t.step("cmp.digits", [a, b], why)
    return compare_big(t, a, b, wa, wb)


ROUND_METHODS = ["look at the next digit", "find the halfway number"]


def round_to(t, n, unit, what="the number"):
    """Two taught methods (§7.16 rule 11; LOG item 70): the next digit to the right, or the halfway number
    between the multiples below and above (a vertical number line)."""
    m = t.pick(f"round/{n.ref}", ROUND_METHODS, f"rounding {n.value:,}")
    t.step("rnd.meth_digit" if m == ROUND_METHODS[0] else "rnd.meth_halfway", [n, unit], m,
           (ROUND_METHODS, "either works: the next digit, or where the number sits against the halfway number"), result=m)
    if m == ROUND_METHODS[1]:
        return round_half(t, n, unit, what)
    return round_digit(t, n, unit, what)


@taught
def round_half(t, n, unit, what):
    """The multiple below (the places after the rounding place made 0), the halfway number (that and half a
    unit), the number against it, then the multiple below or the one above."""
    N = chart(t, n, what)
    place = t.step("pv.place_of_unit", [unit], f"rounding to the nearest {unit.value:,}: the {PLACE[len(str(unit.value)) - 1]} place")
    k = place.value
    digits = list(N)
    for i in range(k):
        digits[i] = t.step("pv.zero_out", [N[i]], f"the multiple below: 0 in the {PLACE[i]}")
        t.steps[-1]["after"] = t.steps[-1].get("after", []) + [place.ref]
    for i in range(k, len(digits)):
        digits[i] = t.step("copy", [digits[i]], f"the multiple below: the {PLACE[i]} stay {digits[i].value}")
        t.steps[-1]["after"] = t.steps[-1].get("after", []) + [place.ref]
    low = as_number(t, digits, "the multiple below")
    half = t.step("pv.half_unit", [unit], f"half of {unit.value:,} is {unit.value // 2:,}")
    mid = add_any(t, low, half, "the multiple below", "half the unit")
    rel = compare(t, n, mid, f"{n.value} against the halfway number {mid.value}", what, "the halfway number")
    opts = (["round up", "round down"], "the number is at or past the halfway number")
    if rel.value == "<":
        t.step("rnd.decide_down_half", [rel], f"{n.value:,} is below the halfway number {mid.value:,}: round down to {low.value:,}", opts)
        return low
    t.step("rnd.decide_down_half", [rel], f"{n.value:,} is {'at' if rel.value == '=' else 'past'} the halfway number {mid.value:,}: round up", opts)
    return add_any(t, low, unit, "the multiple below", "one more unit")


@taught
def round_digit(t, n, unit, what="the number"):
    """Round n to the place of unit: decide from the next digit to the right, change the rounding digit
    (carrying a 10 on), zeros in the places after it."""
    N = chart(t, n, what)
    place = t.step("pv.place_of_unit", [unit], f"rounding to the nearest {unit.value:,}: the {PLACE[len(str(unit.value)) - 1]} place")
    k = place.value
    d = N[k - 1]
    digits = list(N)
    opts = (["round up", "round down"], "the digit to the right of the rounding place is 5 or more")
    if d.value >= 5:
        t.step("rnd.decide_down", [d], f"the digit after the {PLACE[k]} is {d.value}, 5 or more: round up", opts)
        j = k
        while True:
            up = t.step("cnt.next", [digits[j]], f"one more in the {PLACE[j]}: {digits[j].value} becomes {digits[j].value + 1}", inplace=True)
            if up.value < 10:
                digits[j] = up
                break
            digits[j] = t.step("pv.ones", [up], f"10 {PLACE[j]}: write 0 in the {PLACE[j]}, the ten goes on to the {PLACE[j + 1]}", inplace=True)
            if j + 1 == len(digits):
                digits.append(t.step("pv.tens", [up], f"the ten becomes 1 in the new {PLACE[j + 1]} place"))
                break
            j += 1
    else:
        t.step("rnd.decide_down", [d], f"the digit after the {PLACE[k]} is {d.value}, less than 5: round down, the {PLACE[k]} stay", opts)
    for i in range(k):
        digits[i] = t.step("pv.zero_out", [N[i]], f"0 in the {PLACE[i]}")
    for i in range(k, len(digits)):
        if "#" in digits[i].ref:
            digits[i] = t.step("copy", [digits[i]], f"the {PLACE[i]} stay {digits[i].value}")
    return as_number(t, digits, "the rounded number")


# ------------------------------------------------------------------ fractions
@taught(same=((0, 2), (1, 3)))
def common_scale(t, a_n, a_d, c_n, c_d):
    """Two fractions over one denominator, which is written (review 3 M1). Returns (num1, num2, den)."""
    opts = (["already the same", "scale one fraction", "use the product of the denominators"],
            "whether the denominators are equal, one is a multiple of the other, or neither")
    if a_d.value == c_d.value:
        t.step("frac.decide_same", [a_d, c_d], f"both are in {parts_name(a_d.value)} of the same whole: the parts are already the same size", opts)
        return a_n, c_n, a_d
    if c_d.value % a_d.value == 0 or a_d.value % c_d.value == 0:
        big, small = (c_d, a_d) if c_d.value % a_d.value == 0 else (a_d, c_d)
        t.step("frac.decide_same", [a_d, c_d], f"{big.value} is a multiple of {small.value}: rewrite the fraction in {parts_name(small.value)} as {parts_name(big.value)}", opts)
        which = (["scale the first", "scale the second"], "the first fraction is in the larger parts")
        t.step("frac.decide_scale_first", [a_d, c_d], f"the {'first' if big is c_d else 'second'} fraction is in {parts_name(small.value)}, the larger parts: rewrite it", which)
        k = quotient(t, big, small)
        if big is c_d:
            return multiply(t, a_n, k, "the numerator", "the scale"), c_n, c_d
        return a_n, multiply(t, c_n, k, "the numerator", "the scale"), a_d
    t.step("frac.decide_same", [a_d, c_d], f"neither {a_d.value} nor {c_d.value} is a multiple of the other: use {a_d.value} × {c_d.value}", opts)
    D = multiply(t, a_d, c_d, "the first denominator", "the second denominator")
    n1 = multiply(t, a_n, c_d, "the first numerator", "the second denominator")
    n2 = multiply(t, c_n, a_d, "the second numerator", "the first denominator")
    return n1, n2, D


def unit_counts(t, ns, d):
    """Fractions over d read as counts of parts of size 1/d (review 11 S-1); where there are
    several, that their parts are the same size is decided first (review 11 M-1)."""
    if len(ns) > 1:
        t.step("frac.decide_same", [d, d], f"all are in {parts_name(d.value)}: the parts are the same size, so the counts can be worked",
               (["already the same", "scale one fraction", "use the product of the denominators"], "whether the denominators are equal, one is a multiple of the other, or neither"))
    # each numerator is the count of parts of size 1/d as displayed: a reading, not a step (P §7.16 rule 9)
    return list(ns)


def of_parts(t, n, d, why=""):
    """A count of parts of size 1/d named as a fraction: the parts keep their size."""
    return t.step("frac.of_parts", [n, d], why or f"{n.value} parts of size 1/{d.value} is {n.value}/{d.value}")


@taught
def against_half(t, n, d, what):
    """Where a fraction falls against one half, found once per fraction in a trace, then reused: a fraction
    placed against one half in an earlier comparison is not doubled again (as whole_as; review 20 L-2)."""
    known = t.__dict__.setdefault("against_half", {})
    if (n.ref, d.ref) not in known:
        dbl = t.step("mul.double", [n], f"{what} against one half: double its {n.value} parts, {n.value} × 2")
        side = {">": "more than", "<": "less than", "=": "exactly"}[P._rel(dbl.value, d.value)]
        known[(n.ref, d.ref)] = compare(t, dbl, d, f"{dbl.value} against the {d.value} parts of the whole: {what} is {side} one half")
    return known[(n.ref, d.ref)]


@taught
def against_one(t, n, d, what):
    """Where a fraction falls against one whole, found once per fraction in a trace, then reused."""
    known = t.__dict__.setdefault("against_one", {})
    if (n.ref, d.ref) not in known:
        side = {">": "more than", "<": "less than", "=": "exactly"}[P._rel(n.value, d.value)]
        known[(n.ref, d.ref)] = compare(t, n, d, f"{what} against one whole: {n.value} parts against the {d.value} parts of the whole, so it is {side} 1")
    return known[(n.ref, d.ref)]


@taught(same=((0, 2), (1, 3)))
def frac_compare(t, a_n, a_d, c_n, c_d):
    """The taught methods (§7.16 rule 11; LOG items 40, 66): over a common denominator always; against one
    half, or against one whole, when that settles it (the fractions fall on different sides of the benchmark,
    or both are on it); by what each is short of a whole when both are short by the same number of parts;
    by the sizes of the parts when the numerators are, or can be made, the same."""
    vals = [a_n.value, a_d.value, c_n.value, c_d.value]
    ms = ["use a common denominator"] + (["compare each with one half"] if P._half_settles(*vals) else []) \
        + (["compare each with one whole"] if P._one_settles(*vals) else []) \
        + (["compare what each is short of a whole"] if P._gap_applies(*vals) else []) \
        + (["compare the sizes of the parts"] if P._numerators_apply(*vals) else [])
    opts = (ms, "a common denominator always works; one half or one whole settles it when the fractions fall on different sides of "
                "it, or both are on it; what each is short of a whole settles it when both are short by the same number of parts; "
                "with the same numerators, or numerators made the same, the sizes of the parts settle it")
    if len(ms) > 1:
        m = t.pick("frac_compare", ms, "comparing")
        if m == "compare the sizes of the parts":
            t.step("frac.meth_numerators", [a_n, a_d, c_n, c_d], "the same number of parts, or made the same: compare the sizes of the parts", opts, result=m)
            nopts = (["already the same", "scale one fraction", "use the product of the numerators"], "whether the numerators are equal, one is a multiple of the other, or neither")
            if a_n.value == c_n.value:
                t.step("frac.decide_num_same", [a_n, c_n], f"both have {a_n.value} parts: the numerators are already the same", nopts)
            elif a_n.value % c_n.value and c_n.value % a_n.value:
                # neither numerator a multiple of the other: scale each by the other's numerator (review 13 S-1)
                t.step("frac.decide_num_same", [a_n, c_n], f"neither {a_n.value} nor {c_n.value} is a multiple of the other: use {a_n.value} × {c_n.value}", nopts)
                a_n0 = a_n
                N = multiply(t, a_n, c_n, "the numerator", "the other numerator")      # the common numerator, written once (review 16 L-2)
                a_n, a_d = N, multiply(t, a_d, c_n, "the denominator", "the other numerator")
                c_n, c_d = N, multiply(t, c_d, a_n0, "the denominator", "the other numerator")
            else:
                # creating common numerators: scale the fraction with the smaller numerator (review 11 S-2)
                t.step("frac.decide_num_same", [a_n, c_n], f"{max(a_n.value, c_n.value)} is a multiple of {min(a_n.value, c_n.value)}: scale the fraction with fewer parts", nopts)
                big, small = (a_n, c_n) if a_n.value > c_n.value else (c_n, a_n)
                which = (["scale the first", "scale the second"], "the first fraction has fewer parts")
                t.step("frac.decide_num_scale_first", [a_n, c_n], f"the {'first' if small is a_n else 'second'} fraction has fewer parts: scale it", which)
                k = quotient(t, big, small, "the larger numerator")
                if small is a_n:
                    a_n, a_d = multiply(t, a_n, k, "the numerator", "the scale"), multiply(t, a_d, k, "the denominator", "the scale")
                else:
                    c_n, c_d = multiply(t, c_n, k, "the numerator", "the scale"), multiply(t, c_d, k, "the denominator", "the scale")
            return t.step("frac.via_numerators", [a_n, a_d, c_n, c_d], (f"the same number of parts, and both in {parts_name(a_d.value)}: the parts are the same size, so the fractions are equal"
                          if a_d.value == c_d.value else
                          f"the same number of parts: {parts_name(a_d.value)} are "
                          f"{'larger' if a_d.value < c_d.value else 'smaller'} than {parts_name(c_d.value)}, so {a_n.value}/{a_d.value} is "
                          f"{'greater' if a_d.value < c_d.value else 'less'} than {c_n.value}/{c_d.value}"))
        if m == "compare each with one half":
            t.step("frac.meth_half", [a_n, a_d, c_n, c_d], "compare each with one half", opts, result=m)
            r1 = against_half(t, a_n, a_d, "the first fraction")
            r2 = against_half(t, c_n, c_d, "the second fraction")
            return t.step("frac.via_benchmark", [r1, r2], "where each falls against one half settles it")
        if m == "compare each with one whole":
            t.step("frac.meth_one", [a_n, a_d, c_n, c_d], "compare each with one whole", opts, result=m)
            r1 = against_one(t, a_n, a_d, "the first fraction")
            r2 = against_one(t, c_n, c_d, "the second fraction")
            return t.step("frac.via_benchmark", [r1, r2], "where each falls against one whole settles it")
        if m == "compare what each is short of a whole":
            t.step("frac.meth_gap", [a_n, a_d, c_n, c_d], "compare what each is short of a whole", opts, result=m)
            g1 = missing_part_fact(t, a_d, a_n, "the parts in a whole", "the first fraction's parts")
            g2 = missing_part_fact(t, c_d, c_n, "the parts in a whole", "the second fraction's parts")
            r = t.step("frac.via_numerators", [g1, a_d, g2, c_d], f"each is {g1.value} {'part' if g1.value == 1 else 'parts'} short of a whole: "
                       f"{parts_name(a_d.value)} are {'larger' if a_d.value < c_d.value else 'smaller'} than {parts_name(c_d.value)}, "
                       f"so the first piece missing is {'larger' if a_d.value < c_d.value else 'smaller'}")
            return t.step("frac.via_gap", [r], "the larger the piece missing from the whole, the smaller the fraction")
        t.step("frac.meth_common", [a_n, a_d, c_n, c_d], "put both over a common denominator", opts, result=m)
    n1, n2, D = common_scale(t, a_n, a_d, c_n, c_d)
    # the shared denominator licenses comparing the counts, so it is an input (review 8 L-1)
    return cmp_like(t, n1, D, n2, D, f"both in {parts_name(D.value)}: compare how many, {n1.value} and {n2.value}")


def cmp_like(t, n1, d1, n2, d2, why):
    """Two counts of same-size parts: the counts compared as whole numbers, then the fractions compare as
    their counts do, the shared size licensing it (review 8 L-1)."""
    rel = compare(t, n1, n2, why)
    return t.step("frac.cmp_like", [rel, d1, d2], f"same-size parts: {n1.value} {rel.value} {n2.value}, so the fractions compare the same way")


def whole_as(t, d):
    """A whole written as parts, once per denominator in a trace, then reused (LOG item 78; review 20 L-2)."""
    wholes = t.__dict__.setdefault("wholes_as", {})
    if d.ref not in wholes:
        wholes[d.ref] = t.step("frac.whole_as", [d], f"a whole is {d.value}/{d.value}")[0]
    return wholes[d.ref]


@taught
def to_improper(t, w, n, d):
    """Each whole is written as parts (`frac.whole_as`; LOG item 51), then w of them (review 13 M-2)."""
    one = whole_as(t, d)
    # one whole is the parts in one whole (no product is written): it stands where w × those parts stands
    a = t.label(one, "mul.fact") if w.value == 1 else multiply(t, w, one, "the wholes", "the parts in one whole")
    return add_any(t, a, n, "the parts in the wholes", "the extra parts")


@taught
def compare_mixed(t, x, y):
    """x, y: (whole, numerator, denominator) Refs. Compare the wholes first, then the fractions."""
    r = compare(t, x[0], y[0], f"compare the wholes: {x[0].value} and {y[0].value}")
    opts = (["the wholes settle it", "compare the fractions"], "the wholes are equal")
    if r.value != "=":
        t.step("mix.decide_wholes_differ", [r], "the wholes differ, so that settles it", opts)
        return r
    t.step("mix.decide_wholes_differ", [r], "the wholes are equal: compare the fractions", opts)
    return frac_compare(t, x[1], x[2], y[1], y[2])


@taught
def mixed_add(t, w1, n1, w2, n2, d):
    w = add_any(t, w1, w2, "the first wholes", "the second wholes")
    n = add_any(t, n1, n2, "the first parts", "the second parts")
    opts = (["make a whole", "keep the fraction"], "the parts make at least one whole")
    if n.value >= d.value:
        t.step("mix.decide_keep", [n, d], f"{n.value} parts are at least {d.value}: they make another whole", opts)
        n = sub_any(t, n, d, "the parts", "one whole's parts")
        w = t.step("cnt.next", [w], f"one more whole: {w.value} + 1", inplace=True)
    else:
        t.step("mix.decide_keep", [n, d], f"{n.value} parts are less than a whole: keep them as a fraction", opts)
    return w, n


@taught
def mixed_sub(t, w1, n1, w2, n2, d, missing=False):
    opts = (["trade a whole", "subtract as is"], "the first fraction's parts are fewer than the second's")
    if n1.value < n2.value:
        t.step("mix.decide_no_trade", [n1, n2], f"{n1.value} parts are fewer than {n2.value}: trade one whole for parts", opts)
        w1 = t.step("cnt.prev", [w1], f"one whole fewer: {w1.value} − 1", inplace=True)
        one = t.step("frac.whole_as", [d], f"the whole traded is {d.value}/{d.value}")[0]     # LOG item 51; review 9 M-3
        n1 = add_any(t, n1, one, "the parts", "one whole's parts")
    else:
        t.step("mix.decide_no_trade", [n1, n2], f"{n1.value} parts are enough to take {n2.value} away", opts)
    if missing:      # a missing part: each count is what is added to make the total (LOG item 77)
        return missing_part_fact(t, w1, w2, "the wholes", "the wholes known"), missing_part_fact(t, n1, n2, "the parts", "the parts known")
    w = sub_any(t, w1, w2, "the wholes", "the wholes taken away")
    n = sub_any(t, n1, n2, "the parts", "the parts taken away")
    return w, n


@taught
def make_wholes(t, n, d):
    """n parts of size 1/d as wholes and parts: decide whether they make a whole, then divide."""
    opts = (["make a whole", "keep the fraction"], "the parts make at least one whole")
    if n.value < d.value:
        t.step("mix.decide_keep", [n, d], f"{n.value} parts are less than a whole: keep them as a fraction", opts)
        return None, n
    t.step("mix.decide_keep", [n, d], f"{n.value} parts are at least {d.value}: they make wholes", opts)
    return divide(t, n, d, "the parts")


def missing_part_fact(t, total, k, wa="the whole", wb="the known part"):
    """A missing part found where no clause poses it (LOG item 77): within the facts, subtract or recall the
    addition fact, as a missing factor is divided or recalled (item 73); otherwise subtract."""
    return sub_any(t, total, k, wa, wb)


@taught
def missing_part_of(t, w, ks, what="the known parts", missing=False):
    """A whole less several known parts (review 6 M-3): take each away in turn, or add the known parts
    first and take their sum away; either always works (LOG item 52). missing: the whole is a total and
    the result a missing part (not an amount left after taking away), so the last subtraction poses the
    subtract-or-recall choice (LOG item 77)."""
    ms = ["take each away in turn", "add the known parts first"]
    m = t.pick("missing_part", ms, "the known parts")
    t.step("meth.subtract_each" if m == ms[0] else "meth.add_known_first", [w, *ks], m,
           (ms, "either works: taking the parts away one by one or together leaves the same"), result=m)
    if m == ms[0]:
        return sub_many(t, w, ks, what)
    s = add_many(t, list(ks), what)
    if missing:
        return missing_part_fact(t, w, s, "the whole", "the known parts together")
    return sub_any(t, w, s, "the whole", "the known parts together")


RANGE_METHODS = ["count one past the bound", "choose a number and check it"]
RANGE_OPTS = (RANGE_METHODS, "either works: one past the bound is inside the range, and so is any number that checks against both bounds")


def range_method(t, inputs):
    m = t.pick("range", RANGE_METHODS, "any number in the range")
    t.step("cnt.meth_next" if m == RANGE_METHODS[0] else "cnt.meth_choose", inputs, m, RANGE_OPTS, result=m)
    return m


def choose_checked(t, inputs, inside, outside, compare, unit=""):
    """A number chosen and checked against the bounds (LOG item 41): compare(n) writes the comparisons
    (with the lower bound first, if there is one, then the upper) and returns them, and the number is
    kept. A first try outside the range is not a route: the route without it also succeeds, so it is
    never irredundant (note 36; §7.16 rule 11; LOG item 85). `outside` is unused and kept for callers."""
    opts = (["keep it", "try another"], "the number is above the lower bound and below the upper one")
    n = t.step("cnt.choose", inputs, f"try {inside:,}{unit}", result=inside)
    rels = compare(n)
    t.step("cnt.decide_keep", rels, f"{inside:,} is inside the range: keep it", opts)
    return n


MIX_METHODS = ["wholes and parts separately", "turn each into parts"]
MIX_OPTS = (MIX_METHODS, "either works: add or subtract the wholes and the parts, or turn each mixed number into parts first")


def mix_method(t, inputs):
    """The learner's choice of method for adding or subtracting mixed numbers (LOG item 40)."""
    m = t.pick("mixed", MIX_METHODS, "mixed numbers")
    t.step("mix.meth_wholes" if m == MIX_METHODS[0] else "mix.meth_convert", inputs, m, MIX_OPTS, result=m)
    return m


def mixed_answer(t, w, n, d):
    """The parts over are named as a fraction (`frac.of_parts`) before they are written (review 12 M-1)."""
    if w is not None and w.value and n.value == 0:
        return ans(t, [w], f"{w.value} wholes and no parts over: {w.value}")
    f = of_parts(t, n, d, f"the {n.value} {'part' if n.value == 1 else 'parts'} over, of size 1/{d.value}, {'is' if n.value == 1 else 'are'} {n.value}/{d.value}")
    if w is None or w.value == 0:
        return ans(t, [f], f"no wholes: {n.value}/{d.value}")
    return ans(t, [w, f], f"{w.value} {n.value}/{d.value}")


# ------------------------------------------------------------------ decimals
def read_dec(t, x):
    """A decimal read as a count of its last place's unit: '0.37' is 37 hundredths."""
    r = t.step("dec.read", [x], f"{x.value}: {P._dec_read(x.value)[0]} {'hundredths' if P._dec_read(x.value)[1] == 100 else 'tenths'}")
    return r[0], r[1]


# ---- ordering several numbers (two taught methods)
INSERT = (["go lower", "place it here"], "the new one is less than the one compared")


@taught
def insert_all(t, xs, compare, say):
    """Insertion: put the first in the row, then each next one in turn, compared with those already
    placed from the greatest down, and put where it belongs (every placing is a step, LOG item 34)."""
    placed = []
    for n, x in enumerate(xs):
        i = len(placed)
        seen = []
        while i > 0:
            rel = compare(x, placed[i - 1])
            seen.append(rel)
            if rel.value == ">":
                t.step("ins.decide_here", [rel], f"{say(x)} is greater than {say(placed[i - 1])}: it goes just after it", INSERT)
                break
            t.step("ins.decide_here", [rel], f"{say(x)} is less than {say(placed[i - 1])}: look lower", INSERT)
            i -= 1
        where = "first in the row" if n == 0 else ("at the start of the row" if i == 0 else f"just after {say(placed[i - 1])}")
        # the comparisons that put it there are its inputs (review 8 L-1)
        # the first item starts the row as it stands: any item could, so placing it has no wrong
        # response and carries no evidence (LOG items 26, 81)
        if seen:
            # the result is the gap: its place in the row from the start (review 23 M-1)
            pl = t.step("ord.place", [x, *placed, *seen], f"place {say(x)} {where}: gap {i} of the row from its start")
            t.__dict__.setdefault("row_steps", []).append(pl.ref)
        placed.insert(i, x)
    return placed


@taught
def line_up(t, xs):
    """Lining up: write the numbers in one place-value chart, order them by how many places
    they have, then, among those still tied, by the digits of each place from the highest. Returns the
    numbers from least to greatest."""
    cs = [chart(t, x, "a number") for x in xs]
    cnt = [count_places(t, x, "a number") for x in xs]
    opts = (["settled", "compare the next place"], "some numbers are still tied")
    r = t.step("ord.by_places", cnt, "order them by how many places they have: fewer places, smaller number")
    groups = {}
    why = {x.ref: [r] for x in xs}      # the ordering steps that fix each number's spot (review 8 L-1)
    for x, c, k in zip(xs, cs, r.value):
        groups.setdefault(k, []).append((x, c))
    if all(len(g) == 1 for g in groups.values()):
        t.step("ord.decide_next_place", [r], "no two have the same number of places: that settles the order", opts)
    else:
        t.step("ord.decide_next_place", [r], "some have the same number of places: line them up and compare the highest place", opts)
    out = []
    for key in sorted(groups):
        out += _order_group(t, groups[key], len(groups[key][0][1]) - 1, opts, why)
    # which number comes next is read off the rankings (LOG item 81): its own key, apart from inserting
    # a number among those placed; the last one left has no rival and is not a step (LOG item 26)
    # its inputs: the number, those still left to take, and the rankings (review 22 M-2)
    return [t.step("ord.next", [x, *out[i + 1:], *why[x.ref]], f"{x.value:,} comes {'first' if i == 0 else 'next'}") if i < len(out) - 1 else x
            for i, x in enumerate(out)]


def _order_group(t, group, k, opts, why):
    if len(group) == 1 or k < 0:
        return [x for x, _ in group]
    r = t.step("ord.by_digit", [c[k] for _, c in group], f"order these by their {PLACE[k]} digits: " + ", ".join(str(c[k].value) for _, c in group))
    for x, _ in group:
        why[x.ref].append(r)
    sub = {}
    for (x, c), rk in zip(group, r.value):
        sub.setdefault(rk, []).append((x, c))
    if k == 0:
        pass      # the ones are the last place: nothing is left to compare, so no choice (§7.15 item 13; review 22 L-7)
    elif all(len(g) == 1 for g in sub.values()):
        t.step("ord.decide_next_place", [r], f"the {PLACE[k]} digits are all different: that settles these", opts)
    else:
        t.step("ord.decide_next_place", [r], f"some {PLACE[k]} digits are the same: compare those numbers in the next place", opts)
    out = []
    for key in sorted(sub):
        out += _order_group(t, sub[key], k - 1, opts, why)
    return out
