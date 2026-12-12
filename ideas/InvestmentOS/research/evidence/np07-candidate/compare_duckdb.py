"""Compare bundled third-party regular files with the upstream DuckDB release."""
import hashlib
import json
from pathlib import Path
import sys
import tarfile

HERE = Path(__file__).resolve().parent


def scan(path, expected, root):
    with path.open("rb") as stream:
        if hashlib.file_digest(stream, "sha256").hexdigest() != expected:
            raise ValueError("unexpected archive digest")
    files = {}
    with tarfile.open(path, "r|gz") as archive:
        for m in archive:
            if not m.isfile() or not m.name.startswith(root):
                continue
            name = m.name[len(root):]
            if name in files:
                raise ValueError("duplicate member")
            files[name] = hashlib.file_digest(archive.extractfile(m), "sha256").hexdigest()
    return files


def compare(bundled, upstream):
    results = {}
    for path, digest in sorted(bundled.items()):
        group = path.split("/")[0]
        item = results.setdefault(group, {"equal": 0, "changed": [], "missing": [],
                                          "notice_candidates": {}})
        if path not in upstream:
            item["missing"].append(path)
        elif digest != upstream[path]:
            item["changed"].append(path)
        else:
            item["equal"] += 1
    for path, digest in sorted(upstream.items()):
        group = path.split("/")[0]
        if group in results and Path(path).name.lower().startswith(
                ("license", "licence", "copying", "notice", "copyright")):
            results[group]["notice_candidates"][path] = digest
    return results


if __name__ == "__main__":
    bundled = scan(Path(sys.argv[1]),
                   "ac16c8bac0a0ac4d6bda450a4d0eb98dc80698ae61a2c62e3e0d643e27882b6e",
                   "duckdb/third_party/")
    upstream = scan(Path(sys.argv[2]),
                    "1deae9d4917bd069c46c25c6ddbe51a2ef06cc7c12e6a10132af4fa0fb834a14",
                    "duckdb-2.0.1/third_party/")
    result = compare(bundled, upstream)
    expected = json.loads((HERE / "native-trees.json").read_text())
    counts = {k.split("/")[1]: v["files"] for k,v in expected.items() if "/" in k}
    observed = {k: v["equal"] + len(v["changed"]) + len(v["missing"])
                for k,v in result.items()}
    if not upstream or counts != observed:
        raise ValueError("unexpected tree coverage")
    print(json.dumps(result, indent=2, sort_keys=True))
