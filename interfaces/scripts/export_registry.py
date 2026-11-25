"""Export the DAG thread's registry (content/euclid-book1/traces.py) to JSON for the interfaces.
The registry is owned by traces.py; this file only copies it so both sides use the same ids."""
import json, pathlib, runpy
T = runpy.run_path(str(pathlib.Path(__file__).resolve().parents[2] / "content/euclid-book1/traces.py"))
print(json.dumps({"registry": {k: {"role": v["role"], "caption": v["caption"]} for k, v in T["REGISTRY"].items()},
                  "base": sorted(T["BASE"]), "problems": {k: v["routes"] for k, v in T["PROBLEMS"].items()}}, indent=1))
