# D0-A supplement · prebuilt objects outside the Linux profile

2026-12-13 · Data/Security author evidence · D-COL-09. Supplements the authoritative [joint native review](32-joint-native-review.md) for D-COL-08 COL-R11, which covers the Linux x86_64 profile. This record adds only what that review leaves outside its scope. No build, deployment or gate approval.

## Input and method

The [combined lock](evidence/collection-decode/joint-Cargo.lock), SHA-256 ded51310fcb3a81393507fceb9a12df216ea8b0a48b367ce2607e41d87561a20, has 310 registry records. The joint review verifies the 258 selected for Linux. [inventory.py](evidence/windows-supplement/inventory.py) checks all 310 `.crate` archives, including the 52 outside the Linux profile, against the lock checksums and reads only `Cargo.toml` and member names with `python3 -I`. All 310 matched. Output: [inventory.json](evidence/windows-supplement/inventory.json), SHA-256 dee461cac2e5e290b277deba657576093191e3c5c0fa86fb9edd2461a4c3e77b. Every record declares a license expression; all are permissive or offer a permissive option, consistent with the joint review.

```sh
python3 -I research/evidence/windows-supplement/inventory.py research/evidence/collection-decode/joint-Cargo.lock /path/to/crates
```

## Finding D0A-L2 · prebuilt Windows objects

aws-lc-sys 0.48.0 ships 26 prebuilt Windows x86_64 NASM `.obj` files under `builder/prebuilt-nasm/`, and the activated feature set includes `prebuilt-nasm` through reqwest's rustls chain (`cargo tree -e all --target all`, cargo 1.97.0). Linux does not use them, so the joint review's byte comparison against AWS-LC v5.16.0 does not cover them. A Windows build would link object code not compiled from the reviewed sources.

**Decision.** Windows release builds enable aws-lc-sys `disable-prebuilt-nasm` and pin NASM in the build environment, so all linked crypto code is built from reviewed sources. Record the NASM version in the Windows target evidence. Until then, no Windows profile includes the transport graph.
