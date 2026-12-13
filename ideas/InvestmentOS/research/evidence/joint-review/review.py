"""Offline design checks against a clean archived InvestmentOS tree. No status writes."""
from hashlib import sha1, sha256
from itertools import permutations
import json
from pathlib import Path
import subprocess
import sys

if not __debug__:
    raise ValueError("assertions required")
root = Path(sys.argv[1]).resolve()
read = lambda name: json.loads((root/name).read_bytes())
plan = read("planning/card-register.json")
briefs = read("planning/p0-p1-brief-manifest.json")
cards = {c["id"]:c for c in plan["cards"]}
order = plan["validated_topological_order"]
assert len(order) == len(cards) == len(plan["cards"]) == 90 and set(order) == cards.keys()
releases = {x["version"]:x["rank"] for x in plan["releases"]}
releases["0.0.0-design"] = 0
for key, card in cards.items():
    assert card["product"] in plan["products"]
    for dep in card["depends_on"] + card["child_ids"]:
        assert order.index(dep) < order.index(key)
        assert releases[cards[dep]["target_investmentos_version"]] <= releases[card["target_investmentos_version"]]
        assert card["conditional"] or not cards[dep]["conditional"]
    for child in card["child_ids"]:
        assert cards[child]["parent_id"] == key
    if "parent_id" in card:
        parent = cards[card["parent_id"]]
        assert key in parent["child_ids"] and parent["id"] not in card["depends_on"]
        assert set(parent["depends_on"]) <= set(card["depends_on"])
        for field in ("product","target_product_version","target_investmentos_version","conditional"):
            assert parent[field] == card[field]
    else:
        for field, mapping in (("requirements","requirement_map"),("tests","test_map")):
            assert set(card[field]) == {k for k,v in plan[mapping].items() if key in v}
for field, count in (("requirement_map",15),("test_map",20)):
    assert len(plan[field]) == count and all(v and set(v) <= cards.keys() for v in plan[field].values())

pins = {}
def verify(item):
    if isinstance(item, dict):
        if "git_blob" in item:
            path = (root/item["path"]).resolve()
            assert path.is_relative_to(root)
            raw = path.read_bytes()
            assert sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest() == item["git_blob"], path
            pins[item["path"]] = sha256(raw).hexdigest()
        for value in item.values():
            verify(value)
    elif isinstance(item,list):
        for value in item:
            verify(value)
verify(briefs)
leaves = [x["id"] for x in briefs["leaves"] if not cards[x["id"]]["conditional"]]
assert len(leaves) == len(set(leaves)) == 28 and all(cards[k]["status"] == "PLANNED" for k in leaves)

# PIT must filter by knowledge before excluding superseded revisions.
pit = read("fixtures/design/p1-pit.json")
n = 0
for case in pit["cases"]:
    q = case["query"]
    for rows in permutations(pit["rows"]):
        if q["knowledge_mode"] == "LOCAL_KNOWN":
            known = [r for r in rows if max(r["received_at"],r["accepted_at"]) <= q["as_of"]]
        else:
            assert q["knowledge_mode"] == "PUBLIC_RECONSTRUCTED"
            known = [r for r in rows if r["available"] and r["available"]["latest"] <= q["as_of"]]
        removed = {r["supersedes_id"] for r in known}
        assert sorted(r["decimal_value"] for r in known if r["revision_id"] not in removed) == case["expected_values"]
        n += 1

def run(args):
    result = subprocess.run([sys.executable,"-B",*args],cwd=root,check=True,capture_output=True,
                            text=True,timeout=120)
    return result.stdout or result.stderr

outcomes = {}
for folder in ("specifications/sql","specifications/checks","fixtures/design/checks"):
    for script in sorted((root/folder).glob("*_reference.py")):
        key = script.relative_to(root).as_posix()
        try:
            out = run([key])
        except subprocess.CalledProcessError as error:
            print(error.stderr,file=sys.stderr)
            raise
        assert out.strip(), key
        outcomes[key] = "PASS"
tests = run(["-m","unittest","discover","-s","fixtures/design/checks","-p","*.py"])
assert "Ran 39 tests" in tests and tests.strip().endswith("OK")
print(json.dumps(dict(cards=len(cards),pins=pins,planned=len(leaves),pit_permutations=n,
                      collection=39,scripts=outcomes),indent=2,sort_keys=True))
