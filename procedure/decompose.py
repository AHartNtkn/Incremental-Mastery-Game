"""Takes a program of procedure/rules.py apart into skills, from the moves that solve problems.

    python3 procedure/decompose.py content/<subject>/methods [how many problems of each kind]

The folder holds sheets.py, which solves problems of every kind, and rules.json, with the id and the name of each skill, what is left out
and why, and which rules are facts to remember.

A skill is a set of rules that no problem tells apart: a problem that needs one of them needs all of them. Rules are told apart by their
names, so rules with the same name count as one. Where no problem has just one set of rules that is new, two or three sets are one skill,
because they can't be learned one at a time.

Whatever the rules allow a skill to use is seen in some problem, or listed in rules.json under "never" with the reason why none shows it.

Writes content/<subject>/dag.json: the skills, what comes before each, and the facts to remember with the skills they belong to."""
import json
import sys
from collections import defaultdict
from multiprocessing import Pool
from pathlib import Path

from rules import OP, Page


class Seen(dict):
    """Cells that remember which of them were looked at"""
    def __init__(self, cells):
        super().__init__(cells)
        self.looked = set()

    def get(self, key, default=None):
        if key in self:
            self.looked.add(key)
        return super().get(key, default)


def needed(page: Page, out):
    """The moves that the answer depends on, by their place in page.moves"""
    cells = Seen(page.cells)
    out(cells)
    todo, moves = list(cells.looked), set()
    while todo:
        key = todo.pop()
        by = page.by[key]
        if by is not None and by not in moves:
            moves.add(by)
            m = page.moves[by]
            todo += [*m.reads, *((b, "0", OP) for b in {m.box, *(k[0] for k in m.reads)})]
    return moves


def works(page: Page, out):
    """[(the rules in a box, {a rule that calls: the boxes it starts}, all rules that what the box works out takes)], for every box that the
    answer depends on. A part of a box counts as a box. "know +" and the like are facts that a rule looks up."""
    own, inside, starts = defaultdict(set), defaultdict(set), defaultdict(lambda: defaultdict(set))
    for i in needed(page, out):
        m = page.moves[i]
        if m.kind in ("rule", "call"):
            family, at = m.detail[:2]
            here = box = m.box, None
            if family.part:
                name, by, place = family.part
                here = m.box, (name, at.get(place))
                inside[box].add(here)
                starts[box][by].add(here)
            own[here] |= {m.name, *([f"know {family.fact}"] if family.fact else [])}
            if m.kind == "call":
                inside[here].add((m.detail[3], None))
                starts[here][m.name].add((m.detail[3], None))
    memo = {}
    def all_(box):
        if box not in memo:
            memo[box] = frozenset(own[box].union(*(all_(b) for b in inside[box])))
        return memo[box]
    return [(frozenset(own[box]), {name: frozenset().union(*(own[b] for b in boxes)) for name, boxes in starts[box].items()}, all_(box)) for box in own]


def classes(problems, rules):
    """The rules that the same problems use: [(names, which problems)]"""
    by = defaultdict(set)
    for i, used in enumerate(problems):
        for r in used:
            by[r].add(i)
    out = defaultdict(list)
    for r in rules:
        out[frozenset(by[r])].append(r)
    return [(names, where) for where, names in out.items()]


def skills(problems, rules):
    """The rules in the order in which they can be learned, one skill at a time"""
    parts = classes(problems, rules)
    of = {r: i for i, (names, _) in enumerate(parts) for r in names}
    problems, known, out = {frozenset(of[r] for r in used if r in of) for used in problems}, set(), []
    while left := [p - known for p in problems if p - known]:
        few = min(map(len, left))
        for new in sorted({tuple(sorted(p)) for p in left if len(p) == few})[:None if few == 1 else 1]:
            known |= set(new)
            out.append([r for i in new for r in parts[i][0]])
    return out


def order(skills, works, can, worked):
    """skill -> the skills right before it, and all before it. Skill a comes before skill b when whatever uses b uses a too. Otherwise it
    does when the work that b is part of can use a, and so can the work of every other skill that can use b.
    worked: {a fact: the rules that work it out}"""
    of = {r: b for b, names in skills.items() for r in names}
    can = {r: set(can[r]) for r in can}
    for _ in worked:                # whoever knows a fact has learned to work it out, and the facts that this takes
        for b in can:
            can[b] = can[b].union(*(rules for fact, rules in worked.items() if fact in can[b]))
    can = {b: {of[a] for r in skills[b] for a in can[r] if a in of} for b in skills}
    needs = defaultdict(set)
    for c, used in can.items():
        for a in used:
            needs[a].add(c)
    where = {b: {i for i, w in enumerate(works) if w & set(skills[b])} for b in skills}
    always = {b: {a for a in skills if where[b] < where[a]} for b in skills}
    def first(a, b):
        if a in always[b] or b in always[a]:
            return a in always[b]
        return a != b and a in can[b] and needs[b] <= needs[a] and not (b in can[a] and needs[a] <= needs[b])
    up = {b: {a for a in skills if first(a, b)} for b in skills}
    while True:                     # what comes before comes before all that follows
        more = {b: up[b].union(*(up[a] for a in up[b])) for b in up}
        if more == up:
            break
        up = more
    round_ = sorted(b for b in up if b in up[b])
    assert not round_, f"these come before themselves: {round_}"
    return {b: sorted(a for a in up[b] if not any(a in up[c] for c in up[b])) for b in up}, up


def not_shown(skills, can, then):
    """Uses that the rules allow, going from each call to what it was seen to ask for, and that no problem shows"""
    while True:
        more = {s: t.union(*(then[x] for x in t if x in then)) for s, t in then.items()}
        if more == then:
            break
        then = more
    of = {r: b for b, names in skills.items() for r in names}
    could = {(b, of[a]) for b in skills for r in skills[b] for a in then.get(r, ()) if a in of}
    seen = {(b, of[a]) for b in skills for r in skills[b] for a in can[r] if a in of}
    return {(b, a) for b, a in could - seen if a != b}, seen


def facts(sheets, skills, can, worked, ops, up):
    """(a fact to remember, the skills that work it out, the skills it belongs with): those that work it out, or else the first ones that look
    it up"""
    of = {r: b for b, names in skills.items() for r in names}
    for fact in sheets.T.facts():
        by = fact.pop("by")
        does = {of[f.name] for f in sheets.P.families if f.op == ops.get(by) and f.name in of}
        uses = does or {b for r, b in of.items() if r == by or by in can[r]}
        assert uses, fact
        yield fact, does, {b for b in uses if not any(b in up[c] for c in uses)} if does else {b for b in uses if not up[b] & uses}


def used(job):
    import sheets
    task, ask = job
    page, got = sheets.solve(task, ask)
    assert got == sheets.right(task, ask), (task, ask, got)
    op, rows = sheets.start(task, ask)
    return works(page, sheets.reader(op, task, rows))


def main(folder, many):
    sys.path.insert(0, str(folder))
    import sheets
    spoken, jobs = json.loads((folder / "rules.json").read_text()), sheets.problems(many)
    problems, can, then = set(), defaultdict(set), defaultdict(set)
    with Pool() as pool:
        for found in pool.imap_unordered(used, jobs, 20):
            for own, starts, all_ in found:
                problems.add(all_)
                for r in own:
                    can[r] |= all_
                for r, t in starts.items():
                    then[r] |= t
    problems = sorted(problems, key=sorted)
    idle = set(sheets.P.names) - set().union(*problems)
    assert not idle, f"no problem uses {idle}"
    aside = {*spoken["left out"], *spoken["facts"]}
    assert aside <= set(sheets.P.names), aside - set(sheets.P.names)
    rules, named, found = sheets.P.names, spoken["skills"], {}
    for group in skills(problems, [n for n in rules if n not in aside]):
        names = [r for r in group if r in named]
        assert len(names) == 1, f"rules.json has {names} for {group}"
        found[names[0]] = group
    assert set(found) == set(named), set(named) ^ set(found)
    missing, seen = not_shown(found, can, then)
    out = {(b, a) for n in spoken["never"] for b in n["work"] for a in n["never uses"]}
    assert not out & seen, f"ruled out, but a problem shows it: {sorted(out & seen)}"
    worked = {}
    for fact, op in spoken["worked out"].items():
        does = {f.name for f in sheets.P.families if f.op == op}
        worked[fact] = does.union(*(can[r] for r in does if r not in spoken["left out"])) - {fact}
    prereqs, up = order(found, problems, can, worked)
    level = {}
    for b in sorted(up, key=lambda b: len(up[b])):
        level[b] = 1 + max((level[a] for a in prereqs[b]), default=0)
    first = {r: i for i, r in enumerate(rules)}
    ordered = sorted(found, key=lambda b: (level[b], first[b]))
    print(f"{len(jobs)} problems, all right. {len(found)} skills, {sum(map(len, prereqs.values()))} arrows, {max(level.values())} levels")
    missing -= out
    assert not missing, f"the rules allow this, and no problem shows it: {sorted(missing)}"
    ids = {b: named[b]["id"] for b in found}
    assert len(set(ids.values())) == len(ids), "two skills have the same id"
    nodes = [dict(id=ids[b], title=named[b]["name"], newUnit=ids[b], composite=bool(up[b]), prereqs=[ids[a] for a in prereqs[b]],
                  components=sorted(ids[a] for a in up[b] | {b}), rule=b, level=level[b]) for b in ordered]
    dag = dict(schema="mastery-dag/5", subject=folder.parent.name, build="procedure/decompose.py", nodes=nodes,
               cards=[dict(fact, skills=[ids[b] for b in ordered if b in home], worked=bool(does)) for fact, does, home in facts(sheets, found, can, worked, spoken["worked out"], up)])
    (folder.parent / "dag.json").write_text(json.dumps(dag, indent=1, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main(Path(sys.argv[1]).resolve(), int(sys.argv[2]) if len(sys.argv) > 2 else 200)
