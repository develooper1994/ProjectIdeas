# D-COL-08 · Collection readiness review

2026-12-13 · Data · review of `work` at ea7801f. Owner asked whether the data collection layer is fully ready. Author-side critical review, not owner-delegated gate acceptance under ADR-REV-002 and not independent review. No source activation, card, release or gate change.

## Verdict

The bounded offline collection v1 design is internally consistent at the author level. It is not "fully ready" in any implementation or scope sense.

| Claim | Status | Evidence |
|---|---|---|
| Collection regressions pass | Verified | Python 3.13.18, SQLite 3.45.1: `unittest discover -s fixtures/design/checks -p '*.py'` 36/36; `quality_reference.py` 64/64 both orders; `collection_boundary.py` 7/7; every `specifications/sql` and `specifications/checks` script exits 0 (wire check after COL-R13). |
| Manifest pins resolve | Verified | 86 distinct `path`/`git_blob` pins in the brief manifest all equal `git hash-object` of this tree. |
| Implementation readiness | Not ready | P0/P1 register: 40 PLANNED, 2 BLOCKED, 1 PARKED. All 29 manifest leaves have empty native lock, expected native output and review references. D0-A, D-REV-P0 and D-REV-P1 BLOCKED. No application code exists. |
| Live rights for BLS and SEC | Unverified | Terms refresh failed in the D-COL-06 environment (proxy 403). The same hosts were refused in this review environment. No live operation may be inferred. |
| Owner phase-1 scope | Not covered | COL-R9. |

## Findings

| ID | Severity | Finding | Disposition |
|---|---|---|---|
| COL-R9 | High · traceability and scope | [Core](../Core.md) stage 0 requires collectors running from the start with at least three sources flowing regularly; stage 1 requires US equities/ETF, Treasury curve, at least one commodity, major FX, major crypto and an option-chain snapshot archive. [Baseline](../planning/00-baseline.md) B11 preserves "US-first multi-asset" and "early options/vintage archive where lawful". No card, release target or requirement row maps B11 or those exit criteria ([traceability](../planning/05-development-traceability.md) R01–R15; register). The v1 provider union in [13](../specifications/13-P1-provider-request-contract.md) is bls_v1, sec_edgar_v1, kap/tefas snapshots, sdmx_2_1_v1 (ECB/BIS), evds_v1 and fixture_v1: no US market price source of any asset class, while [research 13](13-cross-asset-and-economic-source-priorities.md) ranks market_prices_actions critical. Türkiye and euro-area kinds precede US market data, contrary to Core's ordering (fund platforms last). P0-05 early archive is PARKED, so option-chain history that is not captured cannot be recovered later. | OWNER DECISION. Either record an explicit deferral of stage-1 multi-asset collection with a named release and amend the Core exit criteria, or add a bounded P1 market-price acquisition scope with exact free lawful bindings chosen from the existing catalog and an explicit option-chain archive decision. Nothing added silently here. |
| COL-R10 | Medium · claim scope | "Bounded offline collection v1 complete" (D-COL-05/06/07) means the author design pass for two providers, one BLS series and one SEC CIK, with synthetic inputs. It does not mean the data collection layer is ready. | State the scope beside every completion claim. Readiness stays with the planning rules and gates above. |
| COL-R11 | Medium · unverified operational risk | SEC companyfacts is capped at 16 MiB (H08). Under SEC-11 an oversized response yields a gap, and companyconcept is disabled in v1. If large filers exceed the cap, v1 cannot collect them at all. Real response sizes were not measured (data.sec.gov refused from this environment). | Before activating sec_edgar_v1, measure companyfacts sizes for the intended CIK set and either confirm the cap or design the companyconcept path. Hypothesis, not established fact. |
| COL-R12 | Medium · PIT hypothesis | [SEC profile](05-sec-edgar-profile.md) converts explicit-offset timestamps to UTC. Submissions `acceptanceDateTime` values carry a `Z` suffix. Practitioners report that these values may be Eastern time despite the suffix; this review could not confirm it from a primary SEC source. Acceptance is event metadata, not availability proof, so strict PIT is not affected, but stored acceptance times could be shifted by 4–5 hours. | Before activation, verify the rule empirically: the filingDate rollover at 17:30 ET must be consistent with the parsed acceptance time on real samples. Until verified, treat the offset as ambiguous and keep acceptance unknown, per the existing ambiguous-offset rule. |
| COL-R13 | Low · reproducibility | `specifications/checks/wire_schema_reference.py` needs the optional jsonschema format validators. With plain jsonschema 4.26.0 it stopped with a bare `AssertionError: date-time`; the prerequisite is undocumented. | Fixed: the check now exits with the missing formats and `pip install "jsonschema[format-nongpl]"`. Regression: plain venv exits 1 with the message; with rfc3339-validator and rfc3986-validator it passes. Earlier tested blob 7f86e6952c056dd543d5943feb686e32cbbaf03c remains historical evidence. |

## Coverage of failure handling in v1 design

Rate limits: per-provider rolling limits and shared quotas specified and tested in a serial model; cross-process atomicity explicitly not established. Source drift: bounded repair in [25](../specifications/25-P1-quality-and-source-repair.md), not exercised against a real drift. Licensing/ToS: documentary only, live rights unverified. Validation: strong synthetic coverage (duplicate keys, lossless decimals, resealed authority, truncation). Storage: SQLite/Parquet pilots partial; D0-A open.
