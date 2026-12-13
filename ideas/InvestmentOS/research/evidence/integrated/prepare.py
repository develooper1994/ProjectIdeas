"""Prepare one disposable resolver-3 workspace from the four verified pilot inputs."""
import hashlib
import json
from pathlib import Path
import sys
import tomllib

HERE = Path(__file__).resolve().parent
source, dest = map(Path, sys.argv[1:])
records = json.loads((HERE.parent / "np07-candidate/inventory.json").read_text())["pilots"]
dest.mkdir()
for key, record in records.items():
    files = {}
    for relative, digest in record["sha256"].items():
        data = (source / ".pilot" / key / relative).read_bytes()
        if hashlib.sha256(data).hexdigest() != digest:
            raise ValueError(key + " " + relative)
        files[relative] = data
    manifest = files["Cargo.toml"].decode()
    manifest = manifest.replace('[workspace]\nresolver = "3"\n', '')
    manifest = manifest.replace('[profile.dev]\ndebug = 0', '')
    new = tomllib.loads(manifest)
    old = tomllib.loads(files["Cargo.toml"].decode())
    if new != {k:old[k] for k in ("package", "dependencies")}:
        raise ValueError("unexpected manifest edit")
    child = dest / key
    (child / "src").mkdir(parents=True)
    (child / "Cargo.toml").write_text(manifest)
    (child / "src/main.rs").write_bytes(files["src/main.rs"])
(dest / "Cargo.toml").write_text('[workspace]\nresolver = "3"\nmembers = ' +
                               json.dumps(sorted(records)) + '\n[profile.dev]\ndebug = 0\n')
