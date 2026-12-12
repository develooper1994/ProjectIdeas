"""Build an offline review packet. Supply upstream tag archive and Boost 1.0 text."""
import hashlib
import json
from pathlib import Path
import sys
import tarfile

HERE = Path(__file__).resolve().parent
ARCHIVE = "1deae9d4917bd069c46c25c6ddbe51a2ef06cc7c12e6a10132af4fa0fb834a14"
BOOST = "c9bff75738922193e67fa726fa225535870d2aa1059f91452c411736284ad566"
PREFIX = "duckdb-2.0.1/third_party/"


def verify(raw, digest):
    if hashlib.sha256(raw).hexdigest() != digest:
        raise ValueError("unexpected notice bytes")
    return raw


def collect(archive, boost):
    groups = json.loads((HERE / "duckdb-upstream.json").read_text())
    expected = {}
    for group, record in groups.items():
        entries = record["notice_candidates"]
        if not entries or record["missing"] or record["changed"]:
            raise ValueError("unresolved upstream match")
        for path, digest in entries.items():
            if path.split("/")[0] != group or path in expected:
                raise ValueError("invalid notice identity")
            expected[path] = digest
    found = {}
    with archive.open("rb") as stream:
        if hashlib.file_digest(stream, "sha256").hexdigest() != ARCHIVE:
            raise ValueError("wrong DuckDB archive")
        stream.seek(0)
        with tarfile.open(fileobj=stream, mode="r|gz") as tar:
            for member in tar:
                if not member.isfile() or not member.name.startswith(PREFIX):
                    continue
                name = member.name[len(PREFIX):]
                if name == "concurrentqueue/lightweightsemaphore.h":
                    lines = tar.extractfile(member).read().splitlines(keepends=True)
                    note = b"".join(lines[53:71])
                    if not note.startswith(b"// LICENSE:") or b"source distribution." not in note:
                        raise ValueError("semaphore notice boundaries changed")
                    found[name + "#54-71"] = note
                if name in expected:
                    if name in found:
                        raise ValueError("duplicate notice")
                    found[name] = verify(tar.extractfile(member).read(), expected[name])
    if set(found) != set(expected) | {"concurrentqueue/lightweightsemaphore.h#54-71"}:
        raise ValueError("incomplete notice set")
    found["ska_sort/BOOST-LICENSE-1.0"] = verify(boost.read_bytes(), BOOST)
    return found


if __name__ == "__main__":
    parts = collect(Path(sys.argv[1]), Path(sys.argv[2]))
    packet = b"".join(b"\n--- " + key.encode() + b" ---\n" + value + b"\n"
                      for key, value in sorted(parts.items()))
    with Path(sys.argv[3]).open("xb") as output:
        output.write(packet)
    print(len(parts), len(packet), hashlib.sha256(packet).hexdigest())
