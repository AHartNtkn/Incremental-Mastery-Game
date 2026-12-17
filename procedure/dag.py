"""The skill graph from the divided and labelled worked solutions (P steps 3 and 4).

    python3 procedure/dag.py content/<subject>

Reads, all on the skill side (procedure/solutions.py says how each is written):
  procedure/domain/collect/collected.json, procedure/divided/, procedure/labels.json,
  procedure/lookup/answers.json, procedure/domain/collect/base.json
Writes content/<subject>/dag.json (schema mastery-dag/3), procedure/skill_problems.json (each skill's
collected problems, which stay on the skill side) and procedure/hard_problem_requests.json (each form of a skill
whose collected problems don't show whether it needs a skill every other form uses, for step 1 to write a hard
problem of, naming the skill, the form, the steps its method takes and one worked solution of that form by
the method, but not the skill in question; the graph isn't finished while any is open) with
procedure/hard_problem_questions.json (which skill each request is about, for job 3 only). Every refusal is reported together, and nothing is written
on a refusal.

Job 3 labels each solution with the skill its method is, and each step with the skill it uses or the base
(P step 3, "Naming the skill each step uses"). From those labels this file applies the rules under P step 3:

- Which steps are skills. A step that decides which step comes next or what a step works on, and whose result no
  later step works on, belongs to the skill of the solution it is in. So does an internal step of a method whose
  skill isn't taught or practiced as a standalone skill of the subject: a collected outside problem solved by that
  skill shows that it is practiced on its own, and otherwise the lookup answers (procedure/lookup.py,
  "standalone"). So does a step labelled with the solution's own skill. These are the solution's own steps. Every
  other step that isn't base uses a skill.
- Problems that differ only in what they give. Solutions labelled with one skill are that skill's problems,
  whatever they give or ask. Variations that problems of one form call for stay in the skill when one hard problem
  can cover them all; job 3 records in labels.json `exclusive_cases` any that can't, and since P doesn't say how
  such a skill divides, the build refuses rather than guess.
- Different methods and different questions. Each method is its own skill, since job 3 labels each method with
  its own skill, counting the other skills a solution uses by the question each answers. Choosing between two
  methods that solve one problem is a skill of its own only where another problem of the same form (labels.json
  forms) can be solved with just one of them (its collected solutions and labels.json solvable). A problem whose
  solutions use only one other skill, with no step of their own, has an answer fixed by that skill's results, so it
  belongs to that skill. A step labelled "gather" (gathering, counting or ordering one skill's results on several
  inputs) is no step of its own (P step 3, "Different methods and different questions").
- When a combination is its own skill. A skill whose solutions have no step of their own is made only of other
  skills. It is a skill when which skill comes next differs between its solutions of one form; when every solution
  of each form has the same shape it is practice of them, not a skill, and a step using it uses what all its
  solutions use.
- A skill isn't one problem's quirk. A skill only one collected problem needs is a skill only where the
  material teaches it in its own right (lookup "own_right", or "own_right_method" for one of several methods of a
  question, where what one problem alone uses is the method). Otherwise it is no skill, and its steps are left out.

and then step 4: skill A comes before skill B when B's method requires A: for every form of B's problems
(labels.json forms), some problem of that form needs A, since one hard problem covers every variation of a form. A
problem needs A when every solution of it by B's method uses A, starting from what it gives (a step that answers another problem is one use of that problem's
skill, never what made B's inputs in a larger problem). Only the steps that give B's result (labels.json
result_steps, else the answer) and the steps they work on count: what a solution goes on to do with B's result is
another skill used after B. A use only problems of some forms need is an extra of those
problems, listed on the node as `extras`, and adds no edge. A use of a result several methods produce needs the
method with the fewest skills before it. Edges implied by others are not drawn, and skills that come before each
other are refused with the problems behind each edge.
"""
import graphlib
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import lookup  # noqa: E402
import solutions  # noqa: E402

SCHEMA = "mastery-dag/3"


class DagError(Exception):
    pass


def own_steps(d, labels, key, standalone):
    """{step id: label} of a solution's own steps, and [labels] of the skills its other steps use."""
    sk = labels["solutions"][key]
    part = solutions.skill_part(labels, key, d)  # P step 4: only the steps from B's inputs to B's result
    read = {w for s in d["steps"] for w in s.get("works_on") or []}
    own, uses = {}, []
    for s in d["steps"]:
        if s["id"] not in part:
            continue
        lab = labels["steps"][f"{key}.{s['id']}"]
        if lab in ("base", "gather"):
            continue
        if (s.get("decides") and s["id"] not in read) or lab == sk or lab not in standalone:
            own[s["id"]] = lab
        else:
            uses.append(lab)
    return own, uses


def shape(d, kind_of):
    """A solution's shape: the kinds of its steps, and which kind works on which kind's result. kind_of(step id) is
    the step's kind, or None for a step that passes on what it works on (a base step, or one left out). Only what
    each step works on counts, never the order the solution lists its steps in: steps that don't depend on each
    other have no order between them. A step working on a step of its own kind adds nothing, so repeats of a step
    are one."""
    steps = {s["id"]: s for s in d["steps"]}
    memo = {}

    def kinds_into(x):
        """The kinds whose results reach input x (a step id or a given), through steps that pass theirs on."""
        if x not in steps:
            return frozenset()
        if x not in memo:
            memo[x] = frozenset()  # a step never works on itself; this only guards malformed input
            k = kind_of(x)
            memo[x] = frozenset({k}) if k is not None else frozenset().union(
                *[kinds_into(w) for w in steps[x].get("works_on") or []])
        return memo[x]
    kinds = {kind_of(x) for x in steps} - {None}
    uses = {(a, kind_of(x)) for x in steps if kind_of(x) is not None
            for w in steps[x].get("works_on") or [] for a in kinds_into(w) if a != kind_of(x)}
    return tuple(sorted(kinds)), tuple(sorted(uses))


def cycles(prereqs):
    """The sets of skills that come before each other: the graph's strongly connected components of two or more."""
    index, low, stack, on, out = {}, {}, [], set(), []

    def visit(v):
        index[v] = low[v] = len(index)
        stack.append(v); on.add(v)
        for w in prereqs.get(v, ()):
            if w not in index:
                visit(w)
                low[v] = min(low[v], low[w])
            elif w in on:
                low[v] = min(low[v], index[w])
        if low[v] == index[v]:
            comp = set()
            while True:
                w = stack.pop(); on.discard(w); comp.add(w)
                if w == v:
                    break
            if len(comp) > 1:
                out.append(comp)

    sys.setrecursionlimit(max(10000, sys.getrecursionlimit()))
    for v in sorted(prereqs):
        if v not in index:
            visit(v)
    return sorted(out, key=lambda c: sorted(c))


def build(collected, divided, labels, answers, base, collapse=True, rules=None):
    skills = labels["skills"]
    refusals = []
    qs = lookup.questions(collected, divided, labels)
    pending = sorted(q for q in qs if q not in answers)
    if pending:
        raise DagError(f"{len(pending)} lookup questions have no answer yet (procedure/lookup.py): " + ", ".join(pending))
    if any(labels.get("exclusive_cases") or {}):
        raise DagError("labels.json exclusive_cases lists variations no single hard problem covers: P makes them "
                       "separate skills but doesn't say which problems go to which, so this build stops there: "
                       + ", ".join(sorted(labels["exclusive_cases"])))

    def yes(kind, *parts):
        q = lookup.qid(kind, *parts)
        return answers[q] if q in answers else None

    standalone = set(lookup.settled_standalone(collected, labels)) | {sk for sk in skills if yes("standalone", sk)}
    # a question several methods answer (labels.json method_of): a step may use its result, by whichever method
    method_of = labels.get("method_of") or {}
    multi = lookup.multi_method_questions(labels)
    standalone |= {q for q in multi if any(m in standalone for m in multi[q])}

    base_ids = {f"base:{b['id']}" for b in base}

    def is_base(sk):
        """A skill of the base, or a method of one: never taught, never a node (P "Where the graph starts")."""
        return sk in base_ids or method_of.get(sk) in base_ids

    def question(sk):
        return method_of.get(sk, sk) if method_of.get(sk) in multi else sk

    split = {k: own_steps(divided[k], labels, k, standalone) for k in divided}

    # steps that recur together and do what a listed skill does are one step of that skill (P step 3, "Steps that
    # recur together"): a group of steps whose shape is the shape of another skill's method (from its own
    # solutions, made only of other skills)
    def kind_used(k):
        """A solution's step -> the question of the skill it uses, None for base and for its own steps."""
        own = split[k][0]
        return lambda x: (None if labels["steps"][f"{k}.{x}"] in ("base", "gather") or x in own
                          else question(labels["steps"][f"{k}.{x}"]))
    by_skill = {}
    for k, sk in labels["solutions"].items():
        by_skill.setdefault(sk, []).append(k)
    known = {}
    for sk, ks in by_skill.items():
        if all(not split[k][0] for k in ks):
            counts, per_form = {}, {}
            for k in ks:
                t = shape(divided[k], kind_used(k))
                counts[t] = counts.get(t, 0) + 1
                per_form.setdefault((labels.get("forms") or {}).get(k.split(".")[0]), set()).add(t)
            if not any(len(v) > 1 for v in per_form.values()):
                continue  # practice of the skills it uses, no skill to be one step of (P "When a combination ...")
            t = max(counts, key=lambda x: (counts[x], x))
            if len(t[0]) >= 2 and not is_base(sk):
                known.setdefault(t, sk)
    # a group is one step of S only where S doesn't itself rest on the solution's skill: the graph built without
    # these groups says which skills come before which
    after = {}
    if collapse and known:
        g0 = build(collected, divided, labels, answers, base, collapse=False, rules=rules)[0]
        pre = {n["id"]: set(n["prereqs"]) for n in g0["nodes"]}
        for n in g0["nodes"]:
            seen, todo = set(), list(pre[n["id"]])
            while todo:
                x = todo.pop()
                if x not in seen:
                    seen.add(x); todo.extend(pre.get(x, ()))
            after[n["id"]] = seen
    grouped = {}  # solution key -> [(skill, step ids)] for each group that is one step of a listed skill
    for k in (divided if collapse else ()):
        sk, kind = labels["solutions"][k], kind_used(k)
        feeds = {s["id"]: set(s.get("works_on") or []) for s in divided[k]["steps"]}
        cand = [x for x in feeds if kind(x) is not None]
        raw = {x for x in feeds if labels["steps"][f"{k}.{x}"] in ("base", "gather")}
        outside_use = lambda y, inside: y in divided[k]["answer"] or any(y in feeds[z] for z in feeds if z not in inside)
        taken = set()
        for t, s2 in sorted(known.items(), key=lambda x: (-len(x[0][0]), x[0])):
            if (s2 in (sk, question(sk)) or question(sk) in t[0] or sk in after.get(s2, ())
                    or any(m in after.get(s2, ()) for m in multi.get(question(sk), ()))):
                continue
            for v in cand:
                if v in taken or kind(v) not in t[0]:
                    continue
                # v and everything that went into it among the steps that use skills of S's method
                inside, todo = set(), [v]
                while todo:
                    x = todo.pop()
                    if x not in inside and x in cand and x not in taken and kind(x) in t[0]:
                        inside.add(x); todo.extend(feeds[x])
                if shape(divided[k], lambda x: kind(x) if x in inside else None) != t:
                    continue
                if inside == set(cand) and not split[k][0]:
                    continue  # the whole method: the same method as s2 (P "Different methods and different questions"), not a group
                if any(outside_use(y, inside) for y in inside - {v}):
                    continue  # a step besides the last gives a result of its own: the group gives more than s2 does
                if all(x.startswith("given:") or x in raw or x in inside for y in inside for x in feeds[y]):
                    grouped.setdefault(k, []).append((s2, sorted(inside)))
                    taken |= inside
    for k, gs in grouped.items():
        own, uses = split[k]
        drop = {x for _, ids in gs for x in ids}
        kept = [labels["steps"][f"{k}.{s['id']}"] for s in divided[k]["steps"]
                if s["id"] not in drop and s["id"] not in own and labels["steps"][f"{k}.{s['id']}"] not in ("base", "gather")]
        split[k] = (own, kept + [s2 for s2, _ in gs])
    groups = {}
    for k, sk in labels["solutions"].items():
        if not is_base(sk):
            groups.setdefault(sk, []).append(k)
    # a skill that steps use but no collected problem is solved by stays, with no problems: skills come from the
    # steps, and collected problems are never posed
    used = {u for k in split for u in split[k][1]} - set(multi)
    for sk in {x for x in used if not is_base(x)} - set(groups):
        groups[sk] = []

    # quirks: one problem's skill, not taught in its own right
    quirks = {sk for sk, ps in lookup.problems_using(labels).items()
              if len(ps) == 1 and False in (yes("own_right", sk), yes("own_right_method", sk))}

    # made only of other skills: no solution has a step of its own. Practice when the solutions of each form have the
    # same shape; a skill when which skill comes next differs among problems of one form
    made_of_others = {g for g, ks in groups.items() if ks and all(not split[k][0] for k in ks)}
    forms = labels.get("forms") or {}

    def decides(g):
        """Whether which skill comes next differs among its problems of one form (labels.json forms)."""
        by_form = {}
        for k in groups[g]:
            by_form.setdefault(forms.get(k.split(".")[0]), set()).add(shape(divided[k], kind_used(k)))
        return any(len(s) > 1 for s in by_form.values())
    combos = {g for g in made_of_others if not decides(g)}
    decided = made_of_others - combos

    def expand(lab, seen=()):
        """The skills a use of `lab` stands for: itself, or for practice of others what all its solutions use."""
        if lab in quirks or is_base(lab):
            return set()
        if lab not in combos:
            return {lab}
        if lab in seen:
            refusals.append(f"{lab}: practice that uses itself")
            return set()
        per = [set().union(*[expand(u, seen + (lab,)) for u in split[k][1]]) for k in groups[lab]]
        return set.intersection(*per) if per else set()

    nodes = {}
    attached = {}  # a problem fixed by one skill's results on several inputs belongs to that skill
    for g, ks in sorted(groups.items()):
        if g in quirks:
            continue
        if g in made_of_others:
            single = {u for k in ks for u in split[k][1]}
            if len(single) == 1:
                attached.setdefault(next(iter(single)), []).extend(ks)
                continue
            if g in combos:
                continue
        # the same holds problem by problem: a solution that only gathers one skill's results on several inputs
        # belongs to that skill even where the skill's other solutions take steps of their own
        gathered = [k for k in ks if not split[k][0] and len(set(split[k][1])) == 1
                    and any(labels["steps"][f"{k}.{s['id']}"] == "gather" for s in divided[k]["steps"])]
        for k in gathered:
            attached.setdefault(split[k][1][0], []).append(k)
        if gathered and len(gathered) == len(ks):
            continue
        nodes[g] = [k for k in ks if k not in gathered]
    own_sols = dict(nodes)  # a skill's prerequisites come from its own solutions: an attached problem is one use of it
    for t, ks in attached.items():
        if t in nodes:
            nodes[t] = nodes[t] + ks

    def uses_of(k):
        return set().union(*[expand(u) for u in split[k][1]]) if split[k][1] else set()

    forms = labels.get("forms") or {}
    versions = {}  # "version:<skill>:<i>" -> the skills that do one step of the skill's method, each in some forms

    def versions_of(g, byform, common):
        """The steps of g's method that every form takes, each form by a skill no other form uses for it: matched
        up by the shape of each form's solutions, so a step of one form is the step of another that takes its place
        in the same shape."""
        if len(byform) < 2:
            return []
        shapes = {}
        for k in own_sols[g]:
            f = forms.get(k.split(".")[0], k.split(".")[0])
            in_group = {x: s2 for s2, ids in grouped.get(k, []) for x in ids}
            kind = kind_used(k)
            t = shape(divided[k], lambda x: in_group.get(x) or kind(x))
            shapes.setdefault(f, {}).setdefault(t, 0)
            shapes[f][t] += 1
        # each form's shape matched with the smallest usual shape of any form, by the shape of that form that
        # matches it most
        usual = {f: max(c, key=lambda t: (c[t], t)) for f, c in shapes.items()}
        fs = sorted(usual, key=lambda f: (len(usual[f][0]) == 0, len(usual[f][0]), f))
        ref = usual[fs[0]]

        def match(t):
            """ref's step -> (the skills of t in its place, whether one skill takes it): the skills both have
            match themselves; where ref has one skill t lacks, t's skills ref lacks take its place if putting
            that skill in for them gives ref's shape (several of them: one step of ref done in several here)"""
            m = {x: ({x}, True) for x in set(ref[0]) & set(t[0])}
            missing, extra = set(ref[0]) - set(t[0]), set(t[0]) - set(ref[0])
            if len(missing) == 1 and extra:
                (x,) = missing
                put = lambda y: x if y in extra else y
                uses = tuple(sorted({(put(a), put(b)) for a, b in t[1] if put(a) != put(b)}))
                if uses == ref[1]:
                    m[x] = (extra, len(extra) == 1)
            return m
        at = {x: {fs[0]: ({x}, True)} for x in ref[0]}
        for f in fs[1:]:
            best = max(shapes[f], key=lambda t: (sum(2 if ok else 1 for _, ok in match(t).values()), shapes[f][t], t))
            for x, v in match(best).items():
                at[x][f] = v
        out = []
        for x in ref[0]:
            vs = at[x]
            every = set().union(*[v for v, _ in vs.values()])
            if (len(vs) == len(fs) and len(every) > 1 and not every & common
                    and all(v <= byform.get(f, set()) for f, (v, _) in vs.items())
                    and not any(v == g or is_base(v) for v in every)):
                # the version picked is one that takes the step alone; a form that does the step in several
                # skills shows it takes the step, not which of them is it
                out.append({y for v, ok in vs.values() if ok for y in v})
        return out
    prereqs, extras, own_rules, requests = {}, {}, {}, []
    settled = {(labels["solutions"][k], forms.get(k.split(".")[0])) for k in labels.get("hard_problems") or []}
    for g, ks in nodes.items():
        # a problem needs what every one of its solutions of this method uses, since any of them will do; the
        # method requires what every one of its problems needs (P step 4); what only some need is their extra.
        # A use is of a question, by whichever of its methods (P step 4)
        by_problem = {}
        for k in own_sols[g]:
            # a method that uses another method of its own question names that method: "whichever" would be itself
            qu = {u if question(u) == question(g) else question(u) for u in uses_of(k)}
            by_problem.setdefault(k.split(".")[0], []).append(qu - {g})
        # one hard problem covers every variation among problems of one form, so a form needs what any of its
        # problems needs; the method requires what every form needs, and what only some forms need is an extra
        byform = {}
        for p, v in by_problem.items():
            byform.setdefault(forms.get(p, p), set()).update(set.intersection(*v))
        per = list(byform.values())
        # a skill every other form uses but one form's collected problems don't: they don't show whether that
        # form's hard problem needs it, so a hard problem of that form is asked of step 1 (P step 4)
        for f, u in byform.items():
            if (g, f) in settled:
                continue  # a hard problem of this form was written: what it doesn't use is an extra (P step 4)
            others = [v for o, v in byform.items() if o != f]
            for a in (set.intersection(*others) - u if others else set()):
                # a worked solution of this form by the skill's method, so step 1 can solve the hard problem the
                # same way: its steps don't use the skill in question, so they don't give it away
                ex = min((k for k in own_sols[g] if forms.get(k.split(".")[0], k.split(".")[0]) == f),
                         key=lambda k: (len(divided[k]["steps"]), k))
                requests.append({"skill": g, "form": f, "uses": a,
                                 "example": [st["produces"] for st in divided[ex]["steps"]]})
        prereqs[g] = set.intersection(*per) if per else set()
        extras[g] = set().union(*per) - prereqs[g] if per else set()
        # a step every form takes, each form by a different skill: B comes after one of those versions, the one
        # with the fewest skills before it (P step 4, "When every form needs its own version of a step")
        for i, vs in enumerate(versions_of(g, byform, prereqs[g])):
            q = f"version:{g}:{i}"
            versions[q] = sorted(vs)
            prereqs[g].add(q)
        own_rules[g] = sorted({lab for k in ks for lab in split[k][0].values()} - {g})

    # where several methods produce a result a skill uses, only the one with the fewest skills before it comes
    # before the skill (P step 4). Skills are settled in order of how many skills come before them: a skill is
    # ready once each question it uses has a settled method, and the ready skill with the fewest before it is
    # settled next. Every skill settled later has at least as many before it, so each pick is the fewest, and a
    # method that could only come after the skill using it is never picked.
    def methods(q):
        if q in versions:
            return [m for v in versions[q] for m in methods(v)]
        return [m for m in multi[q] if m in nodes] if q in multi else [q]
    for g in prereqs:
        for q in prereqs[g]:
            if not methods(q):
                refusals.append(f"{g}: uses {q}, which no skill of the graph does")
    needs = {g: {q for q in prereqs[g] if methods(q)} for g in prereqs}
    before = {}  # skill -> the skills before it, itself included

    # a method produces the result B uses only where it takes B's values: where the subject's step rules are given,
    # a method counts for B only if its rule `result` gives the result of every step of B's solutions that uses
    # the question, on that step's values (P step 4: "a result that several methods produce")
    import rules as R
    uses_vals = {}
    for g0_, ks in own_sols.items():
        for k in ks:
            part = solutions.skill_part(labels, k, divided[k])
            for st in divided[k]["steps"]:
                q0 = labels["steps"][f"{k}.{st['id']}"]
                if st["id"] in part and q0 in multi and "inputs" in st:
                    uses_vals.setdefault((g0_, q0), []).append((st["inputs"], st["produces"]))

    def fits(m, g, q, every):
        rr = (rules or {}).get(m, {}).get("result")
        used = uses_vals.get((g, q)) or uses_vals.get((g, method_of.get(m, m)), [])  # a version's: by the method's question
        ok = [R.takes(rr, i) and R.verdict(rr, i, o) == "right" for i, o in used] if rr else []
        return rr is None or not ok or (all(ok) if every else any(ok))

    def pick(q, g=None):
        """The method with fewest skills before it among those that take every one of B's uses of q; failing that,
        among those that take some of them (each use is then done by one that takes it, P step 4 "When every form
        needs its own version of a step"); a method that takes none of them never."""
        return min((m for m in candidates(q, g) if m in before), key=lambda m: (len(before[m]), m))

    def candidates(q, g=None):
        ms = methods(q)
        if g is None:
            return ms
        return [m for m in ms if fits(m, g, q, True)] or [m for m in ms if fits(m, g, q, False)] or ms
    waiting = set(prereqs)
    while waiting:
        ready = [g for g in waiting if all(any(m in before for m in candidates(q, g)) for q in needs[g])]
        if not ready:
            stuck = {g: {m for q in needs[g] for m in methods(q) if m in waiting} for g in waiting}
            raise DagError("\n".join("skills that come before each other by every method: " + ", ".join(sorted(c))
                                      for c in cycles(stuck)) or "skills wait on each other: " + "; ".join(f"{g} needs one of {sorted(candidates(q, g))} for {q}" for g in sorted(waiting) for q in needs[g] if not any(m in before for m in candidates(q, g)))[:3000])
        sized = {g: {g}.union(*[before[pick(q, g)] for q in needs[g]]) for g in ready}
        g = min(ready, key=lambda r: (len(sized[r]), r))
        before[g] = sized[g]
        prereqs[g] = {pick(q, g) for q in needs[g]}
        waiting.discard(g)
    # an extra that uses a result several methods produce names, like an edge, the method with fewest before it
    extras = {g: sorted({pick(q) if q in multi and any(m in before for m in methods(q)) else q for q in e}
                        - prereqs.get(g, set()))
              for g, e in extras.items()}

    # choosing between methods: a skill where a problem two methods solve has the same form as another problem
    # only one of them solves. It is named by what it decides (P step 3, naming item 3): which method a problem of
    # that form takes, so there is one per form, and it needs the methods it chooses among.
    forms = labels.get("forms") or {}
    solvable = {p: set(v) for p, v in (labels.get("solvable") or {}).items()}
    for p in {k.split(".")[0] for k in labels["solutions"]}:
        solvable.setdefault(p, set()).update(labels["solutions"][k] for k in labels["solutions"] if k.split(".")[0] == p)
    chosen = {}  # form -> the methods choosing among which is a skill
    for p, ms in sorted(solvable.items()):
        ms = sorted(m for m in ms if m in nodes or m in combos or is_base(m))
        if len(ms) < 2:
            continue
        f = forms.get(p)
        if f is None:
            refusals.append(f"{p}: solved by {', '.join(ms)}, but labels.json gives it no form")
            continue
        for i, a in enumerate(ms):
            for b in ms[i + 1:]:
                if any(forms.get(o) == f and len({a, b} & solvable.get(o, set())) == 1 for o in solvable if o != p):
                    chosen.setdefault(f, set()).update({a, b})
    for f, ms in sorted(chosen.items()):
        cid = f"choose:{f}"
        # a method that is practice is the skills it uses (its expansion); a base method needs nothing
        prereqs[cid] = {pick(q) if q in multi else q for q in set().union(*[expand(m) for m in ms])}
        extras[cid], own_rules[cid] = [], []
        nodes[cid] = []

    for g, ps in prereqs.items():
        for a in ps:
            if a not in nodes:
                refusals.append(f"{g}: uses {a}, which is no skill of the graph")
    if refusals:
        raise DagError("\n".join(sorted(set(refusals))))
    try:
        order = list(graphlib.TopologicalSorter({g: prereqs[g] for g in nodes}).static_order())
    except graphlib.CycleError:
        def why(a, b):  # the problems of b whose every solution uses a
            return sorted({k.split(".")[0] for k in own_sols.get(b, []) if a in uses_of(k)})
        lines = []
        for comp in cycles(prereqs):
            edges = [f"{a} before {b} (problems {', '.join(why(a, b)[:6])})"
                     for b in sorted(comp) for a in sorted(prereqs[b] & comp)]
            lines.append(f"skills that come before each other: {', '.join(sorted(comp))}; " + "; ".join(edges))
        raise DagError("\n".join(lines))
    reach = {}
    for g in order:
        reach[g] = set(prereqs[g]).union(*[reach[a] for a in prereqs[g]]) if prereqs[g] else set()
    reduced = {g: sorted(a for a in prereqs[g] if not any(a in reach[b] for b in prereqs[g] if b != a)) for g in nodes}

    def method_steps(g):
        """The steps a skill's method takes, which tell it apart from other methods that take in and produce the
        same things (P step 3, naming item 1): the shape most of its solutions have, the skills its steps use each
        by its question and "own" for a step of its own, with which works on which. No order: only what each step
        works on."""
        if not own_sols.get(g):
            return None
        shapes = {}
        for k in own_sols[g]:
            own, kind = split[k][0], kind_used(k)
            t = shape(divided[k], lambda x: "own" if x in own else kind(x))
            shapes[t] = shapes.get(t, 0) + 1
        kinds, uses = max(shapes, key=lambda t: (shapes[t], t))
        return {"steps": list(kinds), "uses": [list(u) for u in uses]}

    out_nodes = []
    for g in order:
        info = skills.get(g, {}) if not g.startswith("choose:") else {
            "takes": f"a problem of form {g[len('choose:'):]} that more than one of the methods before this skill solves",
            "produces": "a method among those that solves it (where several of them do, any of those counts)"}
        out_nodes.append({"id": g, "prereqs": reduced[g], "takes": info.get("takes"), "produces": info.get("produces"),
                          "own_steps": own_rules[g], "extras": extras[g], "method_steps": method_steps(g),
                          "problems": len({k.split(".")[0] for k in nodes[g]})})
    problems = {g: sorted({k.split(".")[0] for k in nodes[g]}) for g in nodes}
    notes = [f"{len(quirks)} one-problem skills not taught in their own right, left out",
             f"{len(combos)} methods made of other skills always in the same shape, practice of them",
             f"{len(decided)} methods made of other skills whose next skill differs between problems, skills of their own",
             f"{len(requests)} forms whose collected problems don't show whether they need a skill every other form uses: "
             "a hard problem of each is asked of step 1 (procedure/hard_problem_requests.json)"]
    # a form of B whose hard problem, asked for B, only another method of the same question solved: B's method
    # doesn't reach it, and the form's problems belong to that method (P step 4, "When the hard problem takes
    # another method")
    mo = labels.get("method_of") or {}
    took = {}
    for k in labels.get("hard_problems") or []:
        took.setdefault(forms.get(k.split(".")[0]), set()).add(labels["solutions"][k])
    moved = {}
    for r in requests:
        b, f = r["skill"], r["form"]
        others = sorted(m for m in took.get(f, ()) if m != b and mo.get(b) is not None and mo.get(m) == mo.get(b))
        if others and b not in took.get(f, ()):
            moved.update({k: others[0] for k, sk in labels["solutions"].items()
                          if sk == b and forms.get(k.split(".")[0]) == f})
    if moved:
        return build(collected, divided, {**labels, "solutions": {**labels["solutions"], **moved}}, answers, base,
                     collapse, rules)
    return {"schema": SCHEMA, "build": "procedure/dag.py (P steps 3-4)", "base": base, "nodes": out_nodes,
            "notes": notes}, problems, sorted(requests, key=lambda r: (r["skill"], r["form"], r["uses"]))


def main(argv):
    if len(argv) != 1:
        print(__doc__)
        sys.exit(2)
    subject = pathlib.Path(argv[0])
    proc = subject / "procedure"
    try:
        collected, divided, labels = solutions.read(subject)
        if labels is None:
            raise DagError("no labels.json yet (P step 3)")
        answers = lookup.answers(proc, lookup.questions(collected, divided, labels))
        base_path = proc / "domain/collect/base.json"
        base = json.loads(base_path.read_text()) if base_path.exists() else []
        import rules as R
        dag, problems, requests = build(collected, divided, labels, answers, base, rules=R.load(subject))
    except (DagError, solutions.FormatError) as e:
        print(f"refused:\n{e}", file=sys.stderr)
        sys.exit(1)
    dag["subject"] = subject.name
    (subject / "dag.json").write_text(json.dumps(dag, indent=1, ensure_ascii=False) + "\n")
    (proc / "skill_problems.json").write_text(json.dumps(problems, indent=1, sort_keys=True) + "\n")
    # what step 1 reads: the skill and the form only, so the problem it writes isn't fitted to the skill in question
    asks = sorted({(r["skill"], r["form"]) for r in requests})
    steps = {n["id"]: n.get("method_steps") for n in dag["nodes"]}
    example = {(r["skill"], r["form"]): r["example"] for r in requests}
    (proc / "hard_problem_requests.json").write_text(json.dumps(
        [{"skill": s, "form": f, **{k: labels["skills"].get(s, {}).get(k) for k in ("takes", "produces")},
          **({"method_steps": steps[s]} if steps.get(s) else {}), "example": example[(s, f)]} for s, f in asks],
        indent=1, ensure_ascii=False) + "\n")
    (proc / "hard_problem_questions.json").write_text(json.dumps([{k: v for k, v in r.items() if k != "example"} for r in requests], indent=1, ensure_ascii=False) + "\n")
    print(f"{len(dag['nodes'])} skills, {sum(len(n['prereqs']) for n in dag['nodes'])} edges; " + "; ".join(dag["notes"]))


if __name__ == "__main__":
    main(sys.argv[1:])
