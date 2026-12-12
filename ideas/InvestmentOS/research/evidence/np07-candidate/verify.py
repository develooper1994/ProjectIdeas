"""Verify saved NP07 inputs from an isolated pilot archive. Optionally stage verified files in a new directory."""
import hashlib
import json
from pathlib import Path
import sys
import tomllib

HERE = Path(__file__).resolve().parent
data = json.loads((HERE / "inventory.json").read_text())
root = Path(sys.argv[1])
if set(data["pilots"]) != {"np03-stress", "np04", "np04-logical", "np05"}:
    raise ValueError("pilot list mismatch")

verified = {}
for name, record in data["pilots"].items():
    source = root / ".pilot" / name
    lock = (HERE / (name + "-Cargo.lock") if name.startswith("np04")
            else source / "Cargo.lock").read_bytes()
    manifest = (source / "Cargo.toml").read_bytes()
    main = (source / "src/main.rs").read_bytes()
    if name.startswith("np04"):
        manifest = manifest.replace(b"=56.2.1", b"=60.2.0").replace(b"=1.4.5", b"=1.20001.0")
        main = main.replace(b"set_max_row_group_size(65536)",
                            b"set_max_row_group_row_count(Some(65536))")
        if name == "np04":
            main = main.replace(b'"1.4.5"', b'"2.0.1"')
        else:
            main = main.replace(b",path::Path,", b",")
    inputs = {"Cargo.toml": manifest, "src/main.rs": main, "Cargo.lock": lock}
    if {k: hashlib.sha256(v).hexdigest() for k,v in inputs.items()} != record["sha256"]:
        raise ValueError(name + " input mismatch")
    verified[name] = inputs
    packages = tomllib.loads(lock.decode())["package"]
    inv = record["inventory"]
    expected = {p["name"] + "@" + p["version"]: p.get("checksum") for p in packages}
    if len(expected) != len(packages) or expected != {k:v["checksum"] for k,v in inv.items()}:
        raise ValueError(name + " inventory mismatch")
    for key, package in inv.items():
        for dep in package.get("deps", []):
            if dep not in inv or inv[dep].get("lock_only"):
                raise ValueError(key + " invalid dependency " + dep)
    audit = record["audit"]
    if audit["settings"]["ignore"] or audit["vulnerabilities"]["found"] or (
            audit["lockfile"]["dependency-count"] != len(inv)):
        raise ValueError(name + " inspect audit")
    print(name, len(inv), "verified", sorted(audit["warnings"]))

if len(sys.argv) == 3:
    destination = Path(sys.argv[2])
    destination.mkdir()
    for name, inputs in verified.items():
        for relative, raw in inputs.items():
            path = destination / ".pilot" / name / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("xb") as output:
                output.write(raw)
