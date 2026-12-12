# NP05 — extended native capability, collector, configuration and PIT checks

Date: 2026-12-12. Actual design reference execution; no application implementation, actual authority grants or production acceptance.

Initial [run 48995022817](https://github.com/develooper1994/ProjectIdeas/actions/runs/48995022817), job 150698046428, compiled successfully and passed capability 10/10, collector 11/11 and configuration reference checks, then failed PIT-02: the probe compared QuerySpec.ids to Observation.id instead of Observation.series_id. Fixture confirms query uses series ID; revision grouping corrected to source and logical observation ID. No fixture, contract, expected value or dependency version changed.

Actual [retry 48995201859](https://github.com/develooper1994/ProjectIdeas/actions/runs/48995201859), job 150698632092, SUCCESS. Workflow commit 34c4c8211e0ccc04814628354713ab59ae8095be; source commit 8499fcfba087197715a76dfa187f694c37783c04; source blob a2c5fb87eeed43ef38c8ca2085b3e3d370010dbe; review commit 98dcc030f55c1be8dcab42a615934b9178577542. Original [NP05 lock](evidence/np05-Cargo.lock) exact SHA-256 324ea3f9e6f550919ccf45d5dc1253569c9074843cac050a2fbe0083aaf7e8d1 verified; eight exact source fixture/schema blobs verified; Rust 1.100.1; locked offline build and network-isolated execution.

```text
CAP_CASE "CAP-01" ALLOW
CAP_CASE "CAP-02" FORBIDDEN
CAP_CASE "CAP-03" FORBIDDEN
CAP_CASE "CAP-04" FORBIDDEN
CAP_CASE "CAP-05" FORBIDDEN
CAP_CASE "CAP-06" FORBIDDEN
CAP_CASE "CAP-07" RIGHTS_DENIED
CAP_CASE "CAP-08" BUDGET_EXHAUSTED
CAP_CASE "CAP-09" FORBIDDEN
CAP_CASE "CAP-10" FORBIDDEN
NP05_CAPABILITY_REFERENCE_PASS 10
COLLECTOR_CASE OK OK
COLLECTOR_CASE MANIFEST MANIFEST_HASH
COLLECTOR_CASE TRUNCATE BYTE_COUNT
COLLECTOR_CASE ALTER STREAM_HASH
COLLECTOR_CASE COUNT ROW_COUNT
COLLECTOR_CASE NO_LF FRAMING
COLLECTOR_CASE RECORD_HASH RECORD_HASH
COLLECTOR_CASE DUP_KEY RECORD_PARSE
COLLECTOR_CASE NONCANONICAL NONCANONICAL
COLLECTOR_CASE BLANK_LINE RECORD_PARSE
COLLECTOR_CASE BAD_UTF8 RECORD_PARSE
NP05_COLLECTOR_REFERENCE_PASS 11
NP05_CONFIG_REFERENCE_PASS default_hash=55b74883e3794e43d8a13a7c127a365e9689224f741e349942221a84388390ec schema_keys=24 explicit_rejections=12
PIT_CASE "PIT-01" []
PIT_CASE "PIT-02" ["100"]
PIT_CASE "PIT-03" ["100"]
PIT_CASE "PIT-04" ["103","104"]
PIT_CASE "PIT-05" []
PIT_CASE "PIT-06" ["100"]
PIT_CASE "PIT-07" ["103"]
PIT_CASE "PIT-08" ["103"]
NP05_PIT_REFERENCE_PASS positive=8 negative=7
NP05_EXTENDED_REFERENCE_PASS
```

Capability tests consume synthetic trusted decisions and perform no actual budget transaction. Collector matches all 11 manifest/byte/framing/parse/canonical/hash known-answer mutations, including invalid UTF-8. Configuration verifies the exact previous default hash and all 24 keys, bounds/negative/identity checks; not a new count claim for all prior 28 reference cases. PIT matches eight expected local/public query outcomes and seven negative fixture checks; rights cases verify deny/unknown policy state, not a production side-effect test. Reference selector is bounded to exact fixture context, not general query engine. Native OS/reference and nine-target original probe evidence are separate. Remaining exact selected schemas/semantic coverage, integrated dependency/advisory/license/SBOM and offline test evidence still need review before D0-A. No gate promoted. 
