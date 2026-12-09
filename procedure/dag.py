"""The skill graph from the divided and labelled worked solutions (P steps 3 and 4).

    python3 procedure/dag.py content/<subject>

Reads, all on the skill side (procedure/solutions.py says how each is written):
  procedure/domain/collect/collected.json, procedure/divided/, procedure/labels.json,
  procedure/lookup/answers.json, procedure/domain/collect/base.json
Writes content/<subject>/dag.json (schema mastery-dag/2) and procedure/skill_problems.json (each skill's
collected problems, which stay on the skill side). Every refusal is reported together, and nothing is written
on a refusal.

Job 3 labels each solution with the skill its method is, and each step with the skill it uses or the base
(P step 3, "Naming the skill each step uses"). From those labels this file applies the rules under P step 3:

- Which steps are skills. A step that decides which step comes next or what a step works on, and whose result no
  later step works on, belongs to the skill of the solution it is in. So does a step whose skill no outside
  source asks for as the whole answer of a problem: a collected outside problem solved by that skill shows that
  one does, and otherwise the lookup answers (procedure/lookup.py, "asked"). So does a step labelled with the
  solution's own skill. These are the solution's own steps. Every other step that isn't base uses a skill.
- Problems that differ only in what they give. Solutions labelled with one skill are that skill's problems,
  whatever they give or ask. A step only some of them need is a case (labels.json method_case_steps), and a case
  is a skill of its own only when the sources teach its extra step separately and set exercises just for it
  (lookup "case"); that skill's problems are the ones whose solutions use the extra step.
- Different methods and different questions. Each method is its own skill, since job 3 labels each method with
  its own skill. Choosing between two methods that solve one problem is a skill of its own only where another
  problem of the same form (labels.json forms) can be solved with just one of them (its collected solutions and
  labels.json solvable). A problem whose solutions use only one other skill, with no step of their own, has an
  answer fixed by that skill's results, so it belongs to that skill.
- When a combination is its own skill. A skill whose solutions have no step of their own needs nothing beyond
  the skills it uses: it is practice of them, not a skill. A step using it uses what all its solutions use.
- A skill isn't one problem's quirk. A skill only one collected problem needs is a skill only where the
  material teaches it in its own right (lookup "own_right"). Otherwise it is no skill, and its steps are left out.

and then step 4: skill A comes before skill B when some problem of B needs A: every one of that problem's
solutions of B's method uses A, starting from what it gives (a step that answers another problem is one use of
that problem's skill, never what made B's inputs in a larger problem). One problem is enough, because a skill's
problems must include every case. A use only some of B's problems need is also listed as a case use. Edges
implied by others are not drawn, and skills that come before each other are refused with the problems behind
each edge.
"""
import graphlib
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import lookup  # noqa: E402
import solutions  # noqa: E402

SCHEMA = "mastery-dag/2"


class DagError(Exception):
    pass


def own_steps(d, labels, key, asked):
    """{step id: label} of a solution's own steps, and [labels] of the skills its other steps use."""
    sk = labels["solutions"][key]
    read = {w for s in d["steps"] for w in s.get("works_on") or []}
    own, uses = {}, []
    for s in d["steps"]:
        lab = labels["steps"][f"{key}.{s['id']}"]
        if lab == "base":
            continue
        if (s.get("decides") and s["id"] not in read) or lab == sk or lookup.skill_of(labels, lab) not in asked:
            own[s["id"]] = lab
        else:
            uses.append(lab)
    return own, uses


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


def build(collected, divided, labels, answers, base):
    skills = labels["skills"]
    refusals = []
    qs = lookup.questions(collected, divided, labels)
    pending = sorted(q for q in qs if q not in answers)
    if pending:
        raise DagError(f"{len(pending)} lookup questions have no answer yet (procedure/lookup.py): " + ", ".join(pending))

    def yes(kind, *parts):
        q = lookup.qid(kind, *parts)
        return answers[q] if q in answers else None

    asked = set(lookup.settled_asked(collected, labels)) | {sk for sk in skills if yes("asked", sk)}
    # a question several methods answer (labels.json method_of): a step may use its result, by whichever method
    method_of = labels.get("method_of") or {}
    multi = lookup.multi_method_questions(labels)
    asked |= {q for q in multi if any(m in asked for m in multi[q])}

    base_ids = {f"base:{b['id']}" for b in base}

    def is_base(sk):
        """A skill of the base, or a method of one: never taught, never a node (P "Where the graph starts")."""
        return sk in base_ids or method_of.get(sk) in base_ids

    def question(sk):
        return method_of.get(sk, sk) if method_of.get(sk) in multi else sk

    sols = {}  # skill -> [solution keys]
    for k, sk in labels["solutions"].items():
        sols.setdefault(sk, []).append(k)
    split = {k: own_steps(divided[k], labels, k, asked) for k in divided}

    # cases taught on their own become skills of their own. A solution that needs several taught cases is a
    # problem of each of them; the skill keeps the solutions that need none. A skill left with no collected
    # problem of its own, because every solution needs a taught case or because sources ask for it but solve it only
    # as a step, stays, with no problems: skills come from the steps, and collected problems are never posed.
    case_of = {}  # solution key -> its case skill ids
    case_skills = {}
    for sk, cases in (labels.get("method_case_steps") or {}).items():
        for c in cases:
            if yes("case", sk, c):
                cid = f"{sk}+{c}"
                case_skills[cid] = (sk, c)
                for k in sols.get(sk, []):
                    if c in split[k][1] or c in split[k][0].values():
                        case_of.setdefault(k, set()).add(cid)
    groups = {}
    for k, sk in labels["solutions"].items():
        if is_base(sk):
            continue
        for g in sorted(case_of.get(k) or {sk}):
            groups.setdefault(g, []).append(k)
    used = {lookup.skill_of(labels, u) for k in split for u in split[k][1]} - set(multi)
    for sk in {x for x in set(sols) | used if not is_base(x)} - set(groups):
        groups[sk] = []

    # quirks: one problem's skill, not taught in its own right
    quirks = {sk for sk, ps in lookup.problems_using(labels).items() if len(ps) == 1 and yes("own_right", sk) is False}

    # combinations: no solution has a step of its own
    combos = {g for g, ks in groups.items() if ks and all(not split[k][0] for k in ks)}

    def expand(lab, seen=()):
        """The skills a use of `lab` stands for: itself, or for a combination what all its solutions use."""
        if lab in quirks or is_base(lab):
            return set()
        if lab not in combos:
            return {lab}
        if lab in seen:
            refusals.append(f"{lab}: a combination that uses itself")
            return set()
        per = [set().union(*[expand(u, seen + (lab,)) for u in split[k][1]]) for k in groups[lab]]
        return set.intersection(*per) if per else set()

    nodes = {}
    attached = {}  # a combination of one skill's results belongs to that skill
    for g, ks in sorted(groups.items()):
        if g in quirks:
            continue
        if g in combos:
            single = {u for k in ks for u in split[k][1]}
            if len(single) == 1:
                attached.setdefault(next(iter(single)), []).extend(ks)
            continue
        nodes[g] = ks
    own_sols = dict(nodes)  # a skill's prerequisites come from its own solutions: an attached problem is one use of it
    for t, ks in attached.items():
        if t in nodes:
            nodes[t] = nodes[t] + ks

    def uses_of(k):
        return set().union(*[expand(u) for u in split[k][1]]) if split[k][1] else set()

    prereqs, case_uses, own_rules = {}, {}, {}
    for g, ks in nodes.items():
        # a problem needs what every one of its solutions uses, since any of them will do; the skill needs what
        # any of its problems needs, since its problems must include every case (P, "A skill's problems")
        # a use is of a question: by whichever of its methods (P step 4)
        by_problem = {}
        for k in own_sols[g]:
            # a method that uses another method of its own question names that method: "whichever" would be itself
            qu = {u if question(u) == question(g) else question(u) for u in uses_of(k)}
            by_problem.setdefault(k.split(".")[0], []).append(qu - {g})
        per = [set.intersection(*v) for v in by_problem.values()]
        common = set().union(*per)
        case_uses[g] = common - set.intersection(*per) if per else set()  # needed by only some cases
        if g in case_skills and case_skills[g][0] in nodes:
            # a case's solutions are its skill's method with the extra step: doing the case always involves it
            common = (common | {case_skills[g][0]}) - {g}
        prereqs[g] = common
        own_rules[g] = sorted({lab for k in ks for lab in split[k][0].values()} - {g})

    # where several methods produce a result a skill uses, only the one with the fewest skills before it comes
    # before the skill (P step 4). Skills are settled in order of how many skills come before them: a skill is
    # ready once each question it uses has a settled method, and the ready skill with the fewest before it is
    # settled next. Every skill settled later has at least as many before it, so each pick is the fewest, and a
    # method that could only come after the skill using it is never picked.
    def methods(q):
        return [m for m in multi[q] if m in nodes] if q in multi else [q]
    for g in prereqs:
        for q in prereqs[g]:
            if not methods(q):
                refusals.append(f"{g}: uses {q}, which no skill of the graph does")
    needs = {g: {q for q in prereqs[g] if methods(q)} for g in prereqs}
    before = {}  # skill -> the skills before it, itself included

    def pick(q):
        return min((m for m in methods(q) if m in before), key=lambda m: (len(before[m]), m))
    waiting = set(prereqs)
    while waiting:
        ready = [g for g in waiting if all(any(m in before for m in methods(q)) for q in needs[g])]
        if not ready:
            stuck = {g: {m for q in needs[g] for m in methods(q) if m in waiting} for g in waiting}
            raise DagError("\n".join("skills that come before each other by every method: " + ", ".join(sorted(c))
                                      for c in cycles(stuck)) or "skills wait on each other")
        sized = {g: {g}.union(*[before[pick(q)] for q in needs[g]]) for g in ready}
        g = min(ready, key=lambda r: (len(sized[r]), r))
        before[g] = sized[g]
        prereqs[g] = {pick(q) for q in needs[g]}
        case_uses[g] = sorted(pick(q) for q in case_uses[g] if q in needs[g])
        waiting.discard(g)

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
        # a method that is a combination is the skills it uses (its expansion); a base method needs nothing
        prereqs[cid] = {pick(q) if q in multi else q for q in set().union(*[expand(m) for m in ms])}
        case_uses[cid], own_rules[cid] = [], []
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

    out_nodes = []
    for g in order:
        base_skill = case_skills.get(g, (g, None))[0]
        info = skills.get(base_skill, {}) if not g.startswith("choose:") else {
            "takes": f"a problem of form {g[len('choose:'):]} that more than one of the methods before this skill solves",
            "produces": "which of those methods to use on it"}
        out_nodes.append({"id": g, "prereqs": reduced[g], "takes": info.get("takes"), "produces": info.get("produces"),
                          "own_steps": own_rules[g], "case_uses": case_uses[g],
                          "problems": len({k.split(".")[0] for k in nodes[g]})})
    problems = {g: sorted({k.split(".")[0] for k in nodes[g]}) for g in nodes}
    notes = [f"{len(quirks)} one-problem skills not taught in their own right, left out",
             f"{len(combos)} methods with no step of their own, practice of the skills they use",
             f"{len(case_skills)} cases taught separately, skills of their own"]
    return {"schema": SCHEMA, "build": "procedure/dag.py (P steps 3-4)", "base": base, "nodes": out_nodes,
            "notes": notes}, problems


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
        dag, problems = build(collected, divided, labels, answers, base)
    except (DagError, solutions.FormatError) as e:
        print(f"refused:\n{e}", file=sys.stderr)
        sys.exit(1)
    dag["subject"] = subject.name
    (subject / "dag.json").write_text(json.dumps(dag, indent=1, ensure_ascii=False) + "\n")
    (proc / "skill_problems.json").write_text(json.dumps(problems, indent=1, sort_keys=True) + "\n")
    print(f"{len(dag['nodes'])} skills, {sum(len(n['prereqs']) for n in dag['nodes'])} edges; " + "; ".join(dag["notes"]))


if __name__ == "__main__":
    main(sys.argv[1:])
