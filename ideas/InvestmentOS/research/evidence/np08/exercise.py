"""Run compiled pilots under the Linux child filter and save bounded evidence."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tomllib

HERE = Path(__file__).resolve().parent
LAUNCHER = HERE.parent / "np07-candidate/run_isolated.py"
EXPECTED = {
    "np04": ["ARROW_ROUNDTRIP_PASS rows=3 fields=31", "LINKED_DUCKDB v2.0.1",
             "DUCKDB_ROUNDTRIP_PASS rows=3 fields=31 files=2",
             "CORRUPT_FOOTER_REJECT_PASS", "NP04_PHYSICAL_PARTIAL_PASS"],
    "np04-logical": ["NP04_LOGICAL_FIXTURE_PASS rows=3 fields=31 digest="
                     "c6f44839d94a751ff28b2cb2ae714722b1ebd91646724f8281f68d56e5543330",
                     "NP04_NESTED_LIST_AND_MICROS_PASS",
                     "NP04_ROW_HASH_AND_DUPLICATE_REJECTION_PASS",
                     "NP04_DESCRIPTOR_EMPTY_CORRUPTION_REJECTION_PASS",
                     "NP04_LOGICAL_NATIVE_PASS"],
    "np03-stress": ["NP03_STRESS_LINKED 3.54.1 ", "NP03_BUSY_TIMEOUT_PASS ",
                    "NP03_CONCURRENT_WAL_PASS committed=256 rollback_absent=32 ",
                    "NP03_PROCESS_DEATH_PASS precommit_absent postcommit_present",
                    "NP03_STRESS_BACKUP_PASS rows=258", "NP03_NATIVE_STRESS_PASS"],
    "np05": ["NP05_JCS_AND_STRICT_JSON_PASS", "NP05_DECIMAL_PASS", "NP05_TIME_UUID_PASS",
             "NP05_PIT_CONTENT_HASH_PASS", "NP05_SCHEMA_CASES_PASS 71", "NP05_PARTIAL_PASS"],
}


def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def check(lines, pilot):
    for marker in EXPECTED[pilot]:
        if sum(line.startswith(marker) if marker.endswith(" ") else line == marker
               for line in lines) != 1:
            raise ValueError("missing or duplicate " + marker)
    if pilot == "np05":
        cases = [s.split() for s in lines if s.startswith("SCHEMA_CASE ")]
        if (len(cases) != 71 or len({tuple(c[1:3]) for c in cases}) != 71 or
                any(len(c) != 5 or c[3:] not in (["expected=true", "actual=true"],
                                                 ["expected=false", "actual=false"]) for c in cases)):
            raise ValueError("schema result mismatch")


def run(base):
    work = base / "np08"
    inputs = work / "run"
    hashes = json.loads((HERE / "inputs.json").read_text())
    if {p.name: digest(p) for p in inputs.iterdir()} != hashes:
        raise ValueError("expected fresh, hash-matched inputs")
    results = {}
    for name in EXPECTED:
        manifest = tomllib.loads((base / ".pilot" / name / "Cargo.toml").read_text())
        exe = work / "target/debug" / manifest["package"]["name"]
        record = {"binary_sha256": digest(exe)}
        for step in ("build", "test"):
            log = (work / (name + "." + step)).read_text().splitlines()
            measurement = json.loads(log[-1])
            if measurement["exit"] != 0:
                raise ValueError(name + " failed " + step)
            record[step] = measurement
            if step == "test":
                record["harness"] = [s for s in log if s.startswith("test result:")]
        args = [sys.executable, LAUNCHER, exe]
        if name == "np03-stress":
            args.append(".")
        result = subprocess.run(args, cwd=inputs, check=True, stdout=subprocess.PIPE,
                                text=True, timeout=180)
        lines = result.stdout.splitlines()
        record["execution"] = json.loads(lines.pop())
        check(lines, name)
        record["stdout"] = lines
        results[name] = record
    return results


if __name__ == "__main__":
    print(json.dumps(run(Path(sys.argv[1]).resolve()), indent=2))
