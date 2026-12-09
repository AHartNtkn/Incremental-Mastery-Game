"""The skill graph from the stored worked solutions (P "The procedure", steps 3 and 4).

Shared by every subject; each subject's `dag` stage runs it from its procedure folder:
    python3 ../../../procedure/dag.py ../../<subject>
It calls guard.require_procedure_p first, then reads the skill side only:
  content/<subject>/procedure/bank/            every collected problem's stored worked solutions
  content/<subject>/procedure/families.json    each family's statement: what it gives and what it asks for
  content/<subject>/procedure/productions.py   the step library: the base and each rule's role
and writes content/<subject>/dag.json in schema mastery-dag/1, and procedure/skill_forms.json (each skill's
collected families and problems, which stay on the skill side).

What P says, and how this file applies it:

- Forms (P "Find skills by solving problems"). Two problems have the same form when one becomes the other by
  changing only the values of its givens. A family states what its problems give and ask for (`checker` and
  `givens`), so families with the same checker and the same givens, a story left out (P "A source's story is
  presentation"), are one form. Only collected outside problems make forms: a problem we wrote (`extends`) or
  a written anchor never makes a step a skill.
- Which steps use a skill of their own. A step uses the skill of a form when that form's problems are solved by
  exactly that: one call of a method or operation on the problem's givens that makes what the answer states
  (the call's steps are that form's solution written beneath the step, P step 2), or one step of one rule. A
  form is the same whatever its values, so this holds for a form only where every one of its problems is solved
  that way: a problem whose other steps happen to be base does not make its form the call. Forms answered by one
  such call are one skill, whatever they ask. Every other step belongs to the skill whose solution directly
  contains it: a choice (no later step works on its result) and a step whose result no outside problem asks for
  alike. A base rule is no skill.
- Picking one out of many (P "Find skills by solving problems"). Where a solution's answer states only givens, or
  values it chose from among them, the steps that only decide what it states are the picking itself, and a
  skill of their own only with something beyond the skills they use: they count as no step of their own.
- When problems share one skill. A skill is a form together with a method. A solution's method is the one the
  solution writer recorded where it took it: on the call that took it, or on the trace outside every call; a
  method left unsaid is the usual one. A choice made inside a step that uses another skill is that skill's
  method. Problems of one form solved by the same
  method are one skill, whatever steps what they give calls for: those are cases of the skill. A form and
  method whose solutions have no step of their own (every step uses another skill or is base) need nothing
  beyond those skills, so they are practice of them, not a skill (P "When a combination is its own skill").
  A case the sources teach separately, with exercises just for it, is a skill of its own: the material's verdict
  on each case is declared in productions.py (CASES) by a reader of the sources, and the cases still awaiting
  one are written to procedure/cases.json.
- One problem's quirk, for a whole skill (P "A skill isn't one problem's quirk"). A skill only one collected
  problem has is a skill of the subject only where the material teaches that kind of problem in its own right:
  the reader's verdict per skill is declared in productions.py (QUIRKS), "own" or "quirk"; those awaiting one
  are written to procedure/quirks.json. A quirk's own steps are left out and it is practice of what it uses.
- One method, whatever the question (P "Find skills by solving problems"). Problems that ask different
  questions or write their givens differently are one skill when the same method answers them. Forms of one
  question (one checker) solved by the same method, where one's solutions do all another's do and more, are
  cases of one skill: the more awaits the material's verdict like any case. Skills of different questions whose
  solutions have the same own steps and use the same skills are joined. Ordering several
  answers or picking one out is a skill of its own only when it has a step of its own beyond the skills it uses.
- Choosing between methods (P "The graph"). Where one problem is solved by more than one method, choosing
  between them is a skill of its own only where another problem of the same form is solved with just one.
- Edges (step 4). A comes before B when doing B always involves doing A: every case's solutions use A,
  starting from what they give; what made B's inputs inside a larger problem doesn't count. Edges implied by
  others are not drawn.

Every refusal is collected and reported together; nothing is written on a refusal.
"""
import collections, graphlib, hashlib, json, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import construct  # noqa: E402

SCHEMA = "mastery-dag/1"
STORY = {"story"}


class DagError(Exception):
    pass


# ---------------------------------------------------------------- forms

def form_of(fam):
    """A family's form: what it asks for (its checker), the givens it takes, a story left out, and where the
    family states them, the relations it gives, the notation each given is written in and the goal it asks for
    (P: the same form only when one problem becomes the other by changing values alone, with no given added,
    removed or written in a different notation). Values never enter."""
    givens = fam.get("givens") or []
    if isinstance(givens, str):
        givens = [givens]
    return (str(fam.get("checker")), tuple(sorted(g for g in givens if g not in STORY)),
            json.dumps([fam.get("hyp"), fam.get("notation")], sort_keys=True), json.dumps(fam.get("goal"), sort_keys=True))


def load(proc):
    fams = {f["id"]: f for f in json.loads((proc / "families.json").read_text())}
    items = {}
    for f in sorted((proc / "bank").glob("*.json")):
        q = json.loads(f.read_text())
        items[q["id"]] = q
    return fams, items


def outside(q):
    return not q.get("written_anchor") and not q.get("extends") and not str(q.get("family", "")).startswith("step:")


# ---------------------------------------------------------------- one trace as nested solutions

class Tree:
    """A stored trace with its calls: each call's steps are the solution of what it was called for."""

    def __init__(self, trace):
        self.steps = trace["steps"]
        self.calls = {c["id"]: c for c in trace.get("calls") or []}
        self.taken = trace.get("taken") or []

    def top_call(self, s):
        return (s.get("in") or [None])[0]

    def inner(self, s, c):
        """The chain of calls a step is in, below call c (c None: the whole trace)."""
        chain = list(s.get("in") or [])
        if c is None:
            return chain
        return chain[chain.index(c) + 1:] if c in chain else None


def mapping(fams, items, P):
    """Which calls and which rules are a form's whole solution: {call name: forms}, {rule: forms}.

    What the problem asks for is what its answer states: the steps the answer reads (the last step where nothing
    states it). A call is a form's whole solution where every step of the solution sits in that call and the call
    makes the answer; a rule is, where it is the solution's one step and makes the answer. A part of the solution
    that makes something the answer is then worked on is not the whole. Which steps a problem's values leave to
    the base is a matter of values, and a form is the same form whatever its values (P), so the judgment reads
    every step but the always-base ones, and holds for a form only where each of its problems is solved that way
    (by one of its traces): one problem whose other steps all happen to be base does not make the form that call."""
    base = set(P.BASE)
    votes = collections.defaultdict(list)          # form -> per problem: the calls and rules it is the whole of
    for q in items.values():
        if not outside(q) or q["family"] not in fams or not q.get("traces"):
            continue
        form = form_of(fams[q["family"]])
        calls, rules = set(), set()
        for tr in q["traces"]:
            steps = [s for s in tr["steps"] if s["rule"] not in base]
            if not steps:
                continue
            last = tr["steps"][-1]
            answer = ({r.split("#")[0][5:] for r in last.get("inputs") or [] if r.startswith("step:")}
                      if last["rule"] in base and last.get("inputs") else {last.get("id")})
            made = lambda s: s.get("id") is None or s["id"] in answer
            tops = {(s.get("in") or [None])[0] for s in steps}
            if len(tops) == 1 and None not in tops:
                top = tops.pop()
                c = next(c for c in tr.get("calls") or [] if c["id"] == top)
                if any(made(s) for s in steps):
                    calls.add(c["name"])
            elif len(steps) == 1 and made(steps[0]):
                rules.add(steps[0]["rule"])
        votes[form].append((calls, rules))
    by_call, by_rule = collections.defaultdict(set), collections.defaultdict(set)
    for form, vs in votes.items():
        for name in set.intersection(*(v[0] for v in vs)):
            by_call[name].add(form)
        for rule in set.intersection(*(v[1] for v in vs)):
            by_rule[rule].add(form)
    return by_call, by_rule


def picks(tr, givens, base):
    """The steps of a solution that only pick out, among what the problem gives, what its answer states (P:
    picking one out of many is a skill of its own only when it needs something beyond the skills it uses). A
    solution picks when its answer states only givens, or values chosen from among them: a step at the solution's
    own level whose result is one of the given values and which only the answer reads. Its picking steps are
    those chosen values and its own-level steps whose result no later step reads, which only decide what the
    answer states. Marks them `pick`; a solution whose answer states something it made picks nothing."""
    steps = tr["steps"]
    last = steps[-1]
    if last["rule"] not in base or not last.get("inputs"):
        return
    vals = set()

    def walk(v):
        vals.add(json.dumps(v, sort_keys=True))
        if isinstance(v, dict):
            for x in v.values():
                walk(x)
        elif isinstance(v, list):
            for x in v:
                walk(x)
    walk(givens or {})
    read = collections.Counter(r.split("#")[0][5:] for x in steps[:-1] for r in x.get("inputs") or []
                               if r.startswith("step:"))
    byid = {x.get("id"): x for x in steps}
    chosen = []
    for r in last["inputs"]:
        if r.startswith("given:"):
            continue
        x = byid.get(r.split("#")[0][5:]) if r.startswith("step:") else None
        if (x is None or x.get("in") or read[x.get("id")] or x["rule"] in base
                or json.dumps(x.get("result"), sort_keys=True) not in vals
                or not any(i.startswith("given:") for i in x.get("inputs") or [])):
            return
        chosen.append(x)
    for x in chosen + [x for x in steps[:-1] if not x.get("in") and not read[x.get("id")] and x["rule"] not in base]:
        x["pick"] = True


def bare(F):
    """A skill key's form without the method it records (skill_of)."""
    return F[:4] if isinstance(F, tuple) and len(F) > 4 and isinstance(F[4], tuple) and F[4][:1] == ("by",) else F


def method_of(F):
    """The method a skill key's form records: "first" (the usual method) where it records none."""
    return F[4][1] if bare(F) is not F else "first"


def pick(forms, size):
    """The form a call or rule stands for where it is the whole solution of several: the one with most
    collected problems, then the first by name, so the choice is reproducible."""
    return sorted(forms, key=lambda f: (-size.get(f, 0), f))[0]


def skill_of(form, steps, tree, c, by_call, by_rule, base, reg, where, size, quirk, canon=None):
    """The skill a region of a trace is a solution of: (form, the skills its steps use). `steps` are the
    region's steps, c the call it is (None: the whole problem). Registers what each skill's solutions hold.
    `canon` maps a form solved more than one way to the one skill a step that uses it as a whole uses: the choice
    between its ways where that is a skill, otherwise its most used way (P "The graph")."""
    canon = canon or {}
    used, own, kids = set(), [], {}
    inline = {c}
    for s in steps:
        chain = tree.inner(s, c)
        # a call that is the whole solution of some forms is one skill, whichever of them asks for it (P: problems
        # that ask different questions or write what they give differently are one skill when one method answers
        # them all); its steps are the skill of the form it stands for, and are this form's own only where this
        # form is that one
        d = next((x for x in chain if tree.calls[x]["name"] in by_call
                  and pick(by_call[tree.calls[x]["name"]], size) != form), None) if chain else None
        if d is not None:
            kids.setdefault(d, []).append(s)
            continue
        inline.update(chain or ())
        if s["rule"] in base or s.get("base") or s.get("pick") or s["rule"] in quirk:
            continue
        g = by_rule.get(s["rule"])
        if g and pick(g, size) != form:
            gf = pick(g, size)
            k = (gf, frozenset())
            reg[k]["own"] += 1
            reg[k]["rules"].add(s["rule"])
            used.add(k)
        else:
            own.append(s)
    for d, ss in kids.items():
        gf = pick(by_call[tree.calls[d]["name"]], size)
        ck = skill_of(gf, ss, tree, d, by_call, by_rule, base, reg, where, size, quirk, canon)
        used.add(canon.get(gf, ck))
    # the method this region takes: what the solution writer recorded on its own calls (on the trace, outside
    # every call), its usual method where nothing is recorded
    taken = sorted({m for x in inline for m in (tree.taken if x is None else tree.calls[x].get("method") or [])})
    k = (form + ((("by", " and ".join(taken)),) if taken else ()), frozenset(used))
    reg[k]["own"] += len(own)
    reg[k]["rules"].update(s["rule"] for s in own)
    reg[k]["where"].add(where)
    if getattr(skill_of, "log", None) is not None:
        # every level's own steps, for a reader that needs each occurrence of a skill (Classifier.sort)
        skill_of.log.append((k, frozenset(s["rule"] for s in own)))
    return k


# ---------------------------------------------------------------- the graph

def build(fams, items, P, subject="?"):
    base = set(P.BASE)
    errs = []
    unsolved = sorted(i for i, q in items.items() if outside(q) and not q.get("traces"))
    if unsolved:
        errs.append(f"{len(unsolved)} collected problems have no stored worked solution; an edge is drawn only once "
                    f"every collected problem is solved (step 4)")
    unknown = sorted({q["family"] for q in items.values() if outside(q) and q["family"] not in fams})
    if unknown:
        errs.append(f"families with no statement in families.json: {unknown}")
    if errs:
        raise DagError(errs)
    by_call, by_rule = mapping(fams, items, P)
    for q in items.values():
        for tr in q.get("traces") or []:
            picks(tr, q.get("givens"), base)
    size = collections.Counter(form_of(fams[q["family"]]) for q in items.values() if outside(q))
    # a step only one collected problem needs is that problem's quirk, unless the material asks for its result
    # in its own right (P "A skill isn't one problem's quirk"): its rule is a form's whole solution
    seen = collections.defaultdict(set)
    for i, q in items.items():
        if outside(q):
            for tr in q["traces"]:
                for s in tr["steps"]:
                    if not s.get("base"):
                        seen[s["rule"]].add(i)
    quirk = {r for r, qs in seen.items() if len(qs) == 1 and r not in by_rule and r not in base}
    def solve_pass(canon):
        reg = collections.defaultdict(lambda: {"own": 0, "rules": set(), "where": set()})
        ways = collections.defaultdict(dict)        # form -> {problem: set of skill keys, one per way}
        for i, q in sorted(items.items()):
            if not outside(q):
                continue
            form = form_of(fams[q["family"]])
            ways[form][i] = {skill_of(form, tr["steps"], Tree(tr), None, by_call, by_rule, base, reg, i, size, quirk, canon)
                             for tr in q["traces"]}
        return reg, ways

    def resolver(practice):
        def resolve(k, seen=()):
            if k not in practice:
                return {k}
            if k in seen:
                return set()
            return set().union(*[resolve(u, seen + (k,)) for u in k[1]]) if k[1] else set()
        return resolve

    def choice_forms(ways, resolve):
        """Forms where choosing between ways is a skill: one problem solved with different sets of skills, and
        another problem of the form solved with just one of them (P "The graph")."""
        out = {}
        for form, per in ways.items():
            sets = {i: {frozenset(resolve(k)) for k in ks} for i, ks in per.items()}
            multi = [ss for ss in sets.values() if len(ss) > 1]
            if not multi:
                continue
            options = set().union(*multi)
            if any(len(ss) == 1 and ss <= options for ss in sets.values()):
                out[form] = options
        return out

    # a step that uses a form solved more than one way uses the choice between them where that is a skill, and
    # otherwise its way used most; worked out again until it settles, since a form's ways depend on what its
    # steps use
    canon = {}
    for _ in range(10):
        reg, ways = solve_pass(canon)
        practice = {k for k, r in reg.items() if r["own"] == 0}
        resolve = resolver(practice)
        chosen = choice_forms(ways, resolve)
        nxt = {}
        for form in {bare(k[0]) for k in reg if k[0] not in (None,)}:
            keys = [k for k in reg if bare(k[0]) == form and k not in practice]
            if form in chosen:
                nxt[form] = ("choose", form)
            elif len(keys) > 1:
                nxt[form] = sorted(keys, key=lambda k: (-len(reg[k]["where"]), sorted(map(str, k[1]))))[0]
        if nxt == canon:
            break
        canon = nxt
    else:
        raise DagError(["the ways of solving some forms do not settle: a call's skill depends on its caller's"])

    # methods (P "Find skills by solving problems"): problems that differ only in what they give and are solved by
    # the same method are one skill, whatever steps what they give calls for. Each solution's method is the one
    # the solution writer recorded where it took it (skill_of), so a choice made inside a step that uses another
    # skill is that skill's method, not this one's.
    # a case is a skill of its own only where the sources teach its extra step separately and set exercises just
    # for it: the material's verdict per case, declared in productions.py (CASES), from a reader of the sources who
    # reports only verdicts. Every other case stays inside its skill.
    ffam = collections.defaultdict(list)
    for fid, f in sorted(fams.items()):
        ffam[form_of(f)].append(fid)

    def fname(F):
        F = bare(F)
        return ffam[F][0] if ffam.get(F) else str(F[0])

    def uforms(k):
        return {u[1] if u[0] == "choose" else u[0] for u in k[1]}
    cases_decl = getattr(P, "CASES", {}) or {}
    merge = {}
    for k in reg:
        sep = sorted(fname(X) for X in uforms(k) if cases_decl.get(f"{fname(k[0])} | {fname(X)}") == "separate")
        merge[k] = (bare(k[0]), method_of(k[0])) + ((tuple(sep),) if sep else ())
    sreg = collections.defaultdict(lambda: {"own": 0, "rules": set(), "where": set()})
    members = collections.defaultdict(list)
    for k, r in reg.items():
        M = merge[k]
        members[M].append(k)
        sreg[M]["own"] += r["own"]
        sreg[M]["rules"] |= r["rules"]
        sreg[M]["where"] |= r["where"]
    # the cases awaiting the material's verdict: within one skill, a form some cases' solutions use and others' don't
    candidates = []
    for M, ks in sorted(members.items(), key=lambda x: str(x[0])):
        if len(ks) < 2:
            continue
        allf = set().union(*[uforms(k) for k in ks])
        always = set.intersection(*[uforms(k) for k in ks])
        for X in sorted(allf - always, key=fname):
            key = f"{fname(M[0])} | {fname(X)}"
            if key in cases_decl:
                continue
            inc = sorted(set().union(*[reg[k]["where"] for k in ks if X in uforms(k)]))
            exc = sorted(set().union(*[reg[k]["where"] for k in ks if X not in uforms(k)]) - set(inc))
            candidates.append({"case": key, "skill_families": ffam.get(M[0], []), "extra_step_families": ffam.get(X, []),
                               "problems_with_the_step": inc, "problems_without_it": exc})
    # one case per key: a form's case is the same whichever method solves it, so its verdict covers every method
    merged = {}
    for c in candidates:
        m = merged.setdefault(c["case"], {**c, "problems_with_the_step": set(), "problems_without_it": set()})
        m["problems_with_the_step"] |= set(c["problems_with_the_step"])
        m["problems_without_it"] |= set(c["problems_without_it"])
    for m in merged.values():
        m["problems_without_it"] = sorted(m["problems_without_it"] - m["problems_with_the_step"])
        m["problems_with_the_step"] = sorted(m["problems_with_the_step"])
    # a step every problem's solutions can use is no case: a case is a step some problems need and others don't
    build.candidates = [m for m in merged.values() if m["problems_without_it"]]
    # choosing between methods (P "The graph"): a problem solved by more than one method, and another problem of
    # the same form solved by just one of them
    choice2 = {}
    for form, per in ways.items():
        sets = [{merge[k] for k in ks} for ks in per.values()]
        multi = [x for x in sets if len(x) > 1]
        if multi:
            opts = set().union(*multi)
            if any(len(x) == 1 and x <= opts for x in sets):
                choice2[form] = opts
    most = {}
    for M in sorted(sreg, key=lambda M: (-len(sreg[M]["where"]), M[1] != "first", M[1])):
        most.setdefault(M[0], M)

    def mapu(u):
        F = u[1] if u[0] == "choose" else u[0]
        if F in choice2:
            return ("choose", F)
        return most[F] if u[0] == "choose" else merge[u]
    # an edge only where doing the skill always involves the other (P "Edges come from the same solutions"): what
    # every case's solutions use
    # a form whose solution has no step of its own is practice of the skills it uses
    practice = {M for M, r in sreg.items() if r["own"] == 0}

    def uses(u, seen=()):
        """What one use of a form stands for: its skill, or where the form is practice, the skills that this use's
        own solution used. Never what the practice form's other cases use: a practice form whose small cases are
        base (adding partial products under a thousand) would otherwise lose, for every caller, the skill its
        larger cases use (adding them above a thousand)."""
        M = mapu(u)
        if M[0] == "choose" or M not in practice or u[0] == "choose" or u in seen:
            return {M}
        return set().union(*[uses(w, seen + (u,)) for w in u[1]]) if u[1] else set()
    used = {M: set.intersection(*[set().union(set(), *[uses(u) for u in k[1]]) for k in ks]) - {M} for M, ks in members.items()}
    # what some of a skill's cases use and others don't: no edge, but those problems need it (the cases' steps)
    used_any = {M: set().union(*[uses(u) for k in ks for u in k[1]]) - {M} for M, ks in members.items()}

    def resolve(M, seen=()):
        if M[0] == "choose" or M not in practice:
            return {M}
        if M in seen:
            return set()
        return set().union(*[resolve(u, seen + (M,)) for u in used[M]]) if used[M] else set()
    reg_keys = list(merge)
    reg = sreg
    skills = sorted((M for M in sreg if M not in practice), key=lambda M: (M[0], M[1] != "first", M[1]))

    # names: what a skill takes in and produces (P "The graph"), never a family's id or wording, which describe
    # collected problems and stay on the skill side (procedure/tasks.md, "What crosses between them")
    form_fams = collections.defaultdict(list)
    for fid, f in sorted(fams.items()):
        form_fams[form_of(f)].append(fid)
    by_form = collections.defaultdict(list)
    for k in skills:
        by_form[k[0]].append(k)
    # a form that stands for a call (the call is the whole solution of several forms, and this is the one their
    # skill is filed under) is named by the call: the method that skill is, as the solution writer names it,
    # since the form chosen to stand for it may ask something narrower
    call_of = collections.defaultdict(list)
    for nm, fs in sorted(by_call.items()):
        call_of[pick(fs, size)].append(nm)

    def base_stem(form):
        if call_of.get(form):
            return " or ".join(call_of[form])
        return f"{form[0]}({', '.join(form[1])})"

    def kinds(v, out):
        """Every notation a given's statement names, at any depth."""
        if isinstance(v, str):
            try:
                w = json.loads(v)
            except ValueError:
                out.add(v)
                return out
            return kinds(w, out) if w != v else out.add(v) or out
        for x in (v.values() if isinstance(v, dict) else v if isinstance(v, list) else ()):
            kinds(x, out)
        return out

    def notation(form):
        hyp_not = json.loads(form[2])
        # the kinds of number or text written; "list" and "table" are how givens are grouped, not a notation
        return {g: "+".join(sorted(kinds(w, set()) - {"list", "table"})) for g, w in sorted((hyp_not[1] or {}).items())}
    same_stem = collections.defaultdict(list)
    for f in set(by_form) | set(choice2):
        same_stem[base_stem(f)].append(f)

    def stem(form):
        """checker(givens) (P "The graph": what it takes in and what it produces); forms of one question that
        write their givens in different notations are told apart by those notations, named, so an id stays the
        same from build to build and reads as what it is. Never a family's id or wording."""
        t = base_stem(form)
        sib = same_stem[t]
        if len(sib) == 1:
            return t
        mine = notation(form)
        differ = [g for g in mine if len({json.dumps(notation(f).get(g)) for f in sib}) > 1]
        tag = ", ".join(f"{g} {mine[g]}" for g in differ)
        if tag and sum(1 for f in sib if notation(f) == mine) == 1:
            return f"{t} with {tag}"
        # the same notations: what is left to tell them apart is the relations they give or the goal they ask for
        return f"{t} with {tag + '; ' if tag else ''}{hashlib.sha256((form[2] + form[3]).encode()).hexdigest()[:6]}"

    def name(k):
        """A skill's id: its form's, then the method it takes where that is not the usual one, then the case the
        material teaches separately (P "Find skills by solving problems"), each named."""
        out = stem(k[0])
        if k[1] != "first":
            out += f" by {k[1]}"
        if len(k) > 2:
            out += " needing " + " and ".join(base_stem(form_of(fams[X])) for X in k[2])
        return out
    ids = {k: name(k) for k in skills}
    clash = [v for v, c in collections.Counter(ids.values()).items() if c > 1]
    if clash:
        raise DagError([f"skills with one name: {clash}"])

    # choosing between ways
    choices = {}
    for form, options in choice2.items():
        cid = f"choose:{stem(form)}"
        ids[("choose", form)] = cid
        choices[cid] = {ids[x] for o in options for x in resolve(o) if x in ids}
    pred = {cid: set(v) for cid, v in choices.items()}
    pred_any = {cid: set(v) for cid, v in choices.items()}
    for k in skills:
        p = set()
        for u in used[k]:
            p |= resolve(u)
        p.discard(k)
        pred[ids[k]] = {ids[u] for u in p}
        pa = set()
        for u in used_any[k]:
            pa |= resolve(u)
        pred_any[ids[k]] = {ids[u] for u in pa if u in ids} - {ids[k]}

    # one method, whatever the question (P "Find skills by solving problems"). Skills are joined in two passes.
    sid = {ids[k]: k for k in skills}
    inv = {v: k for k, v in ids.items()}

    def fname_id(v):
        k = inv[v]
        return fname(k[1] if k[0] == "choose" else k[0])
    rules = {v: set(reg[k]["rules"]) for v, k in sid.items()}
    # 1. The same question asked with its givens written differently (one checker, forms that differ in notation,
    # relations or goal), solved by the same method: where one skill's solutions do all another's do (its own
    # rules and the skills it uses) and more, the more is what its givens call for, so the two are cases of one
    # skill. What every member uses is the joined skill's; the rest are its cases, each awaiting the material's
    # verdict (CASES) like a case inside one form, and a member whose extra is taught separately stays apart.
    def sig(v):
        return {("r", x) for x in rules[v]} | {("s", u) for u in pred[v]}

    def joined(vs):
        up = {v: v for v in vs}

        def find(v):
            while up[v] != v:
                v = up[v]
            return v
        vs = sorted(vs)
        for i, v in enumerate(vs):
            for w in vs[i + 1:]:
                kv, kw = sid[v], sid[w]
                if kv[0] != kw[0] and kv[0][0] == kw[0][0] and kv[1] == kw[1] and (sig(v) <= sig(w) or sig(w) <= sig(v)):
                    up[find(w)] = find(v)
        out = collections.defaultdict(set)
        for v in vs:
            out[find(v)].add(v)
        return list(out.values())
    pending = {}
    final, todo = [], joined(set(sid))
    while todo:
        g = todo.pop()
        if len(g) == 1:
            final.append(g)
            continue
        core = set.intersection(*[pred[v] for v in g])
        # a member split from its form's other cases by the material's verdict ("separate") is a skill of its own,
        # whatever the skills it uses look like once its extra step is resolved (the extra step's form can be practice)
        apart = {v for v in g if len(sid[v]) > 2}
        for v in sorted(g):
            for X in sorted(pred[v] - core):
                key = f"{fname_id(v)} | {fname_id(X)}"
                if cases_decl.get(key) == "separate":
                    apart.add(v)
                elif key not in cases_decl:
                    c = pending.setdefault(key, {"case": key, "skill_families": sorted({f for w in g for f in ffam.get(sid[w][0], [])}),
                                                 "extra_step_families": ffam.get(inv[X][1] if inv[X][0] == "choose" else inv[X][0], []),
                                                 "problems_with_the_step": set(), "problems_without_it": set()})
                    c["problems_with_the_step"] |= reg[sid[v]]["where"]
                    c["problems_without_it"] |= set().union(*[reg[sid[w]]["where"] for w in g if X not in pred[w]])
        if not apart:
            final.append(g)
            continue
        if g - apart:
            todo.append(g - apart)
        again = joined(apart)
        todo += [{v} for v in apart] if len(again) == 1 and again[0] == g else again
    for c in pending.values():
        c["problems_without_it"] = sorted(c["problems_without_it"] - c["problems_with_the_step"])
        c["problems_with_the_step"] = sorted(c["problems_with_the_step"])
    # one entry per key: a key already listed inside one form gains these problems
    listed = {c["case"]: c for c in build.candidates}
    for c in pending.values():
        if not c["problems_without_it"]:
            continue
        if c["case"] in listed:
            m = listed[c["case"]]
            m["problems_with_the_step"] = sorted(set(m["problems_with_the_step"]) | set(c["problems_with_the_step"]))
            m["problems_without_it"] = sorted((set(m["problems_without_it"]) | set(c["problems_without_it"])) - set(m["problems_with_the_step"]))
        else:
            build.candidates.append(c)
    rep = {}
    for g in final:
        r = sorted(g, key=lambda v: (-len(reg[sid[v]]["where"]), v))[0]
        for v in g:
            rep[v] = r
    rep.update({cid: cid for cid in choices})
    together = collections.defaultdict(list)
    for v, r in rep.items():
        together[r].append(v)
    pred_any = {r: {rep[u] for v in vs for u in pred_any[v]} - {r} for r, vs in together.items()}
    pred = {r: {rep[u] for u in set.intersection(*[pred[v] for v in vs])} - {r} for r, vs in together.items()}
    rules = {r: set().union(*[rules[v] for v in vs]) for r, vs in together.items() if r in sid}
    # 2. Different questions answered by the same method: skills of different questions whose solutions have the
    # same own steps and use the same skills are one skill, worked out as the coarsest grouping where members
    # agree on their own rules and on the groups of the skills they use.
    cls = {v: (frozenset(rules[v]),) if v in rules else ("choose", v) for v in together}
    while True:
        nxt = {v: (c[0], frozenset(cls[u] for u in pred[v])) if v in rules else c for v, c in cls.items()}
        if len(set(nxt.values())) == len(set(cls.values())):
            break
        cls = nxt
    groups = collections.defaultdict(list)
    for v in sorted(cls):
        groups[cls[v]].append(v)
    rep2 = {}
    for g in groups.values():
        r = sorted(g, key=lambda v: (v not in rules, -sum(len(reg[sid[w]]["where"]) for w in together[v]) if v in rules else 0, v))[0]
        for v in g:
            rep2[v] = r
    t2 = collections.defaultdict(list)
    for v, r in rep2.items():
        t2[r] += together[v]
    pred = {r: {rep2[u] for v in t2[r] if v in together for u in pred[v]} - {r} for r in t2}
    pred_any = {r: {rep2[u] for v in t2[r] if v in together for u in pred_any[v]} - {r} for r in t2}
    together = t2
    choices = {cid: {rep2[rep[x]] for x in xs} for cid, xs in choices.items()}
    # one problem's quirk (P "A skill isn't one problem's quirk"): a skill only one collected problem has, and no
    # other skill uses, needs its own steps for that one problem alone, so they are a skill of the subject only where the material teaches that
    # kind of problem in its own right. The material's verdict per skill, "own" or "quirk", is declared in
    # productions.py (QUIRKS) by a reader of the sources; a skill still awaiting one is listed in quirks.json and
    # stays. A quirk's own steps are left out, and what used it uses the skills it used.
    quirks_decl = getattr(P, "QUIRKS", {}) or {}

    def qname(k):
        return fname(k[0]) + ("" if k[1] == "first" else f" by {k[1]}")
    # a skill other skills use has its steps needed by their problems too, so only an unused one can be a quirk
    used_by_others = set().union(*pred_any.values(), *choices.values())
    lone = {v: sid[v] for v, vs in together.items() if v in sid and v not in used_by_others
            and len(set().union(*[reg[sid[w]]["where"] for w in vs])) == 1}
    dropped = {v for v, k in lone.items() if quirks_decl.get(qname(k)) == "quirk"}
    build.quirks = [{"skill": qname(k), "families": ffam.get(k[0], []), "problem": sorted(reg[k]["where"])[0]}
                    for v, k in sorted(lone.items()) if qname(k) not in quirks_decl]

    def spliced(us, seen=()):
        out = set()
        for u in us:
            out |= spliced(pred[u], seen + (u,)) if u in dropped and u not in seen else ({u} if u not in dropped else set())
        return out
    pred_whole = {v: set(p) for v, p in pred.items()}
    choices = {cid: spliced(xs) for cid, xs in choices.items()}
    pred = {v: spliced(p) - {v} for v, p in pred.items() if v not in dropped}
    pred_any = {v: spliced(p) - {v} for v, p in pred_any.items() if v not in dropped}
    # a skill that uses itself, directly or through the choice among its own methods, uses nothing new there
    pred_any = {v: {u for u in p if not (u in choices and v in choices[u])} for v, p in pred_any.items()}
    pred = {v: {u for u in p if not (u in choices and v in choices[u])} for v, p in pred.items()}
    together = {v: vs for v, vs in together.items() if v not in dropped}

    try:
        topo = list(graphlib.TopologicalSorter({v: sorted(p) for v, p in pred.items()}).static_order())
    except graphlib.CycleError as e:
        raise DagError([f"cycle among skills: {e.args[1]}; a solution's calls are wired wrong"])
    closure = {}
    for v in topo:
        c = set()
        for u in pred[v]:
            c |= {u} | closure[u]
        closure[v] = c
    reduced = {v: sorted(u for u in pred[v] if not any(u in closure[w] for w in pred[v] if w != u)) for v in topo}

    def title(k):
        sibs = by_form[k[0]]
        if len(sibs) == 1:
            return ids[k]
        return f"{ids[k]}: " + ("the first method" if k[1] == "first" else f"by {k[1]}")
    key_of = {v: k for k, v in ids.items()}
    nodes, forms_out = [], {}
    for v in topo:
        if v in choices:
            F = inv[v][1]
            nodes.append({"id": v, "title": f"choose how to solve {v.split(':', 1)[1]}", "newUnit": v,
                          "composite": False, "prereqs": reduced[v], "components": [v], "takes": list(F[1]), "produces": F[0]})
            # the choice's problems are its form's: one of them is solved by either way
            forms_out[v] = {"families": ffam.get(F, []), "problems": sorted(ways[F])}
            continue
        k = key_of[v]
        ks = [key_of[w] for w in sorted(together[v])]
        where = set().union(*[reg[x]["where"] for x in ks])
        nodes.append({"id": v, "title": title(k), "newUnit": v, "composite": False, "prereqs": reduced[v],
                      "components": [v], "takes": list(k[0][1]), "produces": k[0][0],
                      "own_rules": sorted(set().union(*[reg[x]["rules"] for x in ks])), "problems": len(where),
                      **({"same_method_as": [w for w in sorted(together[v]) if w != v]} if len(ks) > 1 else {}),
                      **({"case_uses": sorted(pred_any[v] - pred[v])} if pred_any[v] - pred[v] else {})})
        forms_out[v] = {"families": sorted({f for x in ks for f in form_fams.get(x[0], [])}), "problems": sorted(where)}
    n_out = sum(outside(q) for q in items.values())
    notes = [f"{len(nodes)} skills from {n_out} collected problems of {len({form_of(fams[q['family']]) for q in items.values() if outside(q)})} forms; "
             f"{sum(len(pred[v]) for v in topo)} edges where a skill's solutions use another, "
             f"{sum(len(r) for r in reduced.values())} after transitive reduction (P steps 3-4)",
             f"{sum(len(vs) - 1 for vs in together.values() if len(vs) > 1)} skills joined into others solved by the same method",
             f"{len(dropped)} one-problem skills left out as quirks; {len(build.quirks)} one-problem skills await the material's verdict",
             f"{len(practice)} form-and-method pairs are practice of the skills they use, not skills",
             f"steps left out as one problem's quirk: {sorted(quirk)}",
             f"calls that are a form's whole solution: {sorted(by_call)}",
             f"rules that are a form's whole solution: {sorted(by_rule)}"]
    # what sorting one more solved problem takes: the same steps, kept as data (Classifier)
    node_forms = {v: list(x["families"]) for v, x in forms_out.items()}
    build.classifier = Classifier(
        base=base, by_call=dict(by_call), by_rule=dict(by_rule), size=dict(size), quirk=quirk, canon=canon,
        merge=merge, cases_decl=dict(cases_decl), ffam=dict(ffam),
        practice=practice, used=used, own={M: r["own"] for M, r in sreg.items()}, choice2=set(choice2), most=most,
        ids=ids, rep=rep, rep2=rep2, dropped=dropped, pred_whole=pred_whole, nodes={n["id"] for n in nodes},
        node_families=node_forms, choice_form={cid: inv[cid][1] for cid in choices})
    return {"schema": SCHEMA, "subject": subject, "build": "procedure/dag.py (P \"The procedure\", steps 3-4)",
            "base": sorted(base), "nodes": nodes, "notes": notes}, forms_out


# ---------------------------------------------------------------- one more solved problem, sorted as the graph's were

class Classifier:
    """Sorts one more solved problem by the same steps that sorted the collected ones (build): for each of its
    worked solutions, the skill it is a problem of and the skills it uses, by the graph built from the collected
    problems alone, so a problem written later never changes the graph. Plain data, so it can be stored."""

    def __init__(self, **kw):
        self.__dict__.update(kw)

    def fname(self, F):
        F = bare(F)
        return self.ffam[F][0] if self.ffam.get(F) else str(F[0])

    def merged(self, k):
        """The skill key (form, method[, separate cases]) a solution key belongs to (build's `merge`)."""
        if k in self.merge:
            return self.merge[k]
        sep = sorted(self.fname(X) for X in {u[1] if u[0] == "choose" else u[0] for u in k[1]}
                     if self.cases_decl.get(f"{self.fname(k[0])} | {self.fname(X)}") == "separate")
        return (bare(k[0]), method_of(k[0])) + ((tuple(sep),) if sep else ())

    def mapu(self, u):
        F = u[1] if u[0] == "choose" else u[0]
        if F in self.choice2:
            return ("choose", F)
        if u[0] == "choose":
            return self.most.get(F)
        return self.merged(u)

    def resolve(self, M, seen=()):
        if M is None:
            return {None}
        if M[0] == "choose" or M not in self.practice:
            return {M}
        if M in seen:
            return set()
        return set().union(*[self.resolve(u, seen + (M,)) for u in self.used.get(M, ())]) if self.used.get(M) else set()

    def node(self, M):
        """The graph's node a skill key ends in after the joins, or None where it is none (a way of solving the
        collected problems never used, or a quirk left out)."""
        v = self.ids.get(M)
        if v is None:
            return None
        r = self.rep2.get(self.rep.get(v, v), self.rep.get(v, v))
        return None if r in self.dropped else r

    def spliced(self, us, seen=()):
        out = set()
        for u in us:
            if u in self.dropped:
                if u not in seen:
                    out |= self.spliced(self.pred_whole.get(u, ()), seen + (u,))
            else:
                out.add(u)
        return out

    def uses_of(self, k):
        """The graph's nodes a solution key uses, and what in it no skill covers."""
        uses, unknown = set(), []
        for u in k[1]:
            for x in self.resolve(self.mapu(u)):
                y = self.node(x) if x is not None else None
                if y is None and (x is None or x not in self.ids or self.ids[x] not in self.dropped):
                    unknown.append(f"a way of solving {(u[1] if u[0] == 'choose' else u[0])[0]} no collected problem uses")
                elif y is not None:
                    uses.add(y)
        return self.spliced(uses), unknown

    def sort(self, family, traces, givens=None):
        """[{"skill": node or None, "uses": [nodes], "own": [its own steps' rules], "practice": bool, "unknown":
        [what no skill covers], "inside": [{"skill", "own", "uses"} for every skill a step of it uses as a whole,
        at any depth]}] for each worked solution of a problem of `family` (a family as families.json states one:
        checker, givens, notation), in the order given."""
        form = form_of(family)
        out = []
        for tr in traces:
            picks(tr, givens, self.base)
            scratch = collections.defaultdict(lambda: {"own": 0, "rules": set(), "where": set()})
            skill_of.log = []
            try:
                k = skill_of(form, tr["steps"], Tree(tr), None, self.by_call, self.by_rule, self.base, scratch, "new",
                             self.size, self.quirk, self.canon)
                log = skill_of.log
            finally:
                skill_of.log = None
            uses, unknown = self.uses_of(k)
            # a form and method is a skill or practice as a whole (build: its solutions' own steps summed)
            M = self.merged(k)
            skill = None if M in self.practice else self.node(M)
            if skill is None and M not in self.practice and M not in self.ids and scratch[k]["own"]:
                unknown.append("its own steps are a way of solving its form that no collected problem uses")
            inside = []
            for kk, rules in log[:-1]:
                MM = self.merged(kk)
                y = None if MM in self.practice else self.node(MM)
                if y is not None:
                    inside.append({"skill": y, "own": sorted(rules), "uses": sorted(self.uses_of(kk)[0] - {y})})
            out.append({"skill": skill, "uses": sorted(uses - {skill}), "own": sorted(log[-1][1]),
                        "practice": skill is None and not unknown, "unknown": unknown, "form": form, "inside": inside})
        return out

def run(subject):
    subject = pathlib.Path(subject)
    from guard import require_procedure_p
    require_procedure_p(subject)
    proc = subject / "procedure"
    P = construct.signature(proc)
    fams, items = load(proc)
    dag, forms = build(fams, items, P, subject.resolve().name)
    # what the subject assumes every player can already do (P "Where the graph starts"), by name: the collected
    # base list, which the skill side may read (procedure/tasks.md)
    listed = proc / "domain" / "collect" / "base.json"
    if listed.exists():
        dag["assumed"] = [b["id"] for b in json.loads(listed.read_text())]
    # what a player sees a skill called: written for each skill by its id (titles.json), since an id names a
    # skill for the tools; a skill none is written for yet shows its id
    named = subject / "titles.json"
    titles = json.loads(named.read_text()) if named.exists() else {}
    for n in dag["nodes"]:
        n["title"] = titles.get(n["id"], n["title"])
    stale = sorted(set(titles) - {n["id"] for n in dag["nodes"]})
    if stale:
        dag["notes"].append(f"titles written for skills the graph no longer has: {stale}")
    (subject / "dag.json").write_text(json.dumps(dag, indent=1, ensure_ascii=False) + "\n")
    # which collected families and problems each skill was found from: the skill side's own record, never
    # read by the making side (procedure/tasks.md)
    (proc / "skill_forms.json").write_text(json.dumps(forms, indent=1, ensure_ascii=False) + "\n")
    # the cases awaiting the material's verdict (productions.py CASES): read by the reader of the sources
    (proc / "cases.json").write_text(json.dumps(getattr(build, "candidates", []), indent=1, ensure_ascii=False) + "\n")
    # the skills only one collected problem has, awaiting the material's verdict (productions.py QUIRKS)
    (proc / "quirks.json").write_text(json.dumps(getattr(build, "quirks", []), indent=1, ensure_ascii=False) + "\n")
    return dag


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    try:
        d = run(sys.argv[1])
        print(f"dag: {len(d['nodes'])} skills, {sum(len(n['prereqs']) for n in d['nodes'])} covering edges")
    except DagError as e:
        errs = e.args[0]
        print(f"dag: refused, {len(errs)} findings:", file=sys.stderr)
        for x in errs:
            print("  -", x, file=sys.stderr)
        sys.exit(1)
