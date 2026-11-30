"""Theory review 14 of note 104 (round 7, reader B): the reviewer's own measurements.

drafts   - run from the root of a scratch tree of facfa7e6 (it rewrites docs/ask-drafts/ there):
               python3 docs/reviews/theory/104-ordered-pick-objective-review-14-check.py drafts
           Replays the six committed drafts of note 104 through procedure/ask.py (`new`, then `set` of
           each stored step in order), compares each with the committed draft byte for byte and prints
           the tool's last message; then runs §5's size-bound restart to its A2 refusal.
refuse   - run in a scratch tree of facfa7e6 with note 104's two patches applied, from
           content/grade4/procedure:
               python3 ../../../docs/reviews/theory/104-ordered-pick-objective-review-14-check.py refuse
           What bindings.count says, under every LAWS entry, on made-up signatures §1's new definition
           calls mixed but counter_check.py does not try (two `*` ports of one sort, two bounded ports of
           one sort), and on one it calls unmixed (two `*` ports of different sorts).
onecands - same tree and directory as `refuse`:
               python3 ../../../docs/reviews/theory/104-ordered-pick-objective-review-14-check.py onecands
           The grade 4 types whose recorded candidates (translation.json) include both a template whose
           pick binds the step type's ports and one whose pick binds one carrier (translate.py
           CONVENTIONS "laws"), and which of the latter are feasible under rule 8 and eligible
           (construct._feasible, no `ineligible`), as check.py's refusal test reads them.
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


def refuse():
    setup()
    import productions as P, bindings as B
    cases = {"zz.two_stars": ([["number*", "number*"]], {"number": 3}),
             "zz.two_bounded": ([["word{1,2}", "word{1,2}"]], {"word": 3}),
             "zz.stars_two_sorts": ([["number*", "word*"]], {"number": 2, "word": 2})}
    for r, (sigs, srt) in cases.items():
        P.PRODUCTIONS[r] = {"ports": sigs}
        msgs = set()
        for law in B.LAWS:
            try:
                msgs.add(f"counted {B.count(r, srt, None, law)}")
            except SystemExit as e:
                msgs.add(str(e))
        print(r, sigs, "->", sorted(msgs))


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
    print(f"types with candidates: {len(ct)}; with both ports and one-carrier templates: {len(rows)}; "
          f"of those with a feasible eligible one-carrier candidate: {sum(1 for _, ok in rows if ok)}")
    for k, ok in rows:
        if ok:
            print(" ", k, ok)


if __name__ == "__main__":
    {"drafts": drafts, "refuse": refuse, "onecands": onecands}[sys.argv[1]]()
