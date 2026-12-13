"""Review-only verifier. Inputs are local Linux Cargo metadata, crate cache and pinned BOM schema."""
import hashlib
import json
from pathlib import Path
import sys
import tarfile
import tomllib

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "np07-candidate"))
from sbom import render, SCHEMA_SHA, Draft7Validator, FormatChecker

def digest(raw):
    return hashlib.sha256(raw).hexdigest()

def save(name, obj):
    (HERE / name).write_text(json.dumps(obj, sort_keys=True, separators=(",", ":")) + "\n")

metadata, cache, schema = map(Path, sys.argv[1:])
if digest(schema.read_bytes()) != SCHEMA_SHA:
    raise ValueError("wrong CycloneDX schema")
lock = tomllib.loads((HERE.parent / "collection-decode/joint-Cargo.lock").read_text())
checksums = {p["name"]+"@"+p["version"]:p.get("checksum") for p in lock["package"]}
data = json.loads(metadata.read_text())
keys = {p["id"]:p["name"]+"@"+p["version"] for p in data["packages"]}
nodes = {p["id"]:p for p in data["resolve"]["nodes"]}
inventory = {}
native = {}
for p in data["packages"]:
    key = keys[p["id"]]
    node = nodes[p["id"]]
    sha = checksums[key]
    if p["source"]:
        archive = cache / (p["name"]+"-"+p["version"]+".crate")
        if not p["license"] or digest(archive.read_bytes()) != sha:
            raise ValueError(key)
        root = Path(p["manifest_path"]).parent
        files = {}
        with tarfile.open(archive) as crate:
            for member in crate:
                if not member.isfile():
                    continue
                relative = member.name.split("/",1)[1]
                raw = crate.extractfile(member).read()
                if raw != (root / relative).read_bytes():
                    raise ValueError((key,relative))
                if p["links"]:
                    files[relative] = digest(raw)
        if files:
            native[key] = dict(files=len(files), tree=digest(json.dumps(files,sort_keys=True).encode()),
                               notices={k:v for k,v in files.items() if any(
                                   s in Path(k).name.lower() for s in ("license","notice","copying"))})
    elif sha or p["id"] not in data["workspace_members"]:
        raise ValueError(key)
    inventory[key] = dict(checksum=sha,license=p["license"],features=sorted(node["features"]),
                          deps=sorted(keys[x] for x in node["dependencies"]))
if len(inventory) != 263 or len(data["workspace_members"]) != 5 or len(checksums) != 315:
    raise ValueError("unexpected graph")
save("inventory.json",dict(linux=inventory, native=native,
                           outside_linux=sorted(checksums.keys()-inventory.keys())))
# Synthetic root describes a workspace. Preserve all five member identities.
roots = sorted(keys[x] for x in data["workspace_members"])
# Validate each member's reachable subgraph using the existing renderer.
components, edges = {}, {}
for root in roots:
    pending, sub = [root], {}
    while pending:
        key = pending.pop()
        if key not in sub:
            sub[key] = inventory[key]
            pending.extend(sub[key]["deps"])
    member = render(sub)
    components[root] = member["metadata"]["component"]
    components.update({item["bom-ref"]:item for item in member["components"]})
    edges.update({edge["ref"]:edge for edge in member["dependencies"]})
if components.keys() != inventory.keys() or edges.keys() != inventory.keys():
    raise ValueError("missing workspace member or dependency")
workspace = "offline-workspace@0.0.0"
edges[workspace] = {"ref":workspace, "dependsOn":roots}
bom = {"bomFormat":"CycloneDX", "specVersion":"1.6", "version":1,
       "metadata":{"component":{"bom-ref":workspace, "type":"application",
                                "name":"offline-workspace", "version":"0.0.0"}},
       "components":[components[k] for k in sorted(components)],
       "dependencies":[edges[k] for k in sorted(edges)]}
Draft7Validator(json.loads(schema.read_bytes()),format_checker=FormatChecker()).validate(bom)
save("workspace.cdx.json",bom)
print(len(inventory),len(native),len(roots))
