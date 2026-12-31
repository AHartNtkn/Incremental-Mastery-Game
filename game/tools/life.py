"""What the residents can do at each building, so that no two buildings give them the same.

    python3 game/tools/life.py <subject> near <skill>    what is taken in the skill's neighborhood and the city, and what is free
    python3 game/tools/life.py <subject> check [skill]   refuses what breaks the rules below (all buildings, or one)
    python3 game/tools/life.py <subject> wanted          the activities that buildings name and nobody has drawn yet
    python3 game/tools/life.py look                      rewrites game/src/life/look.ts from game/tools/art/look.py

A building is planned as one finished place, and what residents do there comes from that place. It is in the building's
building.json, beside its upgrades and before any is drawn:

    "lives": [
      {"does": "tennis", "needs": ["court-lines", "net"], "at": [2.1, -0.4, 0], "face": "left", "with": "...", "how": "...", "own": true},
      {"does": "ball", "needs": [], "out": true, "with": "a marble as big as a melon"},
      {"joins": "dance", "needs": ["drum"], "with": "a tin drum"},
      {"does": "peek", "small": true, "needs": ["battlements"], "at": [2.1, -0.2, 3], "face": "front", "how": "ducks behind a tooth, pops up at the next"},
      {"does": "moat crocodile", "creature": true, "needs": ["moat"], "at": [3.4, -1.3, 0.1], "how": "..."}]

needs: the upgrades that must all be bought, in whatever order, before it starts; none when it is there from the first day.
    An upgrade that no life needs is there for how the place looks, and that is as good a reason.
does: an activity (content/<subject>/town/life/acts/), or a short new verb for one nobody has drawn yet.
    Until it is drawn for this building (<name>@<building>.ts), residents do the shared one of that name on a green nearby.
at, face: where the first resident's feet go, in the building's drawing space, and front, back, left or right.
out: residents carry it to open ground nearby instead.
with: the building's own thing that it is done with. how: what residents do, a small story with a turn in it.
own: this one is found nowhere else in the city, and comes from what the building's skill does. Every building has one.
small: a moment of a few seconds that the finished picture invites. Now and then someone near does it once. It needs no own or with,
    and may repeat between buildings.
creature: something alive that is there all day, and that small lives can meet. The game draws it, so the building's picture must not.
joins: instead of starting something, it adds a part to an activity the neighborhood already has.

The building's own entry says who lives there: "resident": {"kind": "pencil", "colour": "blue", "wears": "a conductor's cap"}.
"""
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FACES = {"front", "back", "left", "right"}


def read(subject):
    """Every building that has begun to plan its life: {skill: (neighborhood, resident, lives, upgrade ids)}."""
    town = ROOT / "game/content" / subject / "town"
    plots, out = json.loads((town / "layout.json").read_text())["plots"], {}
    for skill, plot in plots.items():
        file = town / "buildings" / skill.replace(":", "-") / "building.json"
        if not file.exists():
            continue
        b = json.loads(file.read_text())
        if b.get("resident") or b.get("lives"):
            out[skill] = (plot.get("neighborhood", ""), b.get("resident"), b.get("lives", []), {u["id"] for u in b.get("upgrades", [])})
    return out, sorted({p.stem for p in (town / "life/acts").glob("*.ts")} - {"chat"}), plots


words = lambda s: " ".join(str(s or "").lower().split())
look_of = lambda who: tuple(words(who.get(k)) for k in ("kind", "colour", "wears"))


def faults(town, only=None):
    out, pairs, looks, does = [], defaultdict(list), defaultdict(list), defaultdict(set)
    for skill, (_, who, lives, _) in town.items():
        if who:
            looks[look_of(who)].append(skill)
        for l in lives:
            if l.get("does") and not l.get("small") and not l.get("creature"):
                does[words(l["does"])].add(skill)
                pairs[words(l["does"]), words(l.get("with"))].append(skill)
    for skill, (hood, who, lives, upgrades) in town.items():
        if only and skill != only:
            continue
        bad = lambda text: out.append(f"{skill}: {text}")
        if not (who and who.get("kind")):
            bad("it has no resident")
        elif len(looks[look_of(who)]) > 1:
            bad("its resident looks just like another building's")
        for l in lives:
            what = l.get("does") or l.get("joins")
            if ("does" in l) == ("joins" in l):
                bad(f"{what or 'a life'} needs either does or joins")
                continue
            if not isinstance(l.get("needs"), list):
                bad(f"{what} doesn't say which upgrades it needs (needs, [] for none)")
            elif set(l["needs"]) - upgrades:
                bad(f"{what} needs {', '.join(sorted(set(l['needs']) - upgrades))}, which the building doesn't have")
            if "joins" in l:
                if not any(words(o.get("does")) == words(what) for h, _, others, _ in town.values() if h == hood for o in others):
                    bad(f"it joins {what}, which nothing in its neighborhood starts")
                if not l.get("with"):
                    bad(f"it joins {what} without saying with what")
                continue
            if not l.get("out") and not (len(l.get("at", [])) == 3 and (l.get("face") in FACES or l.get("creature"))):
                bad(f"{what} needs at [x, y, z] and face (front, back, left or right), or out")
            if l.get("small") or l.get("creature"):
                if not l.get("how"):
                    bad(f"{what} doesn't say how it goes (how)")
                continue
            others = does[words(what)] - {skill}
            if l.get("own"):
                if others:
                    bad(f"it calls {what} its own, but {', '.join(sorted(others))} has it too")
            elif not l.get("with"):
                bad(f"{what} is done without a thing of the building's own (with)")
            elif set(pairs[words(what), words(l["with"])]) - {skill}:
                bad(f"{what} with {l['with']} is also at {', '.join(sorted(set(pairs[words(what), words(l['with'])]) - {skill}))}")
        for verb, n in Counter(words(l.get("does")) for l in lives if l.get("does")).items():
            if n > 1:
                bad(f"it has {verb} {n} times")
        if not any(l.get("own") for l in lives):
            bad('none of its lives is its "own"')
    return out


def near(subject, skill):
    town, acts, plots = read(subject)
    hood = plots[skill].get("neighborhood", "")
    here, city, own = defaultdict(list), Counter(), {}
    for s, (h, _, lives, _) in town.items():
        if s == skill:
            continue
        for l in lives:
            if not l.get("does") or l.get("small") or l.get("creature"):
                continue
            verb = words(l["does"])
            city[verb] += 1
            if l.get("own"):
                own[verb] = s
            if h == hood:
                here[verb].append(l.get("with") or l.get("how") or "")
    print("Residents' life. How to write it: game/tools/life.py. Take what is used least, near you first.")
    print(f"In this neighborhood, which yours may join: {'; '.join(f'{v} (with {', '.join(x for x in w if x) or 'nothing named'})' for v, w in sorted(here.items())) or 'nothing yet'}")
    shared = sorted((city[v], v) for v in {*(a for a in acts if a.isalpha()), *city} - set(own))
    print(f"Free to share, with the number of buildings that have each: {', '.join(f'{v} {n}' for n, v in shared if v not in here) or 'none'}")
    print(f"Taken for good: {', '.join(sorted(own)) or 'none'}")
    print(f"Residents so far: {'; '.join(' '.join(str(w.get(k)) for k in ('colour', 'kind')) + (', ' + w['wears'] if w.get('wears') else '') for _, w, _, _ in town.values() if w) or 'none'}")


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
        for skill, (_, _, lives, _) in town.items():
            for l in lives:
                name = words(l.get("does")).replace(" ", "-")
                if name and f"{name}@{skill.replace(':', '-')}" not in acts:
                    print(f"{l['does']}: {skill}" + (" (small)" if l.get("small") else " (creature)" if l.get("creature") else "") + (f", with {l['with']}" if l.get("with") else "") + (f". {l['how']}" if l.get("how") else ""))
    else:
        raise SystemExit(__doc__)
