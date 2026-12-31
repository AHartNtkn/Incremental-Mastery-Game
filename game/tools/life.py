"""What the residents can do at each building, so that no two buildings give them the same.

    python3 game/tools/life.py <subject> near <skill>    what is taken in the skill's neighborhood and the city, and what is free
    python3 game/tools/life.py <subject> check [skill]   refuses what breaks the rules below (all buildings, or one)
    python3 game/tools/life.py <subject> wanted          the activities that upgrades name and nobody has drawn yet
    python3 game/tools/life.py look                      rewrites game/src/life/look.ts from game/tools/art/look.py

An upgrade's life is on its entry in its building's building.json, written for all twelve before any is drawn:

    "life": {"does": "water", "at": [2.1, -0.4, 0], "face": "left", "with": "...", "how": "...", "own": true}
    "life": {"does": "ball", "out": true, "with": "a marble as big as a melon"}
    "life": {"joins": "dance", "with": "a tin drum"}

does: an activity (content/<subject>/town/life/acts/), or a short new verb for one nobody has drawn yet.
at, face: where the first resident's feet go, in the building's drawing space, and front, back, left or right.
out: residents carry it to open ground nearby instead.
with: the building's own thing that it is done with. how: what residents do, where the verb doesn't say it all.
own: this one is found nowhere else in the city, and comes from what the building's skill does.
joins: instead of starting something, it adds a part to an activity the neighborhood already has.

The building's own entry says who lives there: "resident": {"kind": "pencil", "colour": "blue", "wears": "a conductor's cap"}.
"""
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FACES = {"front", "back", "left", "right"}
JOINS, ADMIRES = 3, 1   # the most a building may have of each


def read(subject):
    """Every building that has begun to plan its life: {skill: (neighborhood, resident, [(upgrade id, life or None)])}."""
    town = ROOT / "game/content" / subject / "town"
    plots, out = json.loads((town / "layout.json").read_text())["plots"], {}
    for skill, plot in plots.items():
        file = town / "buildings" / skill.replace(":", "-") / "building.json"
        if not file.exists():
            continue
        b = json.loads(file.read_text())
        ups = [(u["id"], u.get("life")) for u in b.get("upgrades", [])]
        if b.get("resident") or any(l for _, l in ups):
            out[skill] = (plot.get("neighborhood", ""), b.get("resident"), ups)
    return out, sorted(p.stem for p in (town / "life/acts").glob("*.ts")), plots


words = lambda s: " ".join(str(s or "").lower().split())


def faults(town, only=None):
    out, owns, pairs, looks = [], defaultdict(list), defaultdict(list), defaultdict(list)
    does = defaultdict(set)
    for skill, (hood, who, ups) in town.items():
        if who:
            looks[tuple(words(who.get(k)) for k in ("kind", "colour", "wears"))].append(skill)
        for id, l in ups:
            if l and l.get("does"):
                does[words(l["does"])].add(skill)
                pairs[words(l["does"]), words(l.get("with"))].append(f"{skill}/{id}")
                if l.get("own"):
                    owns[words(l["does"])].append(skill)
    for skill, (hood, who, ups) in town.items():
        if only and skill != only:
            continue
        bad = lambda text: out.append(f"{skill}: {text}")
        if not (who and who.get("kind")):
            bad("it has no resident")
        lives = [l for _, l in ups if l]
        for id, l in ups:
            if not l:
                bad(f"{id} has no life")
                continue
            if ("does" in l) == ("joins" in l):
                bad(f"{id} needs either does or joins")
                continue
            if "joins" in l:
                if not any(words(o.get("does")) == words(l["joins"]) for h, _, us in town.values() if h == hood for _, o in us if o):
                    bad(f"{id} joins {l['joins']}, which nothing in its neighborhood starts")
                if not l.get("with"):
                    bad(f"{id} joins {l['joins']} without saying with what")
                continue
            if not l.get("out") and not (len(l.get("at", [])) == 3 and l.get("face") in FACES):
                bad(f"{id} needs at [x, y, z] and face (front, back, left or right), or out")
            if words(l["does"]) == "admire":
                continue
            if l.get("own"):
                others = does[words(l["does"])] - {skill}
                if others:
                    bad(f"{id} calls {l['does']} its own, but {', '.join(sorted(others))} has it too")
            elif not l.get("with"):
                bad(f"{id} does {l['does']} without a thing of the building's own (with)")
            elif len(pairs[words(l["does"]), words(l.get("with"))]) > 1:
                bad(f"{id} does {l['does']} with {l['with']}, as another does: {', '.join(p for p in pairs[words(l['does']), words(l['with'])] if p != f'{skill}/{id}')}")
        for verb, n in Counter(words(l.get("does")) for l in lives if l.get("does")).items():
            if verb != "admire" and n > 1:
                bad(f"it has {verb} {n} times")
        if not any(l.get("own") for l in lives):
            bad('none of its upgrades is its "own"')
        if sum("joins" in l for l in lives) > JOINS:
            bad(f"more than {JOINS} of its upgrades join something")
        if sum(words(l.get("does")) == "admire" for l in lives) > ADMIRES:
            bad(f"more than {ADMIRES} of its upgrades is only admired")
        if who and len(looks[tuple(words(who.get(k)) for k in ("kind", "colour", "wears"))]) > 1:
            bad("its resident looks just like another building's")
    return out


def near(subject, skill):
    town, acts, plots = read(subject)
    hood = plots[skill].get("neighborhood", "")
    here, city, own = defaultdict(list), Counter(), {}
    for s, (h, _, ups) in town.items():
        if s == skill:
            continue
        for _, l in ups:
            if not l or not l.get("does"):
                continue
            verb = words(l["does"])
            city[verb] += 1
            if l.get("own"):
                own[verb] = s
            if h == hood:
                here[verb].append(l.get("with") or l.get("how") or "")
    print("Residents' life. How to write it: game/tools/life.py. Take what is used least, near you first.")
    print(f"In this neighborhood, which yours may join: {'; '.join(f'{v} (with {', '.join(x for x in w if x) or 'nothing named'})' for v, w in sorted(here.items())) or 'nothing yet'}")
    shared = sorted((city[v], v) for v in {*acts, *city} - set(own) - {"admire"})
    print(f"Free to share, with the number of buildings that have each: {', '.join(f'{v} {n}' for n, v in shared if v not in here) or 'none'}")
    print(f"Taken for good: {', '.join(sorted(own)) or 'none'}")
    print(f"Residents so far: {'; '.join(' '.join(str(w.get(k)) for k in ('colour', 'kind')) + (', ' + w['wears'] if w.get('wears') else '') for _, w, _ in town.values() if w) or 'none'}")


def look():
    sys.path.insert(0, str(ROOT / "game/tools/art"))
    import look as town_look
    rows = "".join(f'  {k}: "{v[0]}",\n' for k, v in town_look.MATERIALS.items())
    palette = ", ".join(f'"#{h}"' for h in town_look.PALETTE)
    (ROOT / "game/src/life/look.ts").write_text("// The palette and the plain colours of the town's materials, written from game/tools/art/look.py by `python3 game/tools/life.py look`.\n\n"
                                                f"export const PALETTE = [{palette}];\n\nexport const MATERIALS: Record<string, string> = {{\n{rows}}};\n")


if __name__ == "__main__":
    args = sys.argv[1:]
    if args == ["look"]:
        look()
    elif len(args) == 3 and args[1] == "near":
        near(args[0], args[2])
    elif len(args) in (2, 3) and args[1] == "check":
        found = faults(read(args[0])[0], args[2] if len(args) == 3 else None)
        print("\n".join(found) or "every building's life is its own")
        sys.exit(bool(found))
    elif len(args) == 2 and args[1] == "wanted":
        town, acts, _ = read(args[0])
        for skill, (_, _, ups) in town.items():
            for id, l in ups:
                if l and l.get("does") and words(l["does"]) not in {*acts, "admire"}:
                    print(f"{l['does']}: {skill}/{id}" + (f", with {l['with']}" if l.get("with") else "") + (f". {l['how']}" if l.get("how") else ""))
    else:
        raise SystemExit(__doc__)
