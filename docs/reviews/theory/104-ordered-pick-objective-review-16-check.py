"""Theory review 16 of note 104 (round 8, reader B): the reviewer's own measurements.

drafts   - run from the root of a clean scratch tree of 0c6aee64 (it rewrites docs/ask-drafts/ there):
               python3 docs/reviews/theory/104-ordered-pick-objective-review-16-check.py drafts
           Replays the six committed drafts of note 104 through procedure/ask.py (`new`, then `set` of
           each stored step in order), compares each with the committed draft byte for byte and prints
           the tool's last message; then runs §5's size-bound restart to its A2 refusal.
persig   - run in a scratch tree of 0c6aee64 with note 104's two patches applied, from
           content/grade4/procedure:
               python3 ../../../docs/reviews/theory/104-ordered-pick-objective-review-16-check.py persig
           How many grade 4 `ports` productions have more than one signature, and what bindings.count
           does on a made-up production with one unmixed and one mixed signature, at a display only the
           unmixed signature can fill (does it refuse the production, or that signature only?).
onecands - same tree and directory as `persig`: the grade 4 types whose recorded candidates include
           both a `ports` template and a one-carrier template, and which of the latter are feasible
           (construct._feasible) and eligible, as check.py's rule 7(d) refusal test reads them.
"""
import json, pathlib, subprocess, sys, tempfile


def drafts():
    root = pathlib.Path.cwd()
    d = root / "docs" / "ask-drafts"
    slugs = ["pick-set-or-ordered", "pick-fixed-ports", "pick-star-ports", "pick-star-size-bound",
             "pick-mixed-signatures", "pick-reading"]
    tmp = pathlib.Path(tempfile.mkdtemp())

    def ask(*a):
        r = subprocess.run([sys.executable, "procedure/ask.py", *a], cwd=root, capture_output=True, text=True)
        return (r.stdout + r.stderr).strip().splitlines()[-1:] or [""]

    orig = {s: (d / f"{s}.json").read_bytes() for s in slugs}
    for s in slugs:
        steps = json.loads(orig[s])["steps"]
        (d / f"{s}.json").unlink()
        ask("new", s)
        last = ""
        for st in ["A1", "A2", "A3", "A4"]:
            if st in steps:
                f = tmp / f"{s}-{st}.json"
                f.write_text(json.dumps(steps[st]))
                last = ask("set", s, st, str(f))[0]
        same = (d / f"{s}.json").read_bytes() == orig[s]
        print(f"{s}: steps {sorted(steps)}; replay identical={same}; last: {last if last.startswith('ask:') else '(stored)'}")
    a2 = json.loads(orig["pick-star-ports"])["steps"]["A2"]
    a2["inputs"].append({"name": "size-bound", "kind": "parameter", "value": "none sourced", "source": ""})
    f = tmp / "size-bound-A2.json"
    f.write_text(json.dumps(a2))
    print("size-bound A2:", ask("set", "pick-star-size-bound", "A2", str(f))[0])
    print("  draft unchanged:", (d / "pick-star-size-bound.json").read_bytes() == orig["pick-star-size-bound"])


def setup():
    sys.path.insert(0, 'tools'); sys.path.insert(0, '.'); sys.path.insert(0, '../../../procedure')


def persig():
    setup()
    import productions as P, bindings as B, translate as T
    laws = T.CONVENTIONS["laws"]
    ct = json.load(open("translation.json"))["candidates"]["types"]
    ports_rules = sorted({k for k, v in ct.items() if any(laws[c["template"]]["pick"]["binds"] == "ports" for c in v)})
    multi = [r for r in ports_rules if len(P.PRODUCTIONS.get(r, {}).get("ports") or []) > 1]
    print(f"`ports` types: {len(ports_rules)}; productions with more than one signature: {len(multi)}")
    print("  e.g.", [(r, P.PRODUCTIONS[r]["ports"]) for r in multi[:4]])
    P.PRODUCTIONS["zz.one_mixed"] = {"ports": [["number", "word"], ["number", "number*"]]}
    for law in B.LAWS:
        try:
            out = f"counted {B.count('zz.one_mixed', {'number': 1, 'word': 1}, None, law)}"
        except SystemExit as e:
            out = str(e)[:90]
        print(f"  zz.one_mixed at a display of one number and one word, {law}: {out}")


def onecands():
    setup()
    import translate as T, construct
    laws = T.CONVENTIONS["laws"]
    ct = json.load(open("translation.json"))["candidates"]["types"]
    rows = []
    for k, v in sorted(ct.items()):
        binds = {laws[c["template"]]["pick"]["binds"] for c in v}
        if binds == {"ports", "one"}:
            ok = sorted({c["template"] for c in v if laws[c["template"]]["pick"]["binds"] == "one"
                         and construct._feasible(c) and not c.get("ineligible")})
            rows.append((k, ok))
    print(f"types with candidates: {len(ct)}; with both: {len(rows)}; "
          f"with a feasible eligible one-carrier candidate: {sum(1 for _, ok in rows if ok)}")
    for k, ok in rows:
        if ok:
            print(" ", k, ok)


if __name__ == "__main__":
    {"drafts": drafts, "persig": persig, "onecands": onecands}[sys.argv[1]]()
