#!/usr/bin/env python3
"""What one component maker is given (procedure/tasks.md job 4; note 169), and the judge it checks moves with.

    python3 procedure/component_brief.py <subject> design <skill id> <k>     # designer k's brief: a short design, no code
    python3 procedure/component_brief.py <subject> brief <skill id>          # the builder's brief, for the chosen design
    python3 procedure/component_brief.py <subject> judge <rule> <inputs> <result>   # right / wrong / out
    python3 procedure/component_brief.py <subject> sorts <value>             # the sorts a value is in
    python3 procedure/component_brief.py <subject> base <rule> <inputs> <result>    # the base entry a step on these values is, or own (once content/<subject>/procedure/tools/base_map.py exists)
    python3 procedure/component_brief.py <subject> todo                      # skills with no component yet, contained ones first

The brief is written by code from what may cross to the making side (tasks.md, "What crosses between
them"): the skill's definition and those of the skills it contains (skills.json), the player-facing words
of its own steps (names.json), each own step's signature (its role and arity, from the step library, with
no comment or example from it), and the library's index. Nothing from the collected problems or their
solutions is read. `judge` and `sorts` answer only a verdict, so a maker can try a rule on values of its
own without seeing the step library's source.
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "procedure"))
import construct  # noqa: E402

# What a maker reads, by path and paragraph title; the brief names them and pastes none of them (AGENTS.md,
# "Briefing another thread").
GOVERNING = [
    ("procedure/P.md", ["Step 5: build each skill's component", "Every skill can be done with pieces",
                        "Methods don't assume what a skill looks like"]),
    ("interfaces/README.md", ["every paragraph"]),
    ("docs/theory/163-tests-a-component-is-judged-by.md", ["§3, the tests a component is judged by"]),
    ("docs/theory/169-how-components-fit-inside-each-other.md", ["§2 and §3, the framework's contract"]),
    ("AGENTS.md", ["One thing at a time", "Makers focus; the orchestrator keeps the library", "Would you be proud of it?"]),
]
# What a maker never opens (tasks.md jobs 1 to 3 and "What crosses between them").
NEVER = ["content/<subject>/procedure/ (all of it: the collected problems, their solutions, the step library's source and the skill side's tools)",
         "content/<subject>/dag.json notes", "docs/theory/archive/ answers about this subject's sources"]


def load(subject):
    c = ROOT / "content" / subject
    skills = json.loads((c / "skills.json").read_text())
    names = json.loads((c / "names.json").read_text())
    P = construct.signature(c / "procedure")
    return skills, names, P


def library_index(subject):
    """The skill ids the library has a component for (interfaces/src/library/index.ts)."""
    src = (ROOT / "interfaces/src/library/index.ts").read_text()
    m = re.search(rf"{re.escape(subject)}\s*:\s*\{{(.*?)\}}", src, re.S)
    return set(re.findall(r'"([^"]+)"\s*:', m.group(1))) if m else set()


def signature(P, rule):
    pr = P.PRODUCTIONS.get(rule)
    if pr is None:
        return "not in the step library"
    arity = pr.get("arity")
    return f"role {pr.get('role')}, " + (f"{arity} input{'s' if arity != 1 else ''}" if arity is not None else "any number of inputs")


def rule_inputs(subject, sid):
    """Each of sid's rules: the names of the inputs the judge takes, read from the rule's signature."""
    import inspect
    try:
        import rules as R
        rs = R.load(str(ROOT / "content" / subject))
    except Exception:
        return {}
    out = {}
    for r, rule in rs.get(sid, {}).items():
        f = rule.get("check") or rule.get("run")
        ps = list(inspect.signature(f).parameters.values())[1 if "check" in rule else 0:]
        out[r] = [q.name for q in ps if q.kind in (q.POSITIONAL_OR_KEYWORD, q.KEYWORD_ONLY)]
    return out



def definition(subject, sid, d, names, P):
    takes = (d["takes"] if isinstance(d["takes"], str) else ", ".join(d["takes"])) if "takes" in d else ("the givens of the skill it chooses to use" if sid.startswith("choose:") else "(none listed)")
    lines = [f"- takes: {takes} (the picture stays readable and usable for every one of these, the largest included: interfaces/README.md, \"Components work on any values\")"]
    for g, k in (d.get("givens") or {}).items():
        if isinstance(k, str):  # a subject whose definitions give each given's kind in words
            lines.append(f"  - `{g}`: {k}")
            continue
        lines.append(f"  - `{g}`: written as {' or '.join(k.get('written', ['?']))}"
                     + (f"; step-library sorts {', '.join(k['sorts'])}" if k.get("sorts") else ""))
    lines += [
             f"- produces: a result judged by the checker `{d['produces']}`" if "produces" in d else "- produces: (none listed)",
             f"- contains: {', '.join(f'`{x}`' for x in d['contains']) or 'no other skill'}"]
    if d.get("extras"):
        lines.append(f"- some of its problems also use (extras): {', '.join(f'`{x}`' for x in d["extras"])}")
    if d.get("result"):
        lines.append(f"- its result is {d['result']}")
    # Each rule's input names (added 2026-12-16). 1. The failure: in a round of eight makers on four skills, every
    # maker had to guess the judge's input names by probing it or reading its error messages. 2. The names are only in
    # the rules' code, which makers never open. 3. One lookup per rule. 4. Remove when the definitions state them.
    ins = rule_inputs(subject, sid)
    for r, w in (d.get("rules") or {}).items():
        names_ = f" (judge inputs by name: {', '.join(f'`{n}`' for n in ins[r])})" if ins.get(r) else ""
        lines.append(f"- rule `{r}`: {w}{names_}" if r != "result" else f"- what it produces from its givens (rule `result`): {w}{names_}")
    for r in d.get("own_steps", []):
        lines.append(f"- own step `{r}`: \"{names['types'].get(r, '(no words yet)')}\"; {signature(P, r)}")
    if sid.startswith("choose:"):
        lines.append("- its step is choosing which of the skills it contains to use")
    return "\n".join(lines)


def brief(subject, sid):
    skills, names, P = load(subject)
    defs = skills["skills"]
    if sid not in defs:
        sys.exit(f"{subject} has no skill {sid!r}")
    d, have = defs[sid], library_index(subject)
    out = [f"# Build the component of one {subject} skill: `{sid}`", "",
           "Your whole job is this one component (procedure/tasks.md job 4), built to the design the orchestrator chose, "
           "which your task names. Where building it shows the design breaks a rule, keep the rule and report it "
           "(interfaces/README.md, \"When a rule seems to stand in the way\"). Read these first, and build to them:", ""]
    out += [f"- `{p}`: " + "; ".join(f"\"{t}\"" if not t.startswith(("§", "every")) else t for t in ts) for p, ts in GOVERNING]
    out += ["", "Never open: " + "; ".join(x.replace("<subject>", subject) for x in NEVER) + ".", "",
            "## The skill", "", definition(subject, sid, d, names, P), ""]
    used = d["contains"] + [c for c in d.get("extras", []) if c not in d["contains"]]
    if used:
        out += ["## The skills it contains, and those some of its problems also use", "",
                "Use each one's component from the library inside yours (`call`, `drawCall`) wherever the method does that "
                "skill's step, in every case that does; never copy it, and never do its step yourself (note 169 §2). Whatever "
                "it shares with yours appears once and is acted on directly (interfaces/README.md, \"Built to be contained\"). "
                "The framework's means: a given your screen only displays is passed in `call`'s `shown`, and it doesn't draw it; "
                "a given that is also a piece the player moves in it is left out of `shown`, and drawn by it alone once it "
                "is called (draw yours only before that, under the same id, so it moves across). Its result pieces (`resultPieces`) are yours to act on: `drawCall`'s `carry` gives your own drag "
                "to one, and `place` puts any of its pieces where your screen needs it, including the places its result lands "
                "in, which can serve as your own. Never restate its result in pieces or places of your own: a step of yours "
                "that only moves its result to where its result already says it belongs is not a step (interfaces/README.md, "
                "\"The interfaces\"); where the method's own step only gathers contained results, it has no drag, and your "
                "result is read from theirs.", ""]
        for c in used:
            out += [f"### `{c}`" + ("" if c in have else " (no component yet: report this, don't build it)"), "",
                    definition(subject, c, defs[c], names, P), ""]
    users = [k for k, v in defs.items() if sid in v["contains"] or sid in v.get("extras", [])]
    if users:
        out += ["## The skills that use it", "",
                "Your component will sit, unchanged, inside the components of these skills, where the player does this "
                "skill as one step of a longer job and its result feeds that job (interfaces/README.md, \"Components are "
                "building blocks, not problems\" and \"Built to be contained\"). Design it so it still reads and works there, "
                "at the smaller size the caller gives it (`drawCall`'s `frame`). A given the caller already shows arrives "
                "named in your state's `shown`: draw it only where `shows(state, name)` is true. A caller leaves out of "
                "`shown` any given that is a piece the player moves in your component, so you always draw those. Name the pieces that make "
                "up your result in `resultPieces`, so the caller's own steps can act on them directly; and since a caller "
                "may `place` any of your pieces elsewhere, draw each result piece and each place it lands in as its own "
                "piece with an id.", ""]
        out += [f"- `{u}`: takes {defs[u]['takes']}; produces {defs[u]['produces']}" for u in users] + [""]
    out += ["## Base", "", "What every player can already do, never a step of yours: " + "; ".join((f"`{b['id']}` (takes {b['takes']}; gives {b['gives']})" if isinstance(b, dict) else f"`{b}`") for b in skills["base"])
            + ". Whether any other step is the player's or the base's depends on its values (P, \"Where the graph starts\"): "
            "the same rule can be base on small values and the player's on larger ones. A base step is recorded as the base's, "
            "not as a step of this skill, but the player still takes it, exactly as a skill's step: the component never does "
            "anything by itself that the player couldn't predict without working it out, a base step included, and the steps "
            "it leaves the player are those of this skill's own method (interfaces/README.md, \"The interfaces\"). The same gesture serves every value, so nothing before the move tells base values from others. In an own step on values that are not base, a player who can't do the step would leave a wrong result, other than by a slip of the hand (interfaces/README.md, \"The interfaces\"). "
            + (f"Ask which a step is with `python3 procedure/component_brief.py {subject} base <rule> '<inputs json>' '<result json>'`, "
               "and make your component decide it the same way; its test checks that on values of both kinds."
               if (ROOT / "content" / subject / "procedure" / "tools" / "base_map.py").exists() else
               "No tool answers which a step is yet: decide it from the base list's own words, say in your report how you read "
               "them, and have the component's test check that on values of both kinds."), "",
            "## What you hand back", "",
            f"- `interfaces/src/library/{subject}/{module_name(sid)}.tsx`: a `ComponentDef` (framework.ts) with `skill: {json.dumps(sid)}`.",
            f"- Its entry in `interfaces/src/library/index.ts` under `{subject}`.",
            "- Its `moves(state)`: every state one drop in it leads to, the same target states its drag specs offer, and "
            "`dragged(to)`: the id of the drawn piece whose drop leads to `to` (note 169 §3).",
            "- A test beside it that starts it on givens of your own and checks with the judge that what the player builds "
            "agrees with the skill: a finished result against rule `result`, and the work of each own step, whether your moves "
            "do it in one move, several or as part of a larger one, against that step's rule. The rules say what the skill does, "
            "not how finely your moves divide it.",
            (f"- Check with `python3 procedure/rules.py judge content/{subject} {sid} <rule> '<inputs json, by name>' '<result json>'`: "
             "it prints right, wrong or out, and nothing else."
             if d.get("rules") else
             f"- Check with `python3 procedure/component_brief.py {subject} judge <rule> '<inputs json>' '<result json>'`."),
            *([f"- See the taught method worked on givens of your own: from `content/{subject}/procedure`, run "
               f"`python3 tools/problems.py solve '<skill id>' '<givens json>'` (run it; don't open the folder's files)."]
              if (ROOT / "content" / subject / "procedure" / "tools" / "problems.py").exists() else []),
            f"- Look at it, and drag it: from `interfaces/`, `node --import tsx scripts/look.ts {subject} '<skill id>' '<givens json>' <out dir> '[[x1,y1,x2,y2], ...]'` "
            "writes a screenshot before and after each drag and prints each drop's records. Look at every screenshot.",
            "- In your report, for each own step: the drag or drags that do it, what the player supplies in them, and why a player "
            "who can't do the step would leave a wrong result in them, other than by a slip of the hand (note 163 test 2).",
            # The self-check (added 2026-12-16). 1. The failure: in two rounds, four of six factor_pairs makers drew n tiles
            # that poured into rows by themselves, which does the division for the player, though interfaces/README.md
            # ("The interfaces") rules it out; makers read the rule but never tested their own design against it. 2. Only the
            # maker sees its design before it is built; a playtest finds it only after the work is done. 3. It is one list
            # written before building. (2026-12-17: two of four time makers defended a clock that borrowed the hour or flipped
            # a.m./p.m. by itself as "how a real clock works"; the sentence on real objects answers that. 2026-12-17: makers then
            # hid the count a drag had reached and put unit blocks in alphabetical order; the last two sentences answer that.) 4. Remove it when two rounds of makers built without it break the rule no more often.
            "- Before you build, list every change your design makes on screen by itself (anything that moves, fills, counts, "
            "joins, snaps or appears without the player's hand putting it there), and for each, say how a player who has not "
            "yet worked out this skill's steps could predict it at a glance, a base step's result included (the player still takes "
            "base steps). That a real object would do the same, as a clock's hands are geared together, is no reason: what "
            "counts is whether the player could tell the outcome without working it out. Anything they couldn't, such as pieces that settle "
            "into rows and so show a quotient, a remainder or whether something divides, does that working out for them "
            "(interfaces/README.md, \"The interfaces\"): change the design so the player does it. Put the list in your report. "
            "Two things the rule doesn't take away: showing what the player's own move has produced so far, such as how "
            "many columns their drag has reached, is pieces showing what the learner's moves produced (interfaces/README.md, "
            "\"The interfaces\"), never the interface doing a step; and a layout that is the same for every problem, such as "
            "units in place-value order, isn't chosen by the answer (P step 5 rule 2). Hiding either makes the design "
            "harder to use and protects nothing.",
            # Steps of several drops (added 2026-12-16). 1. The failure: in a round of eight makers, four bent their
            # designs to make each step one drop because the packager doesn't replay `part` drops yet: number pads close
            # to typing, a clock whose geared hands did the borrow, tools that turned themselves. 2. Makers read the
            # packager's limit as a rule; only the brief tells them it is not. 3. One sentence. 4. Remove once the
            # packager replays steps of several drops.
            "- A step may take several drops (framework.ts `part` for each drop before the one that finishes it). The "
            "packager doesn't replay those yet; that is the library keeper's to fix, so never squeeze a step into one drop, "
            "or let the screen finish it, to suit the packager: build the design the step needs and say so in your report.",
            # Posing the problems on the component (added 2026-12-09). 1. The failure: multiply's component,
            # handed back, worked out its own step pv.term itself, so a guesser passed every posing; nothing showed it until
            # packaging. 2. It can't be prevented at the source: whether a drop leaves the player a choice depends on the
            # component's whole state space, which only replaying the skill's problems on it shows. 3. The packager is
            # the stage's own tool and runs in seconds, against a component rebuilt after packaging. 4. Removed if it
            # catches no real problem in its first 20 components.
            *([f"- Pose the skill's problems on it: from `interfaces/`, `npm run -s package-library -- {subject}`. Every finding that "
               "names this skill is yours to clear: a problem the component can't do as its worked solution does it, an own step the "
               "component works out itself (note 163 test 2), or a guessing rate above MAX_GUESS (note 170)."]
              if (ROOT / "content" / subject / "procedure" / "solved" / f"{sid}.json").exists() else []),
            "- If no component can pass note 163 tests 1 and 2 for some own step, build nothing and report the step and why.", ""]
    path = ROOT / "interfaces" / "src" / "library" / subject / f"{module_name(sid)}.tsx"
    if path.exists():
        out += ["## The file there now", "", f"`{path.relative_to(ROOT)}` was built for an earlier definition of this skill. "
                "Build the component again to the definition above; keep only what still meets it.", ""]
    return "\n".join(out)


def base_verdict(subject, rule, inputs, result):
    """Whether one step on these values is in the subject's base (P, "Where the graph starts"): the base entry it
    is, or "own". Only the verdict crosses; the entries' bounds stay with the skill side. It answers for the step
    alone: a step inside a whole call that is base (such as a product at most 100) is base too, and such a problem
    is not posed as the skill's (note 170 §4)."""
    sys.path.insert(0, str(ROOT / "content" / subject / "procedure" / "tools"))
    import base_map
    return base_map.step_base({"rule": rule, "result": result}, inputs) or "own"


def case_order(defs):
    """The skills in an order where each comes after those it contains, and after those its cases use wherever
    that closes no cycle; the cycles of case uses are reported on stderr."""
    import graphlib
    deps = {s: set(d["contains"]) for s, d in defs.items()}
    later = []
    for s, d in defs.items():
        for c in d.get("extras", []):
            deps[s].add(c)
            try:
                tuple(graphlib.TopologicalSorter(deps).static_order())
            except graphlib.CycleError:
                deps[s].discard(c)
                later.append((s, c))
    for s, c in later:
        print(f"revisit {s} once {c} has its component (their case uses form a cycle)", file=sys.stderr)
    return list(graphlib.TopologicalSorter(deps).static_order())


def module_name(sid):
    """A file name for a skill id: its characters kept where a path allows them."""
    return re.sub(r"[^A-Za-z0-9_]+", "-", sid.replace("#", " m")).strip("-")


# Where each of a skill's independent makers starts (procedure/tasks.md job 4: "each started from a different
# idea of what the skill's pieces could be"). Maker k gets STARTS[k % len(STARTS)].
STARTS = [
    "the skill's objects as a physical material the hands work directly: something that can be cut, folded, poured, "
    "stacked, bent or dealt out",
    "the skill's idea as space and shape: where things sit, how they line up, fit together or cover one another",
    "the skill's idea as motion or rhythm: something that moves, repeats, swings or turns, and lands somewhere",
    "two or more linked views of one object, each of which the hands can work, so that working in one shows the "
    "consequence in the other",
]


def start_section(k):
    return ("\n## Your starting point\n\nYou are one of several makers each writing a design for this skill's component "
            "independently (procedure/tasks.md job 4). Start your designs from " + STARTS[k % len(STARTS)]
            + ". It is where you start, not a limit: if the best design you find leaves it behind, write that.\n")


def design_brief(subject, sid, k):
    """Designer k's brief (procedure/tasks.md job 4): everything the builder reads about the skill, and a short design
    to write instead of code. The orchestrator drops designs that break a rule on paper and has the best built."""
    b = brief(subject, sid)
    head = b.split("## What you hand back")[0]
    skills, _, _ = load(subject)
    takes = skills["skills"][sid].get("takes", "")
    return head + "\n".join([
        "## What you hand back", "",
        "A short design, in words and at most a rough sketch: no code, and nothing built or run. Write several designs first "
        "(interfaces/README.md, \"Several designs first\"), and hand back the best, with a line on each one you dropped and why. "
        "The design says:", "",
        "1. What the pieces are and what the hands do, for each of the skill's own steps (and each base step the player takes), "
        "including any linked views.",
        f"2. A walk through it at the largest values the skill takes ({takes}): how many drags the whole skill takes there, how "
        "large on screen the smallest piece the player must grab or aim at is, and how the player reads what they have made.",
        "3. Everything the design changes on screen by itself (anything that moves, fills, counts, joins, snaps or appears "
        "without the player's hand putting it there), and how a player who hasn't worked out the skill's steps could predict "
        "each one at a glance. That a real object would do the same is no reason. Showing what the player's own move has "
        "produced so far, and a layout that is the same for every problem, are allowed (interfaces/README.md, \"The interfaces\").",
        "4. For each own step, why a player who can't do it would leave a wrong result, other than by a slip of the hand (note 163 "
        "test 2); and how a player without the skill could try to skip the work or guess, and what that leaves them with.",
        "5. Which rule, if any, the best design you found would have broken, and what you chose instead (interfaces/README.md, "
        "\"When a rule seems to stand in the way\").", "",
    ]) + start_section(k)


def main(argv):
    if len(argv) < 2:
        sys.exit(__doc__)
    subject, cmd, rest = argv[0], argv[1], argv[2:]
    if cmd == "brief" and len(rest) == 1:
        print(brief(subject, rest[0]))
    elif cmd == "design" and len(rest) == 2:
        print(design_brief(subject, rest[0], int(rest[1])))
    elif cmd == "judge" and len(rest) == 3:
        _, _, P = load(subject)
        print(construct.judge(P, rest[0], json.loads(rest[1]), json.loads(rest[2])))
    elif cmd == "base" and not (ROOT / "content" / subject / "procedure" / "tools" / "base_map.py").exists():
        sys.exit("No tool answers which a step is yet: decide it from the base list's own words (see your brief).")
    elif cmd == "base" and len(rest) == 3:
        print(base_verdict(subject, rest[0], json.loads(rest[1]), json.loads(rest[2])))
    elif cmd == "sorts" and len(rest) == 1:
        _, _, P = load(subject)
        print(json.dumps(construct.sorts_of(P, json.loads(rest[0]))))
    elif cmd == "todo" and not rest:
        skills, _, _ = load(subject)
        have = library_index(subject)
        # a component uses those of the skills it contains, so they come first (contains is acyclic: it is the
        # graph's edges). Skills some cases use come first too where that closes no cycle; a skill in a cycle of
        # case uses is built without the later ones and revisited once they exist (note 169 §2).
        todo = [s for s in case_order(skills["skills"]) if s not in have]
        print("\n".join(todo))
        print(f"{len(todo)} of {len(skills['skills'])} skills have no component", file=sys.stderr)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
