"""Theory review 1 of note 110 (round 1, reader A): reproduces the quotes the review cites
from git objects at 8ca44f12 and runs an exhaustive model of note 110 §5's rule.

Run from the repository root: python3 docs/reviews/theory/110-undo-and-test-tries-review-1-check.py
"""
import subprocess

REV = "8ca44f12"

def show(path):
    return subprocess.run(["git", "show", f"{REV}:{path}"], capture_output=True, text=True, check=True).stdout

def quote(path, needle):
    text = show(path)
    for n, line in enumerate(text.splitlines(), 1):
        if needle in line:
            print(f"  {path}:{n}: {line.strip()[:160]}")
            return
    raise SystemExit(f"not found in {path}: {needle!r}")

print("1. Quotes (B1, B2, B3, E1)")
N = "docs/theory/110-undo-and-test-tries-resolution.md"
for s in ["A site holds", "No further try may happen at that site", "An undo is declined when the commit",
          "is one try there, accepted or refused", "It is not a new choice", "whatever happened to the earlier",
          "The value is three tries", "Tries** (commits made", "cap.tries_per_site = 3"]:
    quote(N, s)
quote("docs/theory/68-lesson-refusal-bound-resolution.md", "Scored tests (§4 item 3) are not changed here")
quote("docs/theory/68-lesson-refusal-bound-resolution.md", "It rises with a second try after a refusal")
quote("docs/theory/68-lesson-refusal-bound-resolution.md", "Some law in the range encodes the unit only at a third try")
quote("interfaces/src/engine/compile.ts", "if (String(m.args[1]) !== rightOf.get(st.sig)) return { state: { ...s, wrong")
quote("interfaces/src/engine/compile.ts", "if (!(st.sig in s.done) && st.deps.every")
quote("interfaces/src/engine/compile.ts", "budget: Math.max(...methods.map((m) => m.steps.length))")
quote("game/src/content/stub.ts", "budget: Infinity, goalLeaves: 1, site: (_s, m) => m.kind")
quote("game/src/content/stub.ts", "accepts: (_s, m) => Number.isInteger(Number(m.args[0]))")
quote("game/src/content/fallback.ts", "budget: Infinity, goalLeaves: 1, site: (_s, m) => m.kind")
quote("interfaces/src/engine/guide.ts", 'if (!s) return { matches: false, message: "The guide is finished."')
quote("interfaces/src/engine/session.ts", "const site = guideRec ? `guide:${guideRec.step}`")

LIMIT = 12

def run(s, mode, budget, undo_rule, decline_exhausted=False):
    """A compiled item with one method, a chain of s sites (compile.ts: a wrong commit in a test
    is kept and its step stays enabled; in a lesson or guide it is refused). Rule 5 of note 110:
    tries counted per site, the third refused try ends a lesson, an undo is declined when the
    withdrawn commit was the site's third try ('third', the text) or any try from the third on
    ('ge3'), and a test commit is declined at kept = budget. decline_exhausted: a commit at a site
    with three tries is declined in every mode (not in the note). Returns the largest tries, undos,
    refusals and tries at one site over every execution, or 'unbounded'."""
    best = {"tries": 0, "undos": 0, "refusals": 0, "at_one_site": 0}
    todo, seen = [((0, (0,) * s, (), False), 0, 0, 0)], set()
    while todo:
        node = todo.pop()
        if node in seen:
            continue
        seen.add(node)
        (done, tries, hist, ended), T, U, R = node
        for k, v in (("tries", T), ("undos", U), ("refusals", R), ("at_one_site", max(tries))):
            best[k] = max(best[k], v)
        if max(tries) > LIMIT:
            return f"unbounded (a site passed {LIMIT} tries)"
        if ended:
            continue
        if done < s and not (decline_exhausted and tries[done] >= 3):
            x = done
            for right in (True, False):
                t2 = list(tries); t2[x] += 1; idx = t2[x]; t2 = tuple(t2)
                if mode == "test":
                    if len(hist) < budget:
                        todo.append(((done + right, t2, hist + ((x, idx, right),), False), T + 1, U, R))
                elif right:
                    todo.append(((done + 1, t2, hist + ((x, idx, right),), False), T + 1, U, R))
                else:
                    todo.append(((done, t2, hist, idx >= 3), T + 1, U, R + 1))
        if hist:
            x, idx, right = hist[-1]
            if not ((idx == 3) if undo_rule == "third" else (idx >= 3)):
                todo.append(((done - right, tries, hist[:-1], False), T, U + 1, R))
    return best

print("\n2. Exhaustive model, chain items with budget = s")
for s in (1, 2, 3):
    for mode in ("lesson", "test"):
        for rule in ("third", "ge3"):
            for dex in (False, True):
                print(f"  s={s} {mode:6} undo declined at try {'=3' if rule == 'third' else '>=3'}"
                      f" decline commit at exhausted site={dex!s:5}: {run(s, mode, s, rule, dex)}")

print("\n3. B2: a lesson at one site, right then undone, then two misses")
seq = ["right", "undo", "wrong", "wrong", "right"]
for name, counts_undone in (("note 110 (every commit a try)", True), ("note 68 (refusals only)", False)):
    tries = refusals = 0; out = "open"
    for a in seq:
        if a == "undo":
            continue
        if a == "right":
            tries += 1
            if out == "open" and a is seq[-1]:
                out = "passed at the 4th response"
        else:
            tries += 1; refusals += 1
            n = tries if counts_undone else refusals
            if n >= 3:
                out = f"ended, failed, after {refusals} refusals with reasons"; break
    print(f"  {name}: {out}")
