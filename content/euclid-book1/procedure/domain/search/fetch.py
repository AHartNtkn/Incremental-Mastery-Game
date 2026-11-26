"""Fetch the documents of the Book I search from archive.org (note 50 H3).

Usage (from this folder):

    python3 -I fetch.py lists <out dir>     # write results_ab.tsv, results_c.tsv
    python3 -I fetch.py texts <out dir>     # fetch one OCR text per identifier
    python3 -I flag.py <out dir>/corpus > flags_raw.tsv

Lists. Sets a and b come from the advanced search API, set c from the
scrape API (the advanced search caps deep paging). The queries are the
ones in queries.md. Each row is identifier, year, title.

Texts. For each identifier, fetch https://archive.org/download/<id>/<id>_djvu.txt.
If that is missing, empty or an HTML error page, read the item's file list
(https://archive.org/metadata/<id>) and fetch the first file whose name ends
in _djvu.txt. A document has usable OCR when the text fetched is non-empty
and is not an HTML error page. Documents with none are listed in
no_ocr.txt and are not searched.
"""
import json
import os
import sys
import time
import urllib.parse
import urllib.request

UA = {"User-Agent": "archive-search-script/1.0"}
Q_AB = [
    "title:(euclid) AND date:[1850-01-01 TO 1915-12-31] AND mediatype:texts",
    "(title:(examination papers) OR title:(exam papers) OR title:(test papers)) AND "
    "date:[1850-01-01 TO 1915-12-31] AND mediatype:texts AND (subject:(mathematics) OR "
    "subject:(geometry) OR title:(mathematic*) OR title:(geometr*))",
]
Q_C = ("(title:(geometry) OR title:(geometrical) OR title:(deductions) OR title:(riders) OR "
       "title:(mathematical papers) OR title:(examination questions)) AND "
       "date:[1850-01-01 TO 1915-12-31] AND mediatype:texts AND language:(English OR eng)")


def get(url, tries=4):
    for k in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
                return r.read()
        except Exception:
            if k == tries - 1:
                return b""
            time.sleep(2 ** k)


def advanced(q):
    url = "https://archive.org/advancedsearch.php?" + urllib.parse.urlencode(
        {"q": q, "fl[]": ["identifier", "date", "title"], "rows": 10000, "output": "json"}, doseq=True)
    return json.loads(get(url))["response"]["docs"]


def scrape(q):
    out, cursor = [], None
    while True:
        p = {"q": q, "fields": "identifier,date,title", "count": 10000}
        if cursor:
            p["cursor"] = cursor
        d = json.loads(get("https://archive.org/services/search/v1/scrape?" + urllib.parse.urlencode(p)))
        out += d.get("items", [])
        cursor = d.get("cursor")
        if not cursor:
            return out


def row(d):
    title = d.get("title", "")
    title = title[0] if isinstance(title, list) else title
    return f"{d['identifier']}\t{str(d.get('date', ''))[:4]}\t{' '.join(title.split())}\n"


def usable(b):
    return bool(b.strip()) and not b.lstrip()[:20].lower().startswith(b"<html")


def lists(out):
    ab = {}
    for q in Q_AB:
        for d in advanced(q):
            ab.setdefault(d["identifier"], d)
    with open(os.path.join(out, "results_ab.tsv"), "w") as fh:
        fh.writelines(row(d) for d in ab.values())
    with open(os.path.join(out, "results_c.tsv"), "w") as fh:
        fh.writelines(row(d) for d in scrape(Q_C))


def texts(out):
    ids = []
    for name in ("results_ab.tsv", "results_c.tsv"):
        ids += [l.split("\t")[0] for l in open(os.path.join(out, name))]
    ids = list(dict.fromkeys(ids))
    corpus = os.path.join(out, "corpus")
    os.makedirs(corpus, exist_ok=True)
    missing = []
    for i in ids:
        dst = os.path.join(corpus, i + ".txt")
        if os.path.exists(dst):
            continue
        b = get(f"https://archive.org/download/{i}/{i}_djvu.txt")
        if not usable(b):
            meta = json.loads(get(f"https://archive.org/metadata/{i}") or b"{}")
            names = [f["name"] for f in meta.get("files", []) if f["name"].endswith("_djvu.txt")]
            b = get(f"https://archive.org/download/{i}/{urllib.parse.quote(names[0])}") if names else b""
        if usable(b):
            open(dst, "wb").write(b)
        else:
            missing.append(i)
    with open(os.path.join(out, "no_ocr.txt"), "w") as fh:
        fh.writelines(m + "\n" for m in missing)
    print(f"{len(ids)} documents, {len(ids) - len(missing)} with usable OCR, {len(missing)} without")


if __name__ == "__main__":
    {"lists": lists, "texts": texts}[sys.argv[1]](sys.argv[2])
