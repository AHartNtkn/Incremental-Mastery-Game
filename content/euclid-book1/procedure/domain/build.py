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
    fams = {f["id"] for f in json.loads((HERE / "families.json").read_text())}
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
        for it in form["items"]:
            cls = it["class"]
            fam = it.get("family", "")
            if cls == "N":
                assert fam in fams, (src, admin, it["item"], fam)
            irows.append({
                "source": src,
                "year": admin,
                "item": it["item"],
                "part": it.get("part", ""),
                "standard": form["tag"],
                "type": "written",
                "tag_kept": "yes",
                "class": cls,
                "ref": it.get("ref", ""),
                "in_scope": "yes" if cls == "N" else "no",
                "key": "",
                "pvalue": "",
                "weight": "1" if cls == "N" else "0",
                "family": fam,
                "choice": it.get("choice", ""),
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
    print(f"{len(srows)} forms, {len(irows)} item parts, {n} in the support of D, {len(used)} families")


if __name__ == "__main__":
    main()
