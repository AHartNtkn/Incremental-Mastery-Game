"""Takes a program of procedure/rules.py apart into skills, from the moves that solve problems.

    python3 procedure/decompose.py content/<subject>/methods [how many problems of each kind]

The folder holds sheets.py, which solves problems of every kind, and rules.json, with the id and the name of each skill, what is left out
and why, and which rules are facts to remember.

A skill is a set of rules that no problem tells apart: a problem that needs one of them needs all of them. Rules are told apart by their
names, so rules with the same name count as one. Where no problem has just one set of rules that is new, two or three sets are one skill,
because they can't be learned one at a time."""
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
    """[(box, the rules in it, all rules that what it works out takes)], for every box that the answer depends on"""
    own, inside = defaultdict(set), defaultdict(set)
    for i in needed(page, out):
        m = page.moves[i]
        if m.kind in ("rule", "call"):
            own[m.box].add(m.name)
            if m.kind == "call":
                inside[m.box].add(m.detail[3])
    def all_(box):
        return own[box].union(*(all_(b) for b in inside[box]))
    return [(box, own[box], all_(box)) for box in own]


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


def used(job):
    import sheets
    task, ask = job
    page, got = sheets.solve(task, ask)
    assert got == sheets.right(task, ask), (task, ask, got)
    op, rows = sheets.start(task, ask)
    return {frozenset(all_) for _, _, all_ in works(page, sheets.reader(op, task, rows))}


def main(folder, many):
    sys.path.insert(0, str(folder))
    import sheets
    spoken, jobs = json.loads((folder / "rules.json").read_text()), sheets.problems(many)
    with Pool() as pool:
        problems = sorted(set().union(*pool.imap_unordered(used, jobs, 20)), key=sorted)
    idle = set(sheets.P.names) - set().union(*problems)
    assert not idle, f"no problem uses {idle}"
    aside = {*spoken["left out"], *spoken["facts"]}
    assert aside <= set(sheets.P.names), aside - set(sheets.P.names)
    found = skills(problems, [n for n in sheets.P.names if n not in aside])
    print(f"{len(jobs)} problems, all right. {len(found)} skills")
    for rules in found:
        names = [spoken["skills"][r]["name"] for r in rules if r in spoken["skills"]]
        assert len(names) == 1, f"rules.json has {names} for {rules}"
        print(f"{names[0]}: {', '.join(rules)}")
    assert len(found) == len(spoken["skills"])


if __name__ == "__main__":
    main(Path(sys.argv[1]).resolve(), int(sys.argv[2]) if len(sys.argv) > 2 else 60)
