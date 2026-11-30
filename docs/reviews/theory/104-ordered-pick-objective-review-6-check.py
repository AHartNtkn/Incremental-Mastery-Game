"""Theory review 6 of note 104 (round 3, reader B): the reviewer's own measurement.

Part 1 needs only the repository (run from its root):
    python3 docs/reviews/theory/104-ordered-pick-objective-review-6-check.py drafts
  - for each committed draft of note 104, the A4 options that share one evaluation text, and the
    evidence that text cites;
  - the note sections the drafts' A4 derivations cite ("§4.2", "§4.3"), against the note's headings;
  - the A1 status quo of the size-bound restart, against the note's §5 interim paragraph.

Part 2 runs in a scratch tree of b5c1445e with note 104's two patches applied
(git apply docs/theory/104-measurements/port-symmetries.patch docs/theory/104-measurements/translate-bindings.patch),
from content/grade4/procedure, on readings_eval.py's output:
    python3 ../../../docs/theory/104-measurements/readings_eval.py . > re.json
    python3 <this file> types re.json
  - under (H), (H*) and (H_D): the types whose selected rule 8 e is the build's least (0.5), and which
    of them have a `*` port (§5's free guarantee for (O_L)); and whether any type's selected e falls
    from (H) to (H*) to (H_D).
"""
import sys, json, re, collections, pathlib


def drafts():
    note = pathlib.Path("docs/theory/104-ordered-pick-objective-resolution.md").read_text()
    heads = re.findall(r"^#+ (\d+(?:\.\d+)?)\.", note, re.M)
    out = {"note_section_numbers": heads}
    for slug in ["pick-set-or-ordered", "pick-fixed-ports", "pick-star-ports", "pick-star-size-bound"]:
        d = json.load(open(f"docs/ask-drafts/{slug}.json"))["steps"]
        row = {"status_quo": d["A1"]["status_quo"]}
        if "A4" in d:
            by = collections.defaultdict(list)
            for opt, ev in d["A4"]["evaluations"].items():
                by[ev["value"]].append(opt.split(" ")[0])
            row["shared_evaluations"] = [{"options": v, "cites": re.findall(r"\(H[^ ]*\)/\(H[^ ]*\) \d+ types|the \d+ types where [^,]*", k)}
                                         for k, v in by.items() if len(v) > 1]
            row["sections_cited"] = re.findall(r"note 104 (§[\d.]+)", d["A4"]["derivation"])
        menus = [i["value"] for i in d.get("A2", {}).get("inputs", []) if i["name"] == "menus"]
        row["menus_quotes_C3a_as_written"] = (not menus) or ("may have only a supremum" in menus[0])
        out[slug] = row
    m = re.search(r"\*\*What the published law runs at `\*` ports meanwhile.*?\*\*(.*?)\n", note)
    out["section5_interim_first_sentences"] = m.group(1).strip()[:200] if m else None
    print(json.dumps(out, indent=1, ensure_ascii=False))


def types(path):
    sys.path.insert(0, "tools"); sys.path.insert(0, "."); sys.path.insert(0, "../../../procedure")
    import productions as P, construct as K
    a = json.load(open(path))

    def star(rule):
        return any(K.parse_token(x)[3] is None for sig in P.PRODUCTIONS[rule].get("ports") or [] for x in sig)
    out = {}
    for law in ["H", "H*", "H_D"]:
        least = min(v["e"] for v in a[law].values() if v["e"] is not None)
        at = [t for t, v in a[law].items() if v["e"] == least]
        out[law] = {"least": least, "types_at_least": len(at), "with_star_port": sorted(t for t in at if star(t))}
    falls = [(t, x, y) for t in a["H"] for x, y in [("H", "H*"), ("H*", "H_D")]
             if a[x][t]["e"] is not None and a[y][t]["e"] is not None and a[y][t]["e"] < a[x][t]["e"] - 1e-12]
    out["selected_e_falls_along_H_Hstar_HD"] = falls
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    drafts() if sys.argv[1] == "drafts" else types(sys.argv[2])
