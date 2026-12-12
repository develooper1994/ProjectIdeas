# NP05 native canonical JSON and schema verification — actual partial pass

Date: 2026-12-12. Owner-delegated design acceptance is governed by [ADR-REV-002](../planning/16-owner-delegated-design-acceptance.md). This evidence is not full D0-A or application acceptance.

## Failure and correction

[First run 48991550424](https://github.com/develooper1994/ProjectIdeas/actions/runs/48991550424), job 150687045958, failed with Rust E0277: SHA-256 digest array from sha2 0.11.3 does not implement LowerHex. No runtime assertions executed on this first run. Corrected only the digest-to-hex formatting by formatting individual bytes with two lowercase hex digits; probe commit 4c947d58c9f62d03e9162fb1315c454a61abb619. Exact original resolved dependency lock reused, no changed test expectations or schema.

## Successful retry

[Run 48991705131](https://github.com/develooper1994/ProjectIdeas/actions/runs/48991705131), [job 150687554176](https://github.com/develooper1994/ProjectIdeas/actions/runs/48991705131/job/150687554176), SUCCESS. Workflow commit 30b673288cf7df7b2b75a27a038bb91d557451aa. Probe commit 4894270255ef00ae8cc9531ce11d6aa0a9d58263; review baseline ab792c68924f2b90e3f6ff0d992e963d0638b66a. Rust 1.100.1; serde 1.0.230, serde_json 1.0.157, serde_json_canonicalizer 0.4.1, jsonschema 0.65.0, rust_decimal 1.43.0, time 0.3.55, uuid 1.29.0, sha2 0.11.3. Actual locked offline build and network-isolated executable passed. Build wall 23.98s; GNU time max RSS 752696 KiB, not whole-process aggregate benchmark.

- Exact [probe lock](evidence/np05-Cargo.lock), SHA-256 324ea3f9e6f550919ccf45d5dc1253569c9074843cac050a2fbe0083aaf7e8d1; runner verified the original digest before the retry and printed the same digest. Complete runner lock text matches the retained isolated branch bytes; main copy Git blob 9eb6b34a0efd92e2902444f15b9055e1c6a36a5b matches. Lock commit 08a6525df815af5193e46b7620ea027799a022cb.
- Input p1.schema.json c4762655689071ddb0776539cf99b90abf9663cc; provider-parameters.schema.json b2c34659650ff964f0b495b98de5c30436e54901; p1-result-types.json a86b0d91eeda40a6463495313f3eebc2bdbeca43; p1-collector-export.json 99e89ded114c0f33242518fa77c54e560dde8151; provider-parameters.json e7c8275e0199127504330f5b03d319f3a363d92b; p1-pit.json f102ad095be48249cdd6a4bbcda5b0204e88c886. Runner verified exact Git blobs.
- Actual markers:
- `NP05_INPUT_VERIFIED`
- `NP05_JCS_AND_STRICT_JSON_PASS`
- `NP05_DECIMAL_PASS`
- `NP05_TIME_UUID_PASS`
- `NP05_PIT_CONTENT_HASH_PASS`
- `NP05_SCHEMA_CASES_PASS 71`
- `NP05_PARTIAL_PASS`
- All 71 structural fixture cases matched:
```text
SCHEMA_CASE p1-result-types.json "VALID-UnitDefinition" expected=true actual=true
SCHEMA_CASE p1-result-types.json "VALID-Instrument" expected=true actual=true
SCHEMA_CASE p1-result-types.json "VALID-CorporateAction" expected=true actual=true
SCHEMA_CASE p1-result-types.json "VALID-QueryPage" expected=true actual=true
SCHEMA_CASE p1-result-types.json "VALID-IngestReceipt" expected=true actual=true
SCHEMA_CASE p1-result-types.json "NEG-UNIT-SCALE" expected=false actual=false
SCHEMA_CASE p1-result-types.json "NEG-INSTRUMENT-CLASS" expected=false actual=false
SCHEMA_CASE p1-result-types.json "NEG-SPLIT-MISSING" expected=false actual=false
SCHEMA_CASE p1-result-types.json "NEG-SPLIT-CASH" expected=false actual=false
SCHEMA_CASE p1-result-types.json "NEG-CONFIRMED-DATE" expected=false actual=false
SCHEMA_CASE p1-result-types.json "VALID-DIVIDEND" expected=true actual=true
SCHEMA_CASE p1-result-types.json "NEG-DIVIDEND-CURRENCY" expected=false actual=false
SCHEMA_CASE p1-result-types.json "NEG-PAGE-ABSTAIN" expected=false actual=false
SCHEMA_CASE p1-result-types.json "VALID-PAGE-ABSTAIN" expected=true actual=true
SCHEMA_CASE p1-result-types.json "NEG-RECEIPT-MANIFEST" expected=false actual=false
SCHEMA_CASE p1-result-types.json "NEG-QUARANTINE-COUNT" expected=false actual=false
SCHEMA_CASE p1-result-types.json "VALID-QUARANTINE" expected=true actual=true
SCHEMA_CASE p1-result-types.json "NEG-EXTRA-FIELD" expected=false actual=false
SCHEMA_CASE p1-result-types.json "VALID-EMPTY" expected=true actual=true
SCHEMA_CASE p1-result-types.json "NEG-EMPTY-MANIFEST" expected=false actual=false
SCHEMA_CASE p1-result-types.json "NEG-EMPTY-REJECTED" expected=false actual=false
SCHEMA_CASE p1-result-types.json "NEG-EMPTY-NO-DIAGNOSTIC" expected=false actual=false
SCHEMA_CASE p1-result-types.json "NEG-COMMITTED-ZERO" expected=false actual=false
SCHEMA_CASE p1-result-types.json "NEG-COMMITTED-REJECTED" expected=false actual=false
SCHEMA_CASE p1-result-types.json "VALID-PARTIAL-GAP" expected=true actual=true
SCHEMA_CASE p1-result-types.json "NEG-PARTIAL-NO-DIAGNOSTIC" expected=false actual=false
SCHEMA_CASE p1-collector-export.json "OK-DatasetBinding" expected=true actual=true
SCHEMA_CASE p1-collector-export.json "OK-CollectorExportManifest" expected=true actual=true
SCHEMA_CASE p1-collector-export.json "OK-CollectorObservation" expected=true actual=true
SCHEMA_CASE p1-collector-export.json "OK-CollectorInstrument" expected=true actual=true
SCHEMA_CASE p1-collector-export.json "OK-CollectorAction" expected=true actual=true
SCHEMA_CASE p1-collector-export.json "OK-CollectorFiling" expected=true actual=true
SCHEMA_CASE p1-collector-export.json "OK-CollectorRecord" expected=true actual=true
SCHEMA_CASE p1-collector-export.json "OK-record-filing" expected=true actual=true
SCHEMA_CASE p1-collector-export.json "OK-record-action" expected=true actual=true
SCHEMA_CASE p1-collector-export.json "BAD-01" expected=false actual=false
SCHEMA_CASE p1-collector-export.json "BAD-02" expected=false actual=false
SCHEMA_CASE p1-collector-export.json "BAD-03" expected=false actual=false
SCHEMA_CASE p1-collector-export.json "BAD-04" expected=false actual=false
SCHEMA_CASE p1-collector-export.json "BAD-05" expected=false actual=false
SCHEMA_CASE p1-collector-export.json "BAD-06" expected=false actual=false
SCHEMA_CASE p1-collector-export.json "OK-missing" expected=true actual=true
SCHEMA_CASE p1-collector-export.json "BAD-07" expected=false actual=false
SCHEMA_CASE p1-collector-export.json "BAD-08" expected=false actual=false
SCHEMA_CASE p1-collector-export.json "BAD-09" expected=false actual=false
SCHEMA_CASE p1-collector-export.json "BAD-10" expected=false actual=false
SCHEMA_CASE p1-collector-export.json "BAD-11" expected=false actual=false
SCHEMA_CASE p1-collector-export.json "BAD-12" expected=false actual=false
SCHEMA_CASE p1-collector-export.json "BAD-13" expected=false actual=false
SCHEMA_CASE p1-collector-export.json "BAD-14" expected=false actual=false
SCHEMA_CASE p1-collector-export.json "BAD-15" expected=false actual=false
SCHEMA_CASE provider-parameters.json "OK-bls" expected=true actual=true
SCHEMA_CASE provider-parameters.json "OK-sec" expected=true actual=true
SCHEMA_CASE provider-parameters.json "OK-kap" expected=true actual=true
SCHEMA_CASE provider-parameters.json "OK-tefas" expected=true actual=true
SCHEMA_CASE provider-parameters.json "OK-sdmx" expected=true actual=true
SCHEMA_CASE provider-parameters.json "OK-evds" expected=true actual=true
SCHEMA_CASE provider-parameters.json "OK-fixture" expected=true actual=true
SCHEMA_CASE provider-parameters.json "BAD-01" expected=false actual=false
SCHEMA_CASE provider-parameters.json "BAD-02" expected=false actual=false
SCHEMA_CASE provider-parameters.json "BAD-03" expected=false actual=false
SCHEMA_CASE provider-parameters.json "BAD-04" expected=false actual=false
SCHEMA_CASE provider-parameters.json "BAD-05" expected=false actual=false
SCHEMA_CASE provider-parameters.json "BAD-06" expected=false actual=false
SCHEMA_CASE provider-parameters.json "BAD-07" expected=false actual=false
SCHEMA_CASE provider-parameters.json "BAD-08" expected=false actual=false
SCHEMA_CASE provider-parameters.json "BAD-09" expected=false actual=false
SCHEMA_CASE provider-parameters.json "BAD-10" expected=false actual=false
SCHEMA_CASE provider-parameters.json "BAD-11" expected=false actual=false
SCHEMA_CASE provider-parameters.json "BAD-12" expected=false actual=false
SCHEMA_CASE provider-parameters.json "BAD-13" expected=false actual=false
```

The probe tested the RFC8785 example and UTF-16 property ordering, duplicate keys including escaped duplicates, unsafe integers and invalid wire numbers, decimal boundaries and checked arithmetic, UTC micros/date and UUIDv5, local-only Draft 2020-12 registry with formats, unknown schema rejection, and three PIT row SHA-256 content hashes. This does not exercise every P0/P1 schema or semantic fixture, timezone database, full numeric property testing, cryptographic authority or application implementation. NP05 is a partial pass; NP04 logical digest/descriptor acceptance remains. No gate promotion. Remaining NP01/03/06/07/08 and exact technical review must complete.
