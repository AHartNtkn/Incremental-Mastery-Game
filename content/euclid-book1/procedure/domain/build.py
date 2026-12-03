"""Build sources.csv, items.csv and statements.json (note 39 S4, note 50) from the first
build's transcribed forms (forms.json) and the screen of every other form
the stored search found (screen/forms.tsv and screen/<document>.tsv; note
134 C1, C4).

Run from anywhere: python3 content/euclid-book1/procedure/domain/build.py

A screened part's class is R when its verdict is R (H4), N when it is in
D (verdict D, its sketch in `key`), and empty when it is out of D (O) or
undecided (U), with the verdict in class_reason. Every part in D has
weight 1 (note 39 S1, S2) and is in the support of D; it names a family
when it has one (a bank problem's item), and otherwise is traced when its
family is built for a pool (note 134 C3). The text of a screened part is
the screen's note: the requested result in our words.
"""
import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent

PUBLISHERS = {
    "CSC-FA": "Civil Service Commissioners (UK): Examination for First Appointments to the Cavalry and Infantry, paper 'Euclid (Book I.)'",
    "ONT-2C": "Ontario Council of Public Instruction: examination for Second Class Provincial Certificates (teachers), Euclid paper with a Book I rubric",
    "COP-2C": "College of Preceptors (London): Certificate and Pupils' examinations, Second Class paper 'Book I.'",
}

REPRINTS = {
    "arnett1874": ("B. Arnett, Recent military, naval, and civil service examination papers in mathematics (1874)", "https://archive.org/details/recentmilitaryn00arnegoog"),
    "smith1879": ("J. H. Smith, Elements of geometry, with examination papers (Toronto, 1879)", "https://archive.org/details/elementsofgeomet00smituoft"),
    "potts1876": ("R. Potts, Euclid's Elements of geometry, with examination papers (1876)", "https://archive.org/details/euclidselementso0000unse"),
    "layng1891": ("A. E. Layng, Euclid's Elements of geometry, with a collection of examination papers (1891)", "https://archive.org/details/layngeuclid00euclrich"),
}

FORM_REPRINT = {"CSC-FA": "arnett1874"}


def main():
    data = json.loads((HERE / "forms.json").read_text())
    # anchor families (P step 4) are practice problems outside the support of D: no item
    fams = {f["id"] for f in json.loads((HERE.parent / "families.json").read_text()) if f.get("kind") != "anchor"}
    srows, irows = [], []
    for form in data["forms"]:
        src, admin = form["source"], form["admin"]
        reprints = [r.strip() for r in form.get("reprint", FORM_REPRINT.get(src, "")).split(";") if r.strip()]
        srows.append({
            "source": src,
            "publisher": PUBLISHERS[src],
            "administration": admin,
            "tag": form["tag"],
            "link": " ; ".join(REPRINTS[r][1] for r in reprints),
            "reprint": " ; ".join(REPRINTS[r][0] for r in reprints),
            "licence": "Public domain (published before 1900); item text stored",
        })
        alts = {}
        for it in form["items"]:
            if it.get("choice"):
                alts[it["choice"]] = alts.get(it["choice"], 0) + 1
        for it in form["items"]:
            if "verdict" in it:   # a part outside the Book I run, screened by the trace test
                irows.append(screen_row(src, admin, form["tag"], it["item"], it.get("part", ""),
                                        it["verdict"], it["text"], fams))
                continue
            cls = it["class"]
            in_scope = cls == "N"
            # note 50 H4: weight 0 for reproducing; alternatives share one slot
            weight = (1 / alts[it["choice"]] if it.get("choice") else 1) if in_scope else 0
            # H4: readings that differ are each a problem and share the part's
            # weight equally; a reading that asks for several results shares its
            # weight among them (one row per requested result, note 39 S4)
            rows = [(it.get("family", ""), weight, "")]
            if it.get("readings"):
                rd = it["readings"]
                rows = [(r["family"], weight / len(rd) / len(x["results"]), f"{x['editions']}: {r['text']}")
                        for x in rd for r in x["results"]]
            for fam, w, reading in rows:
                if cls == "N":
                    assert fam in fams, (src, admin, it["item"], fam)
                irows.append({
                    "source": src,
                    "year": admin,
                    "item": it["item"],
                    "part": it.get("part", ""),
                    "standard": form["tag"],
                    "type": "written",
                    "class": cls,
                    "ref": it.get("ref", ""),
                    "class_reason": it.get("class_reason", ""),
                    "in_scope": "yes" if in_scope else "no",
                    "key": "",
                    "pvalue": "",
                    "weight": f"{w:.6g}",
                    "family": fam,
                    "choice": it.get("choice", ""),
                    "reading": reading,
                    "text": it["text"],
                })
    screened(srows, irows, fams)
    with open(HERE / "sources.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(srows[0]))
        w.writeheader()
        w.writerows(srows)
    with open(HERE / "items.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(irows[0]))
        w.writeheader()
        w.writerows(irows)
    statements(irows)
    used = {r["family"] for r in irows if r["family"]}
    unused = fams - used
    assert not unused, f"families with no item: {sorted(unused)}"
    by = {}
    for r in irows:
        k = "in D" if r["in_scope"] == "yes" else "reproducing" if r["class"] == "R" else \
            "out" if r["class_reason"].startswith("O:") else "undecided"
        by[k] = by.get(k, 0) + 1
    print(f"{len(srows)} forms, {len(irows)} parts: " + ", ".join(f"{v} {k}" for k, v in sorted(by.items()))
          + f"; {len(used)} families; total weight {sum(float(r['weight']) for r in irows):g}")


def statements(irows):
    """statements.json, all the skill side reads of the domain (procedure/tasks.md row 1): each traced
    problem's id, family, figure (its parameters) and weight, the in-scope weight of its family's parts; and
    each in-scope part no family names yet, by an id of its own, with its weight and its requested result in
    our words (the screen's note), to be traced when its family is built. Never a part's source, year,
    heading, class or reference."""
    bank = json.loads((HERE / "bank_params.json").read_text())
    w, rest = {}, []
    for r in irows:
        if r["in_scope"] != "yes":
            continue
        if r["family"]:
            w[r["family"]] = w.get(r["family"], 0.0) + float(r["weight"])
        else:
            rest.append({"id": f"d{len(rest) + 1}", "family": None, "statement": r["text"], "weight": float(r["weight"])})
    out = [{"id": qid, "family": spec["family"], "params": spec["params"], "weight": w.get(spec["family"], 0.0)}
           for qid, spec in sorted(bank.items())]
    assert all(x["weight"] > 0 for x in out), "a traced problem whose family no in-scope part names"
    (HERE / "statements.json").write_text(json.dumps(out + rest, indent=0, ensure_ascii=False) + "\n")


def _fam_of():
    bank = json.loads((HERE / "bank_params.json").read_text())
    return {spec["item"]: spec["family"] for spec in bank.values()}


FAM_OF = None


def screen_row(form, admin, heading, item, part, verdict, note, fams):
    """One items.csv row for a screened part (note 134 C4; screen/screen.py's verdicts)."""
    global FAM_OF
    if FAM_OF is None:
        FAM_OF = _fam_of()
    kind, _, body = verdict.partition(":")
    fam = FAM_OF.get(f"{form} {item}{part}", "")
    return {
        "source": form,
        "year": admin,
        "item": item,
        "part": part,
        "standard": heading,
        "type": "written",
        "class": {"R": "R", "D": "N"}.get(kind, ""),
        "ref": body if kind == "R" else "",
        "class_reason": verdict if kind in ("O", "U") else "",
        "in_scope": "yes" if kind == "D" else "no",
        "key": body if kind == "D" else "",
        "pvalue": "",
        "weight": "1" if kind == "D" else "0",
        "family": fam if kind == "D" and fam in fams else "",
        "choice": "",
        "reading": "",
        "text": note or (f"states {body}" if kind == "R" else ""),
    }


def screened(srows, irows, fams):
    """Append the screen's forms and parts (note 134 C1, C4)."""
    sc = HERE / "screen"
    forms = {}
    with open(sc / "forms.tsv", newline="") as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            forms[r["form"]] = r
            srows.append({
                "source": r["form"],
                "publisher": r["publisher"],
                "administration": r["administration"],
                "tag": r["heading"],
                "link": f"https://archive.org/details/{r['document']}",
                "reprint": f"{r['document']}, lines {r['lines']}",
                "licence": "Public domain (published before 1930); the requested result stored in our words",
            })
    for path in sorted(sc.glob("*.tsv")):
        if path.name == "forms.tsv":
            continue
        with open(path, newline="") as fh:
            for r in csv.DictReader(fh, delimiter="\t"):
                assert r["form"] in forms, f"{path.name}: form {r['form']} is not in screen/forms.tsv"
                irows.append(screen_row(r["form"], forms[r["form"]]["administration"],
                                        forms[r["form"]]["heading"], r["item"], r["part"], r["verdict"],
                                        r["note"], fams))


if __name__ == "__main__":
    main()
