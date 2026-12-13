"""Validate the recorded workspace build, run its exact binaries and compare NP08."""
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
BASE = HERE.parent / "np08"
sys.path.insert(0, str(BASE))
from exercise import EXPECTED, LAUNCHER, check, digest

work = Path(sys.argv[1]).resolve()
inputs = work / "run"
if digest(work / "Cargo.lock") != digest(HERE / "Cargo.lock"):
    raise ValueError("lock mismatch")
if {p.name:digest(p) for p in inputs.iterdir()} != json.loads((BASE/"inputs.json").read_text()):
    raise ValueError("fixture mismatch")
messages = [json.loads(line) for line in (work / "build.jsonl").read_text().splitlines()]
if messages[-1]["exit"] or messages[-2] != {"reason":"build-finished","success":True}:
    raise ValueError("build incomplete")
report = {"build":messages[-1], "units":[], "pilots":{}}
binaries = {}
for msg in messages[:-2]:
    if msg["reason"] != "compiler-artifact":
        continue
    target = msg["target"]
    if msg["executable"] and "bin" in target["kind"]:
        key = Path(target["src_path"]).relative_to(work).parts[0]
        binaries[key] = Path(msg["executable"])
    if target["name"] in ("serde_json", "chrono", "ahash", "num_traits", "arrow", "libduckdb_sys"):
        report["units"].append({"name":target["name"], "features":msg["features"],
                                "reused":msg["fresh"]})
if binaries.keys() != EXPECTED.keys():
    raise ValueError("missing pilot")
previous = json.loads((BASE / "results.json").read_text())
for name, exe in sorted(binaries.items()):
    args = [sys.executable, LAUNCHER, exe]
    if name == "np03-stress":
        args.append(".")
    result = subprocess.run(args, cwd=inputs, check=True, stdout=subprocess.PIPE,
                            text=True, timeout=180)
    lines = result.stdout.splitlines()
    metrics = json.loads(lines.pop())
    check(lines, name)
    if name != "np03-stress" and lines != previous[name]["stdout"]:
        raise ValueError(name + " changed output")
    report["pilots"][name] = {"sha256":digest(exe), "execution":metrics, "stdout":lines}
artifacts = {p.name:digest(p) for p in inputs.glob("*.parquet")}
if artifacts != json.loads((BASE / "parquet.json").read_text()):
    raise ValueError("Parquet mismatch")
report["parquet"] = artifacts
print(json.dumps(report, indent=2))
