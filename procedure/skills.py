"""Decompose a subject's page program (procedure/page.py) into skills.

    python3 procedure/skills.py content/<subject>/methods [how many problems of each kind]

The folder holds pages.py, which solves problems of every kind, and skills.json, with the name of each skill, what is left out and
why, and which facts are cards. Writes the skills to content/<subject>/methods/skills.txt, in an order in which they can be learned.

A skill is a set of rules that no problem tells apart: a problem that needs one of them needs all of them. So one problem can use
all of a skill, and a skill can't be divided further by choosing problems. Skill A comes before skill B when whatever uses B uses A
too. Otherwise it does when the work that B starts can use A, and so can the work of every other skill that can use B.

Most uses are found in problems drawn at random. Any other that the rules allow, going from each step to what it was seen to ask for,
must be listed in skills.json under "never", with the reason why no problem shows it. So every possible use is found or ruled out."""
import importlib.util
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path


def classes(problems, rules):
    """The rules that the same problems use, in the order of the program"""
    by = defaultdict(set)
    for i, used in enumerate(problems):
        for r in used:
            by[r].add(i)
    out = defaultdict(list)
    for r in rules:
        out[frozenset(by[r])].append(r)
    return {names[0]: (names, where) for where, names in out.items()}


def order(skills, works, can, worked):
    """skill -> the skills right before it, and all before it. worked: {a fact: the rules that work it out}"""
    of = {r: b for b, (names, _) in skills.items() for r in names}
    for b in can:                   # whoever knows a fact has learned to work it out, and the facts that this takes
        for _ in worked:
            can[b] = can[b].union(*(rules for fact, rules in worked.items() if fact in can[b]))
    can = {b: {of[a] for r in skills[b][0] for a in can[r] if a in of} for b in skills}
    needed = defaultdict(set)
    for c, used in can.items():
        for a in used:
            needed[a].add(c)
    where = {b: {i for i, w in enumerate(works) if b in w} for b in skills}
    always = {b: {a for a in skills if where[b] < where[a]} for b in skills}      # whatever uses b uses a
    def first(a, b):
        if a in always[b] or b in always[a]:
            return a in always[b]
        return a != b and a in can[b] and needed[b] <= needed[a] and not (b in can[a] and needed[a] <= needed[b])
    up = {b: {a for a in skills if first(a, b)} for b in skills}
    while True:                     # what comes before comes before all that follows
        more = {b: up[b].union(*(up[a] for a in up[b])) for b in up}
        if more == up:
            break
        up = more
    round_ = sorted(b for b in up if b in up[b])
    assert not round_, f"these come before themselves: {round_}"
    return {b: sorted(a for a in up[b] if not any(a in up[c] for c in up[b])) for b in up}, up


def rule_out(skills, can, then, never):
    """Every use that the rules allow is shown by a problem, or has a reason why none shows it"""
    while True:                     # a step, what it asks for, what that asks for, and so on
        more = {s: t.union(*(then[x] for x in t if x in then)) for s, t in then.items()}
        if more == then:
            break
        then = more
    of = {r: b for b, (names, _) in skills.items() for r in names}
    could = {(b, of[a]) for b in skills for r in skills[b][0] for a in then.get(r, ()) if a in of}
    seen = {(b, of[a]) for b in skills for r in skills[b][0] for a in can[r] if a in of}
    out = {(b, a) for n in never for b in n["work"] for a in n["never uses"]}
    could = {(b, a) for b, a in could if a != b}
    assert not out & seen, f"ruled out, but a problem shows it: {out & seen}"
    assert could - seen <= out, f"neither found nor ruled out: {sorted(could - seen - out)}"


def main(folder, many):
    spec = importlib.util.spec_from_file_location("pages", folder / "pages.py")
    pages = importlib.util.module_from_spec(spec)
    sys.modules["pages"] = pages
    spec.loader.exec_module(pages)
    spoken, runs, works, can, then, worked = json.loads((folder / "skills.json").read_text()), Counter(), set(), defaultdict(set), defaultdict(set), {}
    for task, n, _, big, uses in pages.solve_all(many):
        assert not big, f"no room on the page: {big[0]}"
        runs[task] += n
        works |= uses.works
        for found, all_ in ((uses.can, can), (uses.next, then)):
            for s, t in found.items():
                all_[s] |= t
    # the steps by short names, in the order of the program: the clause that has the step first, and which step it is
    short = {n: n for n in pages.PROGRAM.names if n.startswith("know ")}
    for clause in sorted((c for cs in pages.PROGRAM.clauses.values() for c in cs), key=lambda c: pages.PROGRAM.names.index(c.name)):
        for k, s in enumerate(clause.steps, 1):
            short.setdefault(s, f"{clause.name}.{k}")
    works = [frozenset(short[s] for s in w) for w in works]
    can, then = (defaultdict(set, {short[s]: {short[x] for x in t} for s, t in d.items()}) for d in (can, then))
    rules = list(short.values())
    idle = set(rules) - set().union(*works)
    assert not idle, f"no problem uses {idle}"
    def has(names, r):                  # "sum" stands for all of sum.1.1, sum.1.2 and so on
        return any(r == n or r.startswith(n + ".") for n in names)
    for fact, name in spoken["worked out"].items():
        worked[fact] = {r for r in rules if has([name], r)}.union(*(can[r] for r in rules if has([name], r))) - {fact}
    skills = classes(works, [r for r in rules if not has([*spoken["left out"], *spoken["cards"]], r)])
    rule_out(skills, can, then, spoken["never"])
    prereqs, up = order(skills, works, can, worked)
    level = {}
    for b in sorted(up, key=lambda b: len(up[b])):
        level[b] = 1 + max((level[a] for a in prereqs[b]), default=0)
    names, lines = spoken["skills"], []
    for b in sorted(skills, key=lambda b: (level[b], rules.index(b))):
        lines.append(f"{level[b]:2} {names.get(b, '?')} [{b}]: {' '.join(skills[b][0][1:])}\n     after {'; '.join(names.get(a, a) for a in prereqs[b]) or 'nothing'}")
    print(f"{sum(runs.values())} problems of {len(runs)} tasks, all right. {len(skills)} skills, "
          f"{sum(map(len, prereqs.values()))} arrows, {max(level.values())} levels")
    print("without a name:", [b for b in skills if b not in names], "\nnames no skill:", [b for b in names if b not in skills])
    (folder / "skills.txt").write_text("\n".join(lines) + "\n")
    return skills, prereqs


if __name__ == "__main__":
    main(Path(sys.argv[1]).resolve(), int(sys.argv[2]) if len(sys.argv) > 2 else 400)
