"""Prepare deterministic pilot inputs in a new disposable directory."""
import hashlib
import json
from pathlib import Path
import shutil
import sys
import uuid

ROOT = Path(__file__).resolve().parents[3]
SQL = ROOT / "specifications/sql"
out = Path(sys.argv[1])
out.mkdir()
manifest = json.loads((SQL / "migration-reference-manifest.json").read_text())
sources = {}
for name, blob in manifest["source_blobs"].items():
    raw = (SQL / name).read_bytes()
    if hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest() != blob:
        raise ValueError(name)
    if name == "p0-budget-schema.sql":
        raw = raw.replace(b"PRAGMA foreign_keys = ON;\nBEGIN IMMEDIATE;\n", b"", 1)
        raw = raw.removesuffix(b"COMMIT;\n")
    sources[name] = raw
for migration in manifest["migrations"]:
    version = str(migration["version"])
    script = b"".join(sources[f] for f in migration["files"])
    if hashlib.sha256(script).hexdigest() != migration["sha256"]:
        raise ValueError("migration " + version)
    (out / (version + ".sql")).write_bytes(script)
    (out / (version + ".sha256")).write_text(migration["sha256"])

for name in ["observation-physical-layout.json", "p1.schema.json",
             "provider-parameters.schema.json"]:
    shutil.copyfile(ROOT / "contracts/v1" / name, out / name)
for name in ["p1-result-types.json", "p1-collector-export.json",
             "provider-parameters.json", "p1-pit.json"]:
    shutil.copyfile(ROOT / "fixtures/design" / name, out / name)
namespace = uuid.UUID("9afce3f2-7322-5ef1-8509-7d4d5933af70")
(out / "uuid-expected.txt").write_text(str(uuid.uuid5(namespace, '["instrument","fixture","ABC"]')))
(out / "descriptor-expected.txt").write_text(
    "56ab1a6b93ab58bd90d9c4d60e043d0902d66f8d7e49321743761c525c21dd2c")
print(json.dumps({p.name: hashlib.sha256(p.read_bytes()).hexdigest()
                  for p in out.iterdir()}, indent=2, sort_keys=True))
