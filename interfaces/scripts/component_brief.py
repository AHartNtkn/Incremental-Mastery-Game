"""The brief for one job on one component (procedure/tasks.md, jobs 2 and 6).

    python3 scripts/component_brief.py <subject> <component> design <1|2|3>
    python3 scripts/component_brief.py <subject> <component> build <design file>
    python3 scripts/component_brief.py <subject> <component> play <parts json> [<parts json> ...]

It hands over the skills' rules from the graph and nothing about where the subject's tasks came from.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
subject, kind, job, *rest = sys.argv[1:]
nodes = {n["id"]: n for n in json.loads((ROOT / "content" / subject / "dag.json").read_text())["nodes"]}
pruned = json.loads((ROOT / "content" / subject / "dag.json").read_text())["pruned"]
plan = json.loads((ROOT / "interfaces/src/library" / subject / "plan.json").read_text())["components"]
c = plan[kind]
OUT = f"/mnt/project-files/components/{kind}"
FILE = f"interfaces/src/library/{subject}/{kind.replace('-', '_')}.tsx"

KEEP_OUT = f"""Do not open: content/ (any of it), docs/theory/, archive/, /mnt/project-files/ except {OUT}/, the repository's git history, or the web.
Everything you need of the skills is in this brief. No subagents, no commits: whoever gave you this job does those."""

STARTS = {
    "1": "Start from AMOUNTS: the pieces are the quantity or the thing itself, as stuff the hands can heap, pour, split, join, fill or trade.",
    "2": "Start from SHAPE AND PLACE: what matters is where things lie, how they fit, line up, cover, stretch or overlap.",
    "3": "Start from A MACHINE OR A MOTION no textbook, worksheet or usual classroom aid has: something that is turned, threaded, balanced, unrolled, locked, launched, sorted by weight. Surprise us, as long as the idea gets clearer by it.",
}


def rules():
    out = ["The skills, each with the rule that defines it. A name can be read in more than one way; the rule settles it. The",
           "rules were written to take a program apart, not to be shown to a player: do not copy their squares, letters or layout.", ""]
    for s in c["skills"]:
        out.append(f"- {s} \"{nodes[s]['title']}\": {nodes[s]['rule']}")
    before = sorted({p for s in c["skills"] for p in nodes[s]["prereqs"]} - set(c["skills"]))
    if before:
        out += ["", "Skills the player already has when these are learned:"]
        out += [f"- {s} \"{nodes[s]['title']}\": {nodes[s]['rule']}" for s in before]
    names = {t.split("(")[0].strip() for s in c["skills"] for t in nodes[s]["rule"].replace("==>", ",").split(", ")}
    used = [v for k, v in pruned.items() if k.split(".")[0].split(":")[0] in names]
    if used:
        out += ["", "Steps the rules call on that the player can already do:"] + [f"- {v}" for v in used]
    out += ["", "What this comes to: " + c["is"], "", "Values it must take: " + c["values"]]
    for k, label in (("outlet", "What other components take from it: "), ("uses", "Other components: "), ("embed", "Size: ")):
        if k in c:
            out.append(label + c[k])
    if c.get("scene"):
        out.append(f"It is a scene: it stays in view at the top, at most 776 by 260, while tools ({', '.join(c['tools'])}) are used on the bench below, "
                   "and values are carried between them. It works nothing out itself that one of its tools is for.")
    else:
        out.append("It is a tool, at most 776 by 404 whatever the values: it works alone on the table, and other components' values are carried into it and out of it.")
    return "\n".join(out)


GOVERN = f"""Read first, in the repository at {ROOT}:
- procedure/content-creation.md, the section "Components", and the two paragraphs before it.
- interfaces/README.md, all of it. "The interfaces", "Aim high", "Several designs first", "Built to be contained" and "Components work on any values" govern this job.
- AGENTS.md, "Quality standards"."""

if job == "design":
    print(f"""You are one of several designers who, independently, each design the component "{c['name']}" for a game that teaches by handling things on screen. You write a short design. You build nothing.

{GOVERN}
- interfaces/src/library/table.tsx, the comments and the types down to `Kinds`: what a component can do on the table. A piece is dragged and let go in a zone, or slides along a track with the picture following live. There are no clicks, no typing and no timers.

{rules()}

{STARTS[rest[0]]}

Think of several genuinely different designs from that start, weigh them against the rules, and write down only the best. Hard points most designs fail on:
- The player supplies whatever can be wrong. Known facts (the times tables, adding two digits, what is even, which digit is larger) may be carried out by the screen when the player puts the pieces together; everything the skills are about may not. Go through each skill and say what a player who can't do it would leave wrong.
- Nothing shows the answer or a right place before the move. While a piece is carried, all the places it can go look alike.
- A wrong move is as possible as a right one, and shows itself only in how things then lie.
- At the largest values every piece is still at least 30 pixels to grab and every numeral at least 16 pixels tall, within the size above.
- The fewer drags for a skilled hand the better. Count them at the largest values.
- Written numbers look the same on every component: a strip of digits, each in its plain square (interfaces/src/library/look.tsx). They are not coloured by place, since that would show which digits belong together. Use other pictures wherever they make the idea clearer.

{KEEP_OUT}

Write {OUT}/design-{rest[0]}.md, at most 700 words: the idea in two sentences; the pieces; every kind of drag, with which skill it is a step of (or none) and where it is let go; what a wrong move looks like for each skill; a sketch of the layout with sizes in pixels; the play walked through drag by drag on one small and on the largest values, with the number of drags; and any better design a rule stopped you from proposing, with the rule. Your final message is one line: the idea.""")
elif job == "build":
    print(f"""Build one component of the game's shared library, "{c['name']}", to the design in {rest[0]}. It is your whole job.

{GOVERN}
- interfaces/src/library/table.tsx, look.tsx and digits.tsx, all of each: the table your component lives on, the shared look, and the rack of digits. The rack in digits.tsx is only for a digit the player tries and the pieces then act on, never for putting a worked-out answer into a blank ("No textbook questions"): where your design would need that, find another idea. A word to choose, a result to carry off, an empty place for a missing number and a mark on what is asked about are drawn by look.tsx. The drag library underneath is node_modules/dragology (docs/AGENTS.md); the table makes all drags from your `drops`, so you never call it, but its rules for drawing hold: position with transform (never x/y), give an id to everything that can come, go or move, no React keys, no fragments.
- The components already in interfaces/src/library/{subject}/, to see how the types are used and which common parts to reuse (how a value is chosen, how pieces join), never for what idea yours should be built on.

{rules()}

Write {FILE}, exporting a `Kind` with kind "{kind}" and name "{c['name']}", and {FILE.replace('.tsx', '.test.tsx')}, which plays whole right solutions on several values and at least one wrong one per skill, through `drops`, and checks what is left at the end. Touch no other file, except a shared one (table.tsx, look.tsx) when your component cannot be built without it: then tell me instead of changing it.

- `skills` names every skill of the brief, each with the drag that is its step. Every drop that works a skill's pieces carries that skill; laying things out is "move".
- `drops` offers wrong moves exactly like right ones. Never leave out a drop because it is wrong. The component never tells the player that something is right or wrong.
- Numbers are strings ("407", "3.50"), type number. Every given may be missing: its place is then an empty inlet that takes a value carried in, and a player must see that something goes there. Results are outlets. Alone on the table a result has nowhere to go, so draw a grip or a frame for carrying it off only when `ui.can(piece)`.
- Nothing is drawn that a player would take for a handle, a target or a button and that is none; what can be dragged looks as if it can.
- Whatever a player puts down can be taken up again or put down anew where that makes sense.
- Depart from the design where the screen shows it does not work, and say so.
- At most a few words on the picture, and none that say how to do the skill.

Check, from interfaces/:
- KIND={kind} npx vitest run src/library/kinds.test.tsx src/library/{subject}/{kind.replace('-', '_')}.test.tsx
- npx tsc --noEmit   (other people's unfinished files may show errors; yours may not)
- node --import tsx scripts/look.ts {subject} '[{{"kind":"{kind}","givens":{{...}}}}]' {OUT}/build '<moves>' --state
Look at the pictures with the Read tool: the start, a carried piece, the middle and the end, on the smallest and the largest values, with your own mouse moves through a whole solution. Text or pieces that overlap, are cut off, tiny, crooked or drab are faults. Then look at the whole of it once more and ask whether you are proud of it. Fix what you are not proud of.

{KEEP_OUT} Do not open the other designs or any playtest.

Your final message, at most 200 words: what each drag is, where you left the design and why, what you are not sure of, and for two sample values the parts json and the moves of a whole right solution.""")
elif job == "play":
    parts = "\n".join(f"- {p}" for p in rest)
    print(f"""Playtest one piece of a game from the screen alone, as a player would. It is "{c['name']}". It is a component, not a puzzle: it has no goal of its own and never says whether you are right. A player learning with it would know this: {c['is']}

First read interfaces/README.md in {ROOT}, the standards every piece is built to, and never count against the piece something those standards leave out on purpose. Read no code, no notes and no other file.

Play with this, from {ROOT}/interfaces:
  node --import tsx scripts/look.ts {subject} '<parts>' /tmp/play-{kind}-$RANDOM '<moves>'
<moves> is the whole play from the start as a JSON list: [x1, y1, x2, y2] presses at the first point of the picture, carries to the second and lets go; a fifth entry 1 also takes a picture while still held; "undo" takes back the last move. It prints the pictures' paths; look at them with the Read tool. Do not use --state. Add a move or two at a time, look, and go on; before you plan many moves at once, know what one does.
<parts>, each a fresh game:
{parts}

In each: first say what you think the pieces are and do, from the picture alone. Then try to do what the piece is for, to the end. On one of them also do it wrong on purpose, in the way someone who can't do it would, and take a move back. Then try to get the right result without the skill: by trying everything, by following outlines, sizes or positions.

Report, at most 350 words:
1. Did each reach a right result? In how many moves?
2. What you could not read, reach or make sense of, each with the picture's path and coordinates, worst first.
3. Whether the screen gives something away, or does for you what the skill is.
4. What was good to handle.
5. Would a player enjoy it even if nothing were being tested? Answer yes or no first, then why. Working without faults is not a reason for yes.
6. A score out of 10 for how it is to play, and what would most raise it.""")
else:
    sys.exit(__doc__)
