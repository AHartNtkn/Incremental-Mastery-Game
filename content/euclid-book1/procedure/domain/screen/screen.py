"""The screen of every admitted question (note 134 C1-C4; note 39 S3; note 50 H1, H4).

    python3 content/euclid-book1/procedure/domain/screen/screen.py [<OCR dir>]

Each <document>.tsv in this folder holds one row per item part of the
forms that document prints, with these tab-separated columns:

    form     the form's id (forms.tsv in this folder names it)
    item     the item number on the paper
    part     a, b, ... when one item asks for several results
    lines    the line span in the document's OCR text (<id>_djvu.txt), e.g. 333-344
    verdict  R:<ref>        reproducing: a statement of the text (H4), weight 0
             O:<notion>     out: the statement needs a notion Book I does not
                            have (note 134 C4; DOMAIN.md "The trace test")
             U:<why>        no Book-I-only solution written yet: undecided
             D:<keys>       in D: a Book-I-only solution exists; its sketch,
                            the productions it applies, comma-separated
    result   for a D row, the requested result in our words: the whole statement, with
             no reference to a numbered statement, book, paper, document or year
             (build.py refuses one that has; it is all the skill side reads of the row)
    remark   the screener's notes: references, readings, the state of the text, routes

choices.tsv holds the D rows sketched at the grain of their choices (note 134 §4): one row
per part, keyed by doc, form, item and part, with

    choices  every choosing step of the sketch with the step it is for, `<rule>><rule it is for>`,
             comma-separated, by note 147 §4: a base gesture, or a proposition, taught construction
             or lemma whose result a later one of those reaches; a proposition-level step no later
             proposition-level step reaches has none. The key is `aux:<rule>` (note 151 §4); what
             the choice is for is kept as the sketch's evidence that the rule chooses there.
             A row may leave out choices whose key a full trace already has; empty, it says the
             part's steps that the bound held choose nothing
    remark   the route and anything the sketch leaves unsure

With an OCR folder, the item text is read from the lines given and printed
with any row whose span is empty. Without one, the script counts verdicts,
lists every production key the D sketches use that is not a unit of the current split
(../../split.json), and for the where-to-apply keys reports how many D rows are sketched at
the grain of their choices, every key those sketches add, and how many unsketched rows the
bound of note 134 C6 clears.
"""
import csv
import glob
import json
import os
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
COLS = ["form", "item", "part", "lines", "verdict", "result", "remark"]


def rows():
    out = []
    for f in sorted(glob.glob(str(HERE / "*.tsv"))):
        if f.endswith(("forms.tsv", "choices.tsv")):
            continue
        with open(f, newline="") as fh:
            rd = csv.DictReader(fh, delimiter="\t")
            assert rd.fieldnames == COLS, f"{Path(f).name}: columns {rd.fieldnames}, not {COLS}"
            for r in rd:
                r["doc"] = Path(f).stem
                out.append(r)
    return out


def traced_parts():
    """The parts a bank family traces (domain/bank_params.json): their keys are their stored solution's, read
    off the trace, so no bound stands for them (note 134 C4, C10)."""
    return {spec["item"] for spec in json.loads((HERE.parent / "bank_params.json").read_text()).values()}


def productions():
    sys.path.insert(0, str(HERE.parent.parent))
    import productions as P  # noqa: E402
    return P


# the gestures, which choose where they apply (note 147 §4; tools/purposes.py CONSTRUCTIONS); a reading
# chooses nothing: a production reads the positions it needs off the figure
GESTURES = ("g.join", "g.produce", "g.circle", "g.point", "g.mark")


def sketch_keys(r):
    return [k.strip() for k in r["verdict"][2:].split(",") if k.strip()]


def covered(k, have, P):
    """A production key of a sketch is covered when it is base (no unit), traced, or names a
    production whose every reading (I.26: I.26.asa, I.26.aas) is traced."""
    if k in P.BASE or k in have:
        return True
    readings = [r for r in P.PRODUCTIONS if r.startswith(k + ".")]
    return bool(readings) and all(r in have for r in readings)


# Steps whose conclusion no later step can take, so they never choose. I.14 proves a straight line
# through two drawn straight lines meeting at a point (its inputs); in any posable figure that line is a
# reading within the margin, posed only when the statement states it (note 65 K1), and then I.14 has nothing
# to prove: so no later step cites the line I.14 proves (the trace builder requires the citation).
NEVER_REACHED = {"I.14"}


def _cls(kind):
    """The magnitude a kind of statement is about: lines (s), angles (a), or areas (every other `=:` or `>:`
    kind: a parallelogram, a triangle, a square, a rectangle, and sums of them); a figure or relation fact
    (`par`, `pg`, `line`, ...) is its own class."""
    if kind.startswith(("=:", ">:")):
        m = kind[2:]
        return m if m in ("s", "a") else "area"
    return kind


def _takes(rule, kind, P):
    """Whether a step of `rule` can take, through restatements, what a step concluding `kind` concludes.
    The common notions combine only like magnitudes, so a restatement keeps a statement's magnitude; an
    inequality stays an inequality outside a reductio (and nothing inside a reductio reaches past it),
    while an equality can feed either."""
    d = P.DECL.get(rule)
    for sig in (d[0] if d else []):
        for t in sig:
            if not t.startswith("fact:"):
                continue
            for k in t[5:].split("|"):
                if _cls(k) == _cls(kind) and (not kind.startswith(">:") or k.startswith(">:")):
                    return True
    return False


# A sketch's rec.meets may read a meeting beyond both drawn lines, which note 157 R1-R2 proves by Postulate 5
# instead, by the route of tools/solve.py post5_meets: a transversal joined, I.29 on the parallel, the
# whole-and-part inequality added and the common angle cancelled, then post.5. A sketch does not say where
# its meetings fall, nor (R3) whether its requested meeting is drawn across, so its rec.meets stands for both.
MEETS_BY_POST5 = ["post.5", "I.29.int", "ax.whole_part_ang", "ax.add_unequal", "ax.cancel"]


def expand(keys, P):
    """The productions a sketch's keys may stand for: every reading of a production (I.26: I.26.asa,
    I.26.aas; c.I3: c.I3, c.I3.on; I.5: I.5, I.5.under), since a sketch does not say which reading its
    trace will use; c.I42 for c.I45 (c.I45 takes four or more corners, and a sketch does not say whether its
    figure has three); note 157's Postulate 5 route for rec.meets; and ax.not_not for a supposition, since a
    reductio whose supposition is a denial concludes through a denied denial, and a sketch does not say what
    its suppositions are (round-7 review F3)."""
    out = []
    for k in keys:
        for x in (([k] if k in P.PRODUCTIONS else []) + [r for r in P.PRODUCTIONS if r.startswith(k + ".")] or [k]):
            if x not in out:
                out.append(x)
    out += [x for x in (["c.I42"] if "c.I45" in out else []) + (MEETS_BY_POST5 if "rec.meets" in out else [])
            + (["ax.not_not"] if "suppose" in out else []) if x not in out]
    return out


def bound(keys, P):
    """note 134 C6: every where-to-apply key a solution applying these productions could have. A key is
    the choosing rule alone (note 151 §4). A proposition-level step chooses unless the goal of its scope
    is its result or restates that result alone (note 147 §4, tools/purposes.py): one whose result a
    later proposition-level step reaches, is combined with other results, or refutes a supposition
    chooses, a hypothesis read beside its result counting as a result. So it chooses whenever the sketch
    has some other step than a reading of the figure. The gestures are always possible."""
    keys = expand(keys, P)
    pl = {k for k in keys if P.PURPOSEFUL(k)}
    # a step that combines the result with other results or with a hypothesis read beside it (note 147
    # §4 as amended): any production but a reading of the figure
    more = {k for k in keys if k == "suppose" or (k in P.PRODUCTIONS and k not in P.BASE and not k.startswith("rec."))}
    out = {f"aux:{g}" for g in GESTURES}
    for c in pl - NEVER_REACHED - no_choice(P):
        if more - {c}:
            out.add(f"aux:{c}")
    return out


def several_kinds(P):
    """The cards one application of which concludes statements of several kinds (I.4: a side, two
    angles and the triangle), read off every stored run of them; a card with several declared kinds
    and no stored run counts as both (it may conclude one kind or several)."""
    sys.path.insert(0, str(HERE.parent.parent / "tools"))
    from menus import kinds_of  # noqa: E402
    runs = {}

    def walk(steps):
        for s in steps:
            yield s
            yield from walk(s.get("expansion") or [])
    for f in glob.glob(str(HERE.parent.parent / "bank" / "*.json")):
        b = json.loads(Path(f).read_text())
        for q in (b if isinstance(b, list) else [b]):
            for t in q.get("traces") or []:
                for s in walk(t.get("steps") or []):
                    if s.get("rule") in P.PRODUCTIONS and "result" in s:
                        runs.setdefault(s["rule"], set()).add(len(kinds_of(s["result"])) > 1)
    return {r: runs.get(r, {True, False}) for r, v in P.PRODUCTIONS.items()
        if v.get("concludes") and len(v["concludes"]) > 1 and v["role"] != "execute"}


def pick_bound(keys, P, several):
    """note 134 C10: every pick key a solution applying these productions could have (note 149 R1,
    construct.pick_keys). A taught step (an inference, a reading of a recognized figure, or a construction)
    whose menu holds a rival gets one: pick:any:<card> where the application concludes one kind or the
    card is a construction, else pick:<kind>:<card> for each kind of its conclusion a later step uses.
    The bound leaves out only which steps have a rival, so it holds every key a trace can have."""
    keys = expand(keys, P)
    out = set()
    reductio = "suppose" in keys
    for k in keys:
        # a reading (rec.*) is a figure-case decision, its choice its options, not a menu (tools/menus.py;
        # every stored reading is one)
        if (k in P.BASE or k not in P.PRODUCTIONS or k.startswith("rec.")
                or P.PRODUCTIONS[k]["role"] not in ("infer", "recognize", "execute")):
            continue
        kinds = P.PRODUCTIONS[k].get("concludes")
        sev = several.get(k, {False})
        # a menu has a rival only for a production concluding a statement of a kind the step's goal has; the
        # smallest goal is one kind, so a key needs some kind with a rival (a kind-free card: every kind)
        if False in sev and (kinds is None or any(_rival(g, k, reductio, P) for g in kinds)):
            out.add(f"pick:any:{k}")
        if True in sev:
            out |= {f"pick:{g}:{k}" for g in kinds if _rival(g, k, reductio, P)}
    return out


# productions whose conclusion kinds are not declared, and what they can conclude, from their code: the
# common notions an equality or an inequality (P.RELATION names which, where it is one); ax.not_not the fact
# inside a denied denial, so only a kind a shortest solution can prove by reductio (_proved_by_reductio); a reading
# (rec.*) a placement of a point, which is no fact, so never a rival to a step that concludes one
# Pick keys shown absent by argument (note 134 C10). def.II.2 concludes a gnomon equal to its parts, the only
# statement of its kind (=:nq) a solution has: a common notion concludes only about magnitudes its input
# facts already name, and no fact names a gnomon before def.II.2 reads it, so at a solution's one reading of
# its one gnomon (every sketch holding the card has one gnomon) nothing else can conclude that kind.
ABSENT = {"pick:any:def.II.2"}
# Choice keys shown absent by argument. plan, the choice of method (note 54 C4), takes no input and
# concludes only a method's name (productions.py _plan), which no production reads: its ports take facts and
# points. So a solution without its plan step is still a solution, one step shorter, and the shortest
# solution a part stores (note 134 C4) never has one. The method a player takes shows instead in its first
# step that differs from the other methods, which is that step's own key (note 140; note 147 §4).
ABSENT_CHOICE = {"plan"}


def _proved_by_reductio(kind, P):
    """Can a shortest solution prove a statement of this kind by reductio, leaving a denied denial for
    ax.not_not? Only if some step other than ax.absurd can use the supposed denial: otherwise the reductio
    reaches the impossible only by deriving the statement itself inside it, from steps that never read the
    supposition, which prove it outside at less cost. The common notions read only equalities and
    inequalities and their denials (their code); the fact* readers read only equalities, right angles,
    incidences and touchings (def.square_from, def.IV.3-6); a typed port names the kinds it takes."""
    if kind.startswith(("=:", ">:")):
        return True
    return any(f"not:{kind}" in t.split(":", 1)[1].split("|")
               for k, (sigs, _) in P.DECL.items() if k not in ("ax.absurd", "ax.not_not")
               for sig in sigs for t in sig if t.startswith("fact:"))


def _rival(kind, card, reductio, P):
    for o, w in P.PRODUCTIONS.items():
        if o == card or o in P.BASE or w["role"] not in ("infer", "recognize", "execute") or o.startswith("rec."):
            continue
        oc = w.get("concludes")
        if o == "ax.not_not":
            if reductio and _proved_by_reductio(kind, P):
                return True
        elif oc is None:
            rel = P.RELATION.get(o)
            if kind.startswith(("=:", ">:")) and (rel is None or kind.startswith(rel + ":")):
                return True
        elif kind in oc:
            return True
    return False


def choices():
    out = {}
    path = HERE / "choices.tsv"
    if path.exists():
        with open(path, newline="") as fh:
            for r in csv.DictReader(fh, delimiter="\t"):
                # the sketch records what each choice is for; the key is the choosing rule (note 151 §4)
                ks = {f"aux:{c.split('>')[0].strip()}" for c in r["choices"].split(",") if ">" in c}
                out[(r["doc"], r["form"], r["item"], r["part"])] = ks
    return out


def traced_keys():
    """The units of the current split (P step 3): every key a full trace uses."""
    return set(json.loads((HERE.parent.parent / "split.json").read_text())["atoms"])


def main():
    rs = rows()
    forms = {}
    with open(HERE / "forms.tsv", newline="") as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            forms[r["form"]] = r
    bad = [r for r in rs if r["form"] not in forms or r["verdict"][:2] not in ("R:", "O:", "U:", "D:")]
    for r in bad:
        print("BAD ROW", r)
    c = Counter(r["verdict"][0] for r in rs)
    print(f"{len({r['form'] for r in rs})} forms screened of {len(forms)} listed; {len(rs)} parts: "
          f"{c['R']} reproducing, {c['O']} out, {c['U']} undecided, {c['D']} in D")
    have = traced_keys()
    P = productions()
    used = Counter()
    for r in rs:
        if r["verdict"].startswith("D:"):
            for k in expand(sketch_keys(r), P):
                used[k] += 1
    new = {k: n for k, n in used.items() if not covered(k, have, P)}
    print(f"{len(used)} production keys in D sketches; {len(new)} not covered by a full trace:")
    for k, n in sorted(new.items()):
        wit = [f"{r['form']}/{r['item']}{r['part']}" for r in rs if r["verdict"].startswith("D:") and k in r["verdict"]]
        print(f"  {k}: {n} ({', '.join(wit[:4])})")
    # where-to-apply keys (note 134 §4)
    ch = choices()
    d = [r for r in rs if r["verdict"].startswith("D:")]
    unknown = [k for k in ch if k not in {(r["doc"], r["form"], r["item"], r["part"]) for r in d}]
    for k in unknown:
        print("CHOICES ROW NOT A D ROW", k)
    aux_new = {}
    cleared = pending = 0
    found = have   # a sketched witness proposes its key; only a trace finds it (sketches cannot see bindings)
    waiting = Counter()
    traced = traced_parts()
    ntraced = 0
    for r in d:
        key = (r["doc"], r["form"], r["item"], r["part"])
        if f"{r['form']} {r['item']}{r['part']}" in traced:
            ntraced += 1
        elif key in ch:
            for k in ch[key] - have:
                aux_new.setdefault(k, []).append(f"{r['form']}/{r['item']}{r['part']}")
        elif sketch_keys(r) and not (bound(sketch_keys(r), P) - found):
            cleared += 1
        else:
            pending += 1
            for k in (bound(sketch_keys(r), P) - found) if sketch_keys(r) else ["(no production sketch)"]:
                waiting[k] += 1
    print(f"where-to-apply keys: {len(d)} D rows; {ntraced} traced; {len(ch)} sketched at the grain of their choices, "
          f"{cleared} cleared by the bound, {pending} still to sketch; the sketches add {len(aux_new)} keys:")
    for k, w in sorted(aux_new.items()):
        print(f"  {k}: {len(w)} ({', '.join(w[:4])})")
    print("keys no trace or sketch has found yet, with the rows whose bound holds them:")
    for k, n in sorted(waiting.items()):
        print(f"  {k}: {n}")
    # pick keys (note 134 C10)
    several = several_kinds(P)
    pcleared = 0
    pwaiting = Counter()
    for r in d:
        if not sketch_keys(r) or f"{r['form']} {r['item']}{r['part']}" in traced:
            continue
        b = pick_bound(sketch_keys(r), P, several) - have - ABSENT
        if not b:
            pcleared += 1
        for k in b:
            pwaiting[k] += 1
    print(f"pick keys: {len([r for r in d if sketch_keys(r)])} sketched D rows, {pcleared} cleared by the bound; "
          f"{len(pwaiting)} keys no trace has, with the rows whose bound holds them:")
    for k, n in sorted(pwaiting.items(), key=lambda x: -x[1]):
        print(f"  {k}: {n}")
    return 1 if bad or unknown else 0


def no_choice(P):
    """Proposition-level rules that never choose (note 147 §4: a step chooses only where another binding
    brings about something else): every application concludes the same statement, the impossible (I.7)."""
    return {k for k, v in P.PRODUCTIONS.items() if P.PURPOSEFUL(k) and v.get("concludes") == frozenset({"absurd"})}


def record():
    """domain/screen.json: the screen as the skill side may read it (procedure/tasks.md rows 1-2; note 134
    C7, C10). One entry per in-scope part, by the id statements.json gives its problem (its family, or the
    digest of its requested result), with the productions its sketch applies, every where-to-apply and pick
    key its bound holds (or, for a part sketched at the grain of its choices, the keys that sketch has
    beyond those a full trace already has), and nothing of its source. A part a bank family traces has its
    trace's keys, which are units of the split, so its aux and pick are empty ("aux_from": "trace"). "absent" lists keys shown never to
    occur (note 134 C7, C10). "signature" lists the productions the sketches were written against: a production
    not in it is unscreened, not unused. A part is complete when each of its keys is a unit of the split or shown absent."""
    import hashlib
    fam_of = {spec["item"]: spec["family"]
              for spec in json.loads((HERE.parent / "bank_params.json").read_text()).values()}
    P = productions()
    several = several_kinds(P)
    ch = choices()
    out = []
    for r in rows():
        if not r["verdict"].startswith("D:"):
            continue
        fam = fam_of.get(f"{r['form']} {r['item']}{r['part']}")
        pid = fam or "u" + hashlib.sha256(r["result"].encode()).hexdigest()[:10]
        sk = sketch_keys(r)
        key = (r["doc"], r["form"], r["item"], r["part"])
        e = {"id": pid, "sketch": expand(sk, P) if sk else sk}
        if fam:
            e["aux"], e["pick"], e["aux_from"] = [], [], "trace"
        elif not sk:
            e["aux"] = e["pick"] = None
        else:
            e["aux"] = sorted(ch[key]) if key in ch else sorted(bound(sk, P))
            e["aux_from"] = "choices" if key in ch else "bound"
            e["pick"] = sorted(pick_bound(sk, P, several))
        out.append(e)
    out.sort(key=lambda e: (e["id"], json.dumps(e, sort_keys=True)))
    doc = {"about": " ".join(record.__doc__.split()),
           "signature": sorted(P.PRODUCTIONS),
           "absent": {"pick": sorted(ABSENT), "aux": sorted(f"aux:{k}" for k in NEVER_REACHED | no_choice(P)),
                      "choice": sorted(ABSENT_CHOICE)},
           "parts": out}
    (HERE.parent / "screen.json").write_text(json.dumps(doc, indent=0) + "\n")
    print(f"wrote domain/screen.json: {len(out)} in-scope parts")


if __name__ == "__main__":
    if sys.argv[1:] == ["--record"]:
        record()
        sys.exit(0)
    sys.exit(main())
