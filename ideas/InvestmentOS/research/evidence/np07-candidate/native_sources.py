"""Identify bundled native source trees in checksum-verified Cargo packages."""
from collections import defaultdict
import hashlib
import io
import json
from pathlib import Path
import sys
import tarfile

HERE = Path(__file__).resolve().parent
pilots = json.loads((HERE / "inventory.json").read_text())["pilots"]
packages = {k: v["checksum"] for p in pilots.values() for k,v in p["inventory"].items()}
trees = defaultdict(dict)


def add(group, name, content):
    if name in trees[group]:
        raise ValueError("duplicate member")
    trees[group][name] = hashlib.sha256(content).hexdigest()


for package, prefix in [("libsqlite3-sys@0.40.0", "sqlite3/"),
                        ("zstd-sys@2.2.0+zstd.1.6.0", "zstd/"),
                        ("libduckdb-sys@1.20001.0", "duckdb.tar.gz")]:
    stem = package.replace("@", "-")
    blob = (Path(sys.argv[1]) / (stem + ".crate")).read_bytes()
    if hashlib.sha256(blob).hexdigest() != packages[package]:
        raise ValueError("crate checksum mismatch")
    with tarfile.open(fileobj=io.BytesIO(blob)) as archive:
        for member in archive:
            name = member.name.removeprefix(stem + "/")
            if not member.isfile() or not name.startswith(prefix):
                continue
            raw = archive.extractfile(member).read()
            add(package, name, raw)
            if name == "duckdb.tar.gz":
                with tarfile.open(fileobj=io.BytesIO(raw)) as bundled:
                    for item in bundled:
                        if item.isfile() and item.name.startswith("duckdb/third_party/"):
                            group = item.name.split("/")[2]
                            add(package + "/" + group, item.name, bundled.extractfile(item).read())
    if not trees[package]:
        raise ValueError("missing native input")

out = {}
for key, members in sorted(trees.items()):
    data = json.dumps(members, sort_keys=True, separators=(",", ":")).encode("ascii")
    out[key] = {"files": len(members), "sha256": hashlib.sha256(data).hexdigest()}
(HERE / "native-trees.json").write_text(json.dumps(out, indent=2) + "\n")
print(len(out), "groups")
