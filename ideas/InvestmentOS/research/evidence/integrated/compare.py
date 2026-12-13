"""Compare the four baseline dependency inventories with combined Cargo metadata."""
import json
from pathlib import Path
import sys
import tomllib

HERE = Path(__file__).resolve().parent
old = json.loads((HERE.parent / "np07-candidate/inventory.json").read_text())["pilots"]
metadata = json.loads(Path(sys.argv[1]).read_text())
locked = tomllib.loads((HERE / "Cargo.lock").read_text())["package"]
def key(x):
    return x["name"] + "@" + x["version"]

baseline = {}
for pilot in old.values():
    for name, entry in pilot["inventory"].items():
        if baseline.setdefault(name, entry["checksum"]) != entry["checksum"]:
            raise ValueError("conflicting checksums " + name)
if {key(p): p.get("checksum") for p in locked} != baseline or len(locked) != len(baseline):
    raise ValueError("package identity changed")
names = {p["id"]: key(p) for p in metadata["packages"]}
if len(set(names.values())) != len(names) or set(names.values()) - baseline.keys():
    raise ValueError("unexpected resolution")
graph = {names[n["id"]]: {"features": sorted(n["features"]),
                           "deps": sorted(names[d] for d in n["dependencies"])}
         for n in metadata["resolve"]["nodes"]}
result = {}
for pilot, record in old.items():
    roots = [k for k,v in record["inventory"].items() if v["checksum"] is None]
    root, = roots
    pending, seen = [root], set()
    while pending:
        k = pending.pop()
        if k not in seen:
            seen.add(k)
            pending.extend(graph[k]["deps"])
    prior = {k:v for k,v in record["inventory"].items() if not v.get("lock_only")}
    additions = {}
    for k in sorted(seen & prior.keys()):
        if set(prior[k]["features"]) - set(graph[k]["features"]):
            raise ValueError("lost baseline features " + k)
        extra = sorted(set(graph[k]["features"]) - set(prior[k]["features"]))
        if extra:
            additions[k] = extra
    result[pilot] = {"extra_features": additions, "additional_nodes": sorted(seen-prior.keys()),
                     "removed_nodes": sorted(prior.keys()-seen)}
print(json.dumps({"locked": len(locked), "resolved": len(graph),
                  "pilots": result, "graph": graph}, sort_keys=True, indent=2))
