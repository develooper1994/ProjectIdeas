"""Verify a completed five-pilot build and run the four NP binaries in an isolated fixture directory."""
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BASE = HERE.parent / "np08"
sys.path.insert(0, str(BASE))
from exercise import EXPECTED, LAUNCHER, check, digest

work = Path(sys.argv[1]).resolve()
inputs = work / "run"
if digest(work / "Cargo.lock") != "ded51310fcb3a81393507fceb9a12df216ea8b0a48b367ce2607e41d87561a20":
    raise ValueError("wrong lock")
if {p.name:digest(p) for p in inputs.iterdir()} != json.loads((BASE/"inputs.json").read_text()):
    raise ValueError("fixture mismatch")
messages = [json.loads(line) for line in (work / "build.jsonl").read_text().splitlines()]
if len(messages) < 2 or messages[-1].get("exit") != 0 or messages[-2] != {"reason":"build-finished","success":True}:
    raise ValueError("build incomplete")
report = {"build":messages[-1], "features":{}, "pilots":{}}
binaries = {}
for msg in messages[:-2]:
    if msg["reason"] != "compiler-artifact":
        continue
    target = msg["target"]
    if msg["executable"]:
        binaries[target["name"] if "test" in target["kind"] else
                 Path(target["src_path"]).relative_to(work).parts[0]] = Path(msg["executable"])
    if target["name"] in ("chrono","aws_lc_sys","aws_lc_rs","ring","zstd_sys","libsqlite3_sys",
                          "libduckdb_sys","reqwest","parquet","arrow","rustls","serde_json"):
        report["features"][target["name"]] = msg["features"]
if set(binaries) != set(EXPECTED) | {"decode", "transport"}:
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
    if name in EXPECTED:
        check(lines, name)
        if name != "np03-stress" and lines != previous[name]["stdout"]:
            raise ValueError(name + " changed output")
    else:
        count = 4 if name == "decode" else 3
        if not any(line.startswith(f"test result: ok. {count} passed; 0 failed; 0 ignored; 0 measured; 0 filtered out;")
                   for line in lines):
            raise ValueError(name + " tests incomplete")
    needed = subprocess.check_output(["readelf","-d",exe],text=True)
    report["pilots"][name] = {"sha256":digest(exe), "execution":metrics, "stdout":lines,
        "needed":sorted(line.split("[")[-1].split("]")[0] for line in needed.splitlines() if "(NEEDED)" in line)}
artifacts = {p.name:digest(p) for p in inputs.glob("*.parquet")}
if artifacts != json.loads((BASE / "parquet.json").read_text()):
    raise ValueError("Parquet mismatch")
report["parquet"] = artifacts
print(json.dumps(report, indent=2))
