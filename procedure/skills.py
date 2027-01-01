"""Decompose a subject's page program (procedure/page.py) into skills.

    python3 procedure/skills.py content/<subject>/methods [how many problems of each kind]

The folder holds pages.py, which solves problems of every kind, and skills.json, with the name of each skill, what is left out and
why, and which facts are cards. Writes the skills to content/<subject>/methods/skills.txt, in an order in which they can be learned.

A skill is a set of rules that no problem tells apart: a problem that needs one of them needs all of them. So one problem can use
all of a skill, and a skill can't be divided further by choosing problems. Skill A comes before skill B when whatever uses B uses A
too. Otherwise it does when the work that B starts can use A, and so can the work of every other skill that can use B. The problems
are drawn at random, so a use that is very rare can be missed."""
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


class Uses:
    """Which rules some solved problems used, and what for"""
    def __init__(self, task):
        self.task = task
        self.problems = set()       # the rules that each problem used
        self.works = set()          # the same for each part of a problem that starts at a sign or a word of its own
        self.can = defaultdict(set)         # a rule -> the rules that the work it starts has used

    def add(self, made):
        self.problems.add(frozenset(name for name, _, _ in made))
        wrote = {c: i for i, (_, writes, _) in enumerate(made) for c in writes}
        inside = defaultdict(list)          # where a part starts -> its moves, and those of the parts within it
        for i, (_, _, reads) in enumerate(made):
            start = reads[0]
            while True:
                inside[start].append(i)
                if start not in wrote:
                    break
                start = made[wrote[start]][2][0]
        after = defaultdict(list)
        for i, (_, _, reads) in enumerate(made):
            for m in {wrote[c] for c in reads if c in wrote}:
                after[m].append(i)
        for start, moves in inside.items():
            self.works.add(frozenset(made[i][0] for i in moves))
            took = {}
            for i in reversed(moves):       # a move only builds on earlier ones
                took[i] = {made[i][0]}.union(*(took[n] for n in after[i] if n in took))
                if made[i][2][0] == start:
                    self.can[made[i][0]] |= took[i]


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


def main(folder, many):
    spec = importlib.util.spec_from_file_location("pages", folder / "pages.py")
    pages = importlib.util.module_from_spec(spec)
    sys.modules["pages"] = pages
    spec.loader.exec_module(pages)
    spoken = json.loads((folder / "skills.json").read_text())
    runs, problems, works, can, worked = Counter(), set(), set(), defaultdict(set), defaultdict(set)
    for task, done, wrong, used, _ in pages.solve_all(many):
        assert not wrong, f"wrong answer: {wrong[0]}"
        runs[task] += done
        problems |= used.problems
        works |= used.works
        for r, t in used.can.items():
            can[r] |= t
        for fact, by in spoken["worked out"].items():
            if by == task:
                worked[fact] |= set().union(*used.problems)
    problems, works = list(problems), list(works)
    rules = [r.name for r in pages.PROGRAM.rules]
    idle = set(rules) - set().union(*problems)
    assert not idle, f"no problem uses {idle}"
    def has(names, r):                  # "strip" stands for all its rules
        return r in names or any(r.startswith(n + ".") for n in names)
    out = [*spoken["left out"], *spoken["cards"]]
    skills = classes(problems, [r for r in rules if not has(out, r)])
    prereqs, up = order(skills, works, can, worked)
    level = {}
    for b in sorted(up, key=lambda b: len(up[b])):
        level[b] = 1 + max((level[a] for a in prereqs[b]), default=0)
    names, lines = spoken["skills"], []
    for b in sorted(skills, key=lambda b: (level[b], rules.index(b))):
        lines.append(f"{level[b]:2} {names.get(b, '?')} [{b}]: {' '.join(skills[b][0][1:])}\n     after {', '.join(names.get(a, a) for a in prereqs[b]) or 'nothing'}")
    print(f"{sum(runs.values())} problems of {len(runs)} tasks, all right. {len(skills)} skills, "
          f"{sum(map(len, prereqs.values()))} arrows, {max(level.values())} levels")
    print("without a name:", [b for b in skills if b not in names], "\nnames no skill:", [b for b in names if b not in skills])
    (folder / "skills.txt").write_text("\n".join(lines) + "\n")
    return skills, prereqs


if __name__ == "__main__":
    main(Path(sys.argv[1]).resolve(), int(sys.argv[2]) if len(sys.argv) > 2 else 12)
