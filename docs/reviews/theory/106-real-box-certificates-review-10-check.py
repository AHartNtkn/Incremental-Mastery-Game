"""Reproduces the figures of theory review 10 of note 106 (round 5, reader B).

Run from the repository root: python3 docs/reviews/theory/106-real-box-certificates-review-10-check.py
It writes nothing: ask.py's save and stage are replaced in memory, and its exit is caught.
"""
import importlib.util, json, pathlib, re
ROOT=pathlib.Path.cwd()
D5=json.loads((ROOT/"docs/ask-drafts/real-box-certificates-5.json").read_text())
D4=json.loads((ROOT/"docs/ask-drafts/real-box-certificates-4.json").read_text())
spec=importlib.util.spec_from_file_location("ask",ROOT/"procedure/ask.py");ask=importlib.util.module_from_spec(spec);spec.loader.exec_module(ask)
saved={};ask.save=lambda s,d:saved.update(d=json.loads(json.dumps(d)));ask.stage=lambda *a,**k:None
d={"slug":"rerun","steps":{}}
for k in ["A1","A2"]:
    try:
        ask.parse(k,json.loads(json.dumps(D5["steps"][k])),d); d["steps"][k]=D5["steps"][k]; print(k,"parses")
    except SystemExit as e: print(k,"exit:",str(e).splitlines()[0][:300])
strip=lambda e:{k:v for k,v in e.items() if k!="date"}
print("exit equal:", "d" in saved and strip(saved["d"].get("exit",{}))==strip(D5["exit"]))
print("steps equal:", "d" in saved and saved["d"]["steps"]==D5["steps"])
print("A1 diff from round 4:", {k for k in D5["steps"]["A1"] if D5["steps"]["A1"][k]!=D4["steps"]["A1"].get(k)})
r4={i["name"]:i for i in D4["steps"]["A2"]["inputs"]}; r5={i["name"]:i for i in D5["steps"]["A2"]["inputs"]}
print("rows added:", set(r5)-set(r4), "removed:", set(r4)-set(r5), "changed:", [n for n in r4 if n in r5 and r4[n]!=r5[n]])
print("disposal equal:", D4["steps"]["A2"]["disposal"]==D5["steps"]["A2"]["disposal"], "search equal:", D4["steps"]["A2"]["search"]==D5["steps"]["A2"]["search"])
rows=D5["steps"]["A2"]["inputs"]
q=[i for i in rows if i.get("quote") and not i["source"].startswith("PENDING")]
print("quoted rows",len(q),"not found:",[i["name"] for i in q if i["quote"] not in (ask.enclosing(i["source"],i["quote"]) or "")])
disp={x["unit"]:x for x in D5["steps"]["A2"]["disposal"]}
g4="content/grade4/DOMAIN.md#what-the-bank-will-store-s4-s5"; print("g4 S4/S5 reason:",disp.get(g4))
print("grade4_precedent source:", r5["grade4_precedent"]["source"])
print("rank stage decision mentioned:", "rank stage" in json.dumps(D5).lower() or "rank stage" in (ROOT/"docs/theory/106-real-box-certificates-resolution.md").read_text().split("## 9.")[-1].lower())
# rule 12 whole as rendered for row computed
c=r5["computed"]; t=re.sub(r"\s+"," ",ask.enclosing(c["source"],c["quote"]))
print("row computed renders 'proofs' as a chosen input:", "proofs) are written" in t)
print(t[:900])
r=r5["restriction"]; t=re.sub(r"\s+"," ",ask.enclosing(r["source"],r["quote"]))
print("row restriction renders 'seek another realization' and 'different declared scope':","seek another realization" in t, "different declared scope" in t)
n56=ask.source_text("docs/theory/56-correct-by-construction-resolution.md#3-what-stays-a-check-and-why")
print("note 56 §3 'impossible ... not because it is easier':", "construction is impossible for its property, not because it is easier" in re.sub(r"\s+"," ",n56))
print("excluded values sourced to CLAUDE.md:",[x["value"] for x in D5["steps"]["A1"]["components"][0]["excluded"] if x["source"]=="CLAUDE.md"])
print("X options:",[o["label"] for o in D5["steps"]["A1"]["options"] if o["setting"]["failing cells"].startswith("another")])

dec=(ROOT/"docs/decisions.md").read_text()
w=dec.split("## 2026-11-26: The workflow is correct by construction")[1].split("\n## ")[0]
print("decision text: '(c) judgment or proof no function decides':", "judgment or proof no function decides" in re.sub(r"\s+"," ",w))
cert=(ROOT/"content/grade4/procedure/tools/certify.py").read_text()
print("certify.py 'too large to enumerate':", "too large to enumerate" in re.sub(r"\s+"," ",cert))
print("certify.py's bound:", next(l.strip() for l in cert.splitlines() if l.startswith("LIMIT")))
dom=re.sub(r"\s+"," ",(ROOT/"content/euclid-book1/DOMAIN.md").read_text())
print("Book I DOMAIN.md uses 'mandatory':", "mandatory" in dom.lower(), "| records the boxes as restricted:", "step 4 records every one of them as `restricted`" in dom)
sw=json.loads((ROOT/"content/euclid-book1/procedure/sweep.json").read_text())["totals"]
print("sweep totals:", sw)
