"""Build sources.csv and items.csv from forms.json (note 39 S4, note 50).

Run from anywhere: python3 content/euclid-book1/procedure/domain/build.py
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
    fams = {f["id"] for f in json.loads((HERE / "families.json").read_text()) if f.get("kind") != "anchor"}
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
            cls = it["class"]
            kept = not it.get("out_of_run")
            in_scope = kept and cls == "N"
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
                    assert kept and fam in fams, (src, admin, it["item"], fam)
                irows.append({
                    "source": src,
                    "year": admin,
                    "item": it["item"],
                    "part": it.get("part", ""),
                    "standard": form["tag"] if kept else it["tag"],
                    "type": "written",
                    "class": cls,
                    "ref": it.get("ref", ""),
                    "class_reason": it.get("class_reason", "") if kept else
                        "outside the paper's Book I run; note 39 S3's trace test not yet applied",
                    "in_scope": "yes" if in_scope else "no",
                    "key": "",
                    "pvalue": "",
                    "weight": f"{w:.6g}",
                    "family": fam,
                    "choice": it.get("choice", ""),
                    "reading": reading,
                    "text": it["text"],
                })
    with open(HERE / "sources.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(srows[0]))
        w.writeheader()
        w.writerows(srows)
    with open(HERE / "items.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(irows[0]))
        w.writeheader()
        w.writerows(irows)
    used = {r["family"] for r in irows if r["family"]}
    unused = fams - used
    assert not unused, f"families with no item: {sorted(unused)}"
    n = sum(r["in_scope"] == "yes" for r in irows)
    k = sum(r["class"] != "" for r in irows)
    r_ = sum(r["class"] == "R" for r in irows)
    print(f"{len(srows)} forms, {len(irows)} rows: {k} in the papers' Book I runs "
          f"({r_} reproducing, {n} in the support of D), {len(irows) - k} outside them, not yet trace-tested; {len(used)} families; "
          f"total weight {sum(float(r['weight']) for r in irows):g}")


if __name__ == "__main__":
    main()
