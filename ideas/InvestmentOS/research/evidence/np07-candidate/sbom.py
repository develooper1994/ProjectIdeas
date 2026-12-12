"""Render scoped CycloneDX 1.6 documents from the recorded Cargo metadata."""
from pathlib import Path
import hashlib
import json
import sys
from jsonschema import Draft7Validator, FormatChecker

HERE = Path(__file__).resolve().parent
SCHEMA_SHA = "3e92dddbc30cf7f6a02b80f0942b1a4cfd4fb1c26f1dfc4310afa9d613cafb93"


def render(inventory):
    components, edges, roots = [], [], []
    for key, entry in sorted(inventory.items()):
        if entry.get("lock_only"):
            continue
        name, version = key.split("@")
        item = {"bom-ref": key, "type": "library", "name": name, "version": version}
        if entry["checksum"]:
            item["purl"] = "pkg:cargo/" + key.replace("+", "%2B")
            item["hashes"] = [{"alg": "SHA-256", "content": entry["checksum"]}]
            # Cargo historically accepted slash syntax for dual licensing.
            expr = entry["license"].replace("/", " OR ")
            item["licenses"] = [{"expression": expr}]
            components.append(item)
        else:
            item["type"] = "application"
            roots.append(item)
        edges.append({"ref": key, "dependsOn": entry["deps"]})
    root, = roots
    keys = {edge["ref"] for edge in edges}
    graph = {edge["ref"]: edge["dependsOn"] for edge in edges}
    pending, seen = [root["bom-ref"]], set()
    while pending:
        key = pending.pop()
        if key not in seen:
            seen.add(key)
            pending.extend(graph[key])
    if keys != seen:
        raise ValueError("unreachable node")
    return {"bomFormat": "CycloneDX", "specVersion": "1.6", "version": 1,
            "metadata": {"component": root}, "components": components,
            "dependencies": edges}


if __name__ == "__main__":
    schema = Path(sys.argv[1]).read_bytes()
    if hashlib.sha256(schema).hexdigest() != SCHEMA_SHA:
        raise ValueError("unexpected CycloneDX schema")
    validator = Draft7Validator(json.loads(schema), format_checker=FormatChecker())
    source = json.loads((HERE / "inventory.json").read_text())
    for name, pilot in source["pilots"].items():
        bom = render(pilot["inventory"])
        validator.validate(bom)
        target = HERE / (name + ".cdx.json")
        target.write_text(json.dumps(bom, separators=(",", ":"), sort_keys=True) + "\n")
        print(name, len(bom["components"]), "registry components")
