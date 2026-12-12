"""Check registry caches for the four scoped pilots without fetching or extracting."""
import hashlib
import json
from pathlib import Path
import sys
import tarfile

HERE = Path(__file__).resolve().parent
graph = json.loads((HERE.parent / "np07-candidate/inventory.json").read_text())
cache = Path(sys.argv[1])
packages = {}
for pilot in graph["pilots"].values():
    for key, record in pilot["inventory"].items():
        checksum = record["checksum"]
        if checksum and packages.setdefault(key, checksum) != checksum:
            raise ValueError("checksum conflict " + key)
counts = {"archives": 0, "expanded": 0, "files": 0}
for key, checksum in packages.items():
    stem = key.replace("@", "-")
    archive = cache / (stem + ".crate")
    with archive.open("rb") as stream:
        if hashlib.file_digest(stream, "sha256").hexdigest() != checksum:
            raise ValueError("archive mismatch " + key)
    counts["archives"] += 1
    source = cache.parents[1] / "src" / cache.name / stem
    if not source.is_dir():
        continue
    counts["expanded"] += 1
    expected = set()
    with tarfile.open(archive, "r|gz") as tar:
        for member in tar:
            if member.isdir():
                continue
            name = Path(member.name)
            if not member.isfile() or name.parts[0] != stem or ".." in name.parts:
                raise ValueError("unexpected archive member " + member.name)
            relative = name.relative_to(stem)
            path = source / relative
            if (relative in expected or not path.resolve().is_relative_to(source.resolve())
                    or path.is_symlink() or path.read_bytes() != tar.extractfile(member).read()):
                raise ValueError("expanded mismatch " + member.name)
            expected.add(relative)
    actual = {p.relative_to(source) for p in source.rglob("*") if not p.is_dir()}
    if actual - {Path(".cargo-ok")} != expected:
        raise ValueError("unexpected file " + key)
    counts["files"] += len(expected)
print(json.dumps(counts))
