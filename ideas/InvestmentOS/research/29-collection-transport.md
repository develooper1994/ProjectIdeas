# Collection transport compatibility · 2026-12-13

P1-06a/b design experiment after 5c0167c. No application crate. Linux x86_64, Rust 1.100.1, resolver 3. Exact [test manifest](evidence/collection/Cargo.toml.txt), [test source](evidence/collection/transport.rs.txt), [isolated lock](evidence/collection/Cargo.lock) and [outcome](evidence/collection/results.txt). These are test-only development dependencies. No request was sent.

## Observations

The isolated graph resolved 156 lock records with reqwest 0.13.5 using rustls, tokio 1.54.2 and serde_json 1.0.157. Default reqwest features disabled. rustls 0.23.49, rustls-platform-verifier 0.7.1 and aws-lc-sys 0.48.0 are transitive. [RustSec report](evidence/collection/audit.json) from cargo-audit 0.23.0 against 9af89d8dc6de67777f9d58b78106c8add835ea2b recorded no findings or ignores. This checks Rust advisories only. Verify native TLS sources, platform trust stores, licensing and actual handshake behavior separately.

Three tests passed under [socket denial](evidence/np07-candidate/run_isolated.py). BLS POST body and inclusive limits, the two SEC GET paths and rejected identifiers, plus a stalled future and cumulative byte budget. Client builder options compiled. No socket was opened. TLS, address binding, actual timeout enforcement on sockets and redirects were not exercised. A warm-up build with an empty main reported two unused dependency warnings. The final test-only package has no main and produced no such warnings.

To reproduce in a fresh disposable directory, copy the manifest to Cargo.toml and the lock to Cargo.lock. Copy transport.rs.txt to tests/transport.rs. Provision the locked cache and set the working directory to that temporary directory, then invoke the launcher with the test command.

```sh
python "$INVESTMENTOS/research/evidence/np07-candidate/run_isolated.py" cargo test --locked --offline --test transport -j2
```

## Cross-check with storage

Added the transport test as a fifth member of the [previous disposable workspace](28-combined-resolution.md), removing its local workspace and profile blocks. Used cargo generate-lockfile --offline and cargo metadata --offline --locked --format-version 1 --filter-platform x86_64-unknown-linux-gnu. The [joint candidate](evidence/collection/joint-Cargo.lock) has 315 records. The complete set of name, version and checksum tuples matched the union of the two inputs. The [joint audit](evidence/collection/joint-audit.json) retains chrono RUSTSEC-2026-0543 with no reported vulnerabilities. Resolution only. The four-program allowance has expired. No joint build, application lock approval or release acceptance is claimed.
