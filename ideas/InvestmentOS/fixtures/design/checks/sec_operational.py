"""D-COL-09 design vectors for COL-R14 and COL-R15. Synthetic, no HTTP or system clock.

COL-R15: the submissions acceptanceDateTime suffix is not trusted until verified.
COL-R14: a CIK whose companyfacts response exceeded the cap is not re-dispatched
under the same binding generation and cap.
"""
from datetime import date, datetime, time, timedelta
import re
import unittest
from zoneinfo import ZoneInfo

ET = ZoneInfo("America/New_York")
UTC = ZoneInfo("UTC")
# Assumption to confirm in the EDGAR Filer Manual before activation: periodic reports
# accepted after 17:30 ET receive the next business day as filingDate. Section 16
# forms follow a different cutoff and are excluded from the evidence.
CUTOFF = time(17, 30)
FORMS = {"10-K", "10-K/A", "10-Q", "10-Q/A"}
MIN_SAMPLES = 20


def next_business_day(d):
    d += timedelta(days=1)
    while d.weekday() >= 5:
        d += timedelta(days=1)
    return d


def expected_filing_date(local):
    # Weekend or after-cutoff acceptances roll forward. Holidays are excluded by the
    # sample filter below, not modelled.
    d = local.date()
    if d.weekday() >= 5 or local.time() > CUTOFF:
        return next_business_day(d)
    return d


def interpretations(raw):
    """Return the ET wall clock under each reading of a value ending in Z."""
    if not isinstance(raw, str) or not re.fullmatch(
            r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}\.000Z", raw):
        return None
    try:
        naive = datetime.fromisoformat(raw[:-5])
        if naive.year in (1, 9999):
            return None
        readings = {"UTC": naive.replace(tzinfo=UTC).astimezone(ET)}
        eastern = naive.replace(tzinfo=ET)
        # An overlap or a gap does not give one unambiguous Eastern instant.
        if eastern.utcoffset() == eastern.replace(fold=1).utcoffset():
            readings["ET"] = eastern
        return readings
    except (ValueError, OverflowError):
        return None


def acceptance_zone(samples, holidays=frozenset()):
    """Verdict over (form, acceptanceDateTime, filingDate) samples: UTC, ET or UNVERIFIED.

    Only samples on which the two readings predict different filing dates count.
    Any contradiction or fewer than MIN_SAMPLES discriminating samples is UNVERIFIED.
    """
    votes = {"UTC": 0, "ET": 0}
    seen = set()
    for form, raw, filed in samples:
        if not isinstance(form, str):
            return "UNVERIFIED"
        if form not in FORMS:
            continue
        readings = interpretations(raw)
        if not readings or "ET" not in readings:
            return "UNVERIFIED"
        if not isinstance(filed, str) or not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", filed):
            return "UNVERIFIED"
        try:
            filed = date.fromisoformat(filed)
        except (TypeError, ValueError):
            return "UNVERIFIED"
        local = {readings[k].date() for k in readings}
        if filed in holidays or any(d in holidays or next_business_day(d) in holidays
                                    for d in local):
            continue
        predicted = {k: expected_filing_date(v) for k, v in readings.items()}
        if filed not in predicted.values():
            return "UNVERIFIED"
        if predicted["UTC"] == predicted["ET"] or raw in seen:
            continue
        match = [k for k, d in predicted.items() if d == filed]
        if len(match) != 1:
            return "UNVERIFIED"
        seen.add(raw)
        votes[match[0]] += 1
    if votes["UTC"] and votes["ET"]:
        return "UNVERIFIED"
    winner = max(votes, key=votes.get)
    return winner if votes[winner] >= MIN_SAMPLES else "UNVERIFIED"


def stored_acceptance(raw, verdict):
    """Event metadata only. Never an availability bound."""
    readings = interpretations(raw)
    if readings is None or verdict not in readings:
        return {"original": raw, "utc": None, "zone_status": "unverified"}
    utc = readings[verdict].astimezone(UTC)
    return {"original": raw, "utc": utc.strftime("%Y-%m-%dT%H:%M:%S.000000Z"),
            "zone_status": "verified_" + verdict.lower()}


class OversizeGuard:
    """SourceOps operational health for COL-R14. Not canonical data."""

    def __init__(self):
        self.oversized = set()

    def preflight(self, cik, generation, cap):
        if (cik, generation, cap) in self.oversized:
            return "GAP_SIZE_CAP", 0
        return "DISPATCH", 1

    def record(self, cik, generation, cap, outcome):
        if outcome == "PARTIAL":
            self.oversized.add((cik, generation, cap))


# Weekdays 2025-10-01..2025-11-25 across the DST change, federal holidays excluded.
HOLIDAYS = frozenset({date(2025, 10, 13), date(2025, 11, 11), date(2025, 11, 27)})
DAYS = [d for d in (date(2025, 10, 1) + timedelta(days=i) for i in range(56))
        if d.weekday() < 5 and d not in HOLIDAYS
        and next_business_day(d) not in HOLIDAYS][:24]


def periodic(day, hh, mm, filed):
    return ("10-Q", f"{day}T{hh:02}:{mm:02}:00.000Z", filed)


class AcceptanceZone(unittest.TestCase):
    holidays = HOLIDAYS
    days = DAYS
    def stamp(self, d, hh, filed):
        return periodic(d.isoformat(), hh, 0, filed.isoformat())

    def test_et_reading(self):
        # 18:00 read as ET is after the cutoff: next business day.
        s = [self.stamp(d, 18, next_business_day(d)) for d in self.days[:20]]
        self.assertEqual(acceptance_zone(s, self.holidays), "ET")

    def test_utc_reading(self):
        # 18:00 UTC is 13:00 ET: same day.
        s = [self.stamp(d, 18, d) for d in self.days[:20]]
        self.assertEqual(acceptance_zone(s, self.holidays), "UTC")

    def test_insufficient_or_contradictory(self):
        s = [self.stamp(d, 18, next_business_day(d)) for d in self.days[:19]]
        self.assertEqual(acceptance_zone(s, self.holidays), "UNVERIFIED")
        mixed = s + [self.stamp(self.days[19], 18, self.days[19])]
        self.assertEqual(acceptance_zone(mixed, self.holidays), "UNVERIFIED")
        # A filing date matching neither reading is a contradiction.
        odd = [self.stamp(self.days[0], 18, self.days[0] + timedelta(days=7))]
        self.assertEqual(acceptance_zone(odd, self.holidays), "UNVERIFIED")

    def test_nondiscriminating_and_excluded(self):
        # 10:00 is before the cutoff under both readings: no evidence.
        s = [self.stamp(d, 10, d) for d in self.days[:20]]
        self.assertEqual(acceptance_zone(s, self.holidays), "UNVERIFIED")
        sec16 = [("4", r, f) for _, r, f in
                 (self.stamp(d, 18, d) for d in self.days[:20])]
        self.assertEqual(acceptance_zone(sec16, self.holidays), "UNVERIFIED")
        near_holiday = [self.stamp(date(2025, 11, 26), 18, date(2025, 11, 28))] * 25
        self.assertEqual(acceptance_zone(near_holiday, self.holidays), "UNVERIFIED")

    def test_malformed_never_verifies(self):
        for raw in ("2025-11-04T18:00:00Z", "2025-11-04T18:00:00.000+00:00", None, 5):
            self.assertEqual(acceptance_zone([("10-Q", raw, "2025-11-04")]), "UNVERIFIED")
        self.assertEqual(acceptance_zone([("10-Q", "2025-11-04T18:00:00.000Z", "bad")]),
                         "UNVERIFIED")

    def test_repetition_is_not_evidence(self):
        samples = [self.stamp(d, 18, d) for d in self.days[:20]]
        self.assertEqual(acceptance_zone(samples[:1] * 20, self.holidays), "UNVERIFIED")
        bad = self.stamp(self.days[0], 10, self.days[0] + timedelta(days=7))
        self.assertEqual(acceptance_zone(samples + [bad], self.holidays), "UNVERIFIED")

    def test_invalid_calendar_gap_and_overlap(self):
        for raw in ("2025-02-30T18:00:00.000Z", "2025-03-09T02:30:00.000Z",
                    "2025-11-02T01:30:00.000Z", "2025-11-04 18:00:00.000Z"):
            self.assertIsNone(stored_acceptance(raw, "ET")["utc"])
            self.assertEqual(acceptance_zone([("10-Q", raw, "2025-11-04")]), "UNVERIFIED")
        self.assertEqual(stored_acceptance("2025-11-02T01:30:00.000Z", "UTC")["utc"],
                         "2025-11-02T01:30:00.000000Z")

    def test_storage(self):
        raw = "2025-11-04T18:00:00.000Z"
        self.assertEqual(stored_acceptance(raw, "UNVERIFIED"),
                         {"original": raw, "utc": None, "zone_status": "unverified"})
        self.assertEqual(stored_acceptance(raw, "ET")["utc"], "2025-11-04T23:00:00.000000Z")
        self.assertEqual(stored_acceptance(raw, "UTC")["utc"], "2025-11-04T18:00:00.000000Z")
        # Daylight time: 18:00 ET in July is 22:00 UTC.
        self.assertEqual(stored_acceptance("2025-07-08T18:00:00.000Z", "ET")["utc"],
                         "2025-07-08T22:00:00.000000Z")


class Oversize(unittest.TestCase):
    def test_no_quota_burn_loop(self):
        g = OversizeGuard()
        cap = 16 * 1024 * 1024
        self.assertEqual(g.preflight("0000000001", 1, cap), ("DISPATCH", 1))
        g.record("0000000001", 1, cap, "PARTIAL")
        self.assertEqual(g.preflight("0000000001", 1, cap), ("GAP_SIZE_CAP", 0))
        # Other CIKs, a new binding generation or a reviewed cap change dispatch again.
        self.assertEqual(g.preflight("0000000002", 1, cap), ("DISPATCH", 1))
        self.assertEqual(g.preflight("0000000001", 2, cap), ("DISPATCH", 1))
        self.assertEqual(g.preflight("0000000001", 1, 2 * cap), ("DISPATCH", 1))

    def test_other_outcomes_not_remembered(self):
        g = OversizeGuard()
        for outcome in ("UNAVAILABLE without retry", "SCHEMA_MISMATCH", "continue validation"):
            g.record("0000000001", 1, 1, outcome)
        self.assertEqual(g.preflight("0000000001", 1, 1), ("DISPATCH", 1))


if __name__ == "__main__":
    unittest.main()
