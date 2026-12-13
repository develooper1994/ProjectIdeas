"""P1-06b design vectors. Synthetic single CIK/concept, no HTTP or system clock."""
from collections import defaultdict
from datetime import date, datetime, timedelta
import json
from pathlib import Path
import re
import unittest

from cpi_journey import parse_value

ROOT = Path(__file__).resolve().parents[3]
FIXTURE = json.loads((ROOT / "fixtures/design/sec-edgar-design.json").read_text())


def bound(value):
    # Reject excess precision before Python can truncate it to microseconds.
    if isinstance(value, str) and re.fullmatch(
            r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}\.[0-9]{6}Z", value):
        try:
            return datetime.fromisoformat(value)
        except ValueError:
            pass
    return None


def civil(value):
    if not isinstance(value, str) or not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value):
        raise ValueError("invalid civil date")
    return date.fromisoformat(value)


def period(row):
    end = civil(row["end"])
    start = civil(row.get("start", row["end"]))
    if start > end:
        raise ValueError("inverted period")
    return tuple(d.isoformat() + "T00:00:00.000000Z"
                 for d in (start, end + timedelta(days=1)))


def assess(rows, submissions, cutoff=None):
    values = defaultdict(set)
    limit = bound(cutoff)
    visible = set()
    rejected = 0
    for row in rows:
        if (not isinstance(row, dict) or not {"unit", "accn", "val", "end"} <= row.keys() or
                not isinstance(row["accn"], str) or
                row["unit"] not in ("USD", "shares", "USD/shares", "pure") or
                not re.fullmatch(r"[0-9]{10}-[0-9]{2}-[0-9]{6}", row["accn"])):
            rejected += 1
            continue
        try:
            key = (row["accn"], row["unit"], "start" in row, period(row))
            value = parse_value(row["val"])
        except (ValueError, OverflowError):
            rejected += 1
            continue
        values[key].add(value)
        # Only the fixture's independently evidenced UTC bound qualifies.
        latest = bound(row.get("available_latest"))
        if limit is not None and latest is not None and latest <= limit:
            visible.add((key, value))
    return dict(accepted=sum(map(len, values.values())), quarantine=rejected,
                conflicts=sum(len(v) > 1 for v in values.values()),
                missing_join=sum(len(v) for k,v in values.items() if k[0] not in submissions),
                strict_pit=len(visible))


class Facts(unittest.TestCase):
    def test_fact_vectors(self):
        self.assertEqual([c["id"] for c in FIXTURE["cases"]],
                         [f"SEC-{i:02}" for i in range(1, 9)])
        for c in FIXTURE["cases"]:
            with self.subTest(case=c["id"]):
                for rows in (c["rows"], list(reversed(c["rows"]))):
                    self.assertEqual(assess(rows, c["submissions"], c.get("cutoff")), c["expected"])

    def test_invalid_bounds_never_grant_visibility(self):
        case = FIXTURE["cases"][-1]
        row = case["rows"][0]
        valid = row["available_latest"]
        self.assertEqual(assess([row], {}, valid)["strict_pit"], 1)
        for bad in (valid[:-1] + "9Z", valid[:10], valid[:-1], valid.replace("Z", "+00:00"),
                    "2026-02-30T00:00:00.000000Z", "bad", 1, None):
            with self.subTest(bound=bad):
                self.assertEqual(assess([dict(row, available_latest=bad)], {}, valid)["strict_pit"], 0)
                self.assertEqual(assess([row], {}, bad)["strict_pit"], 0)

    def test_malformed_fact_preserves_valid_neighbor(self):
        row = FIXTURE["cases"][0]["rows"][0]
        bad = [{k:v for k,v in row.items() if k != field}
               for field in ("unit", "accn", "val", "end")]
        bad.extend([None, [], dict(row, accn=123), dict(row, accn=None)])
        for rows in (bad + [row], [row] + bad):
            result = assess(rows, {})
            self.assertEqual((result["accepted"], result["quarantine"]), (1, len(bad)))

    def test_invalid_period(self):
        row = FIXTURE["cases"][0]["rows"][0]
        for bad in ("20251231", "2025-W52-3", "2025-02-29", "9999-12-31", None):
            self.assertEqual(assess([dict(row, end=bad)], {})["quarantine"], 1)

    def test_calendar(self):
        for c in FIXTURE["periods"]:
            self.assertEqual(period(c), (c["expected_from"], c["expected_to"]))
        with self.assertRaises(ValueError):
            period({"start":"2026-01-01", "end":"2025-12-31"})

    def test_amendment_and_context(self):
        c = FIXTURE["cases"][0]
        row = c["rows"][0]
        amendment = dict(row, form="10-K/A", accn="0000000001-26-000002", val="101")
        instant = {k:v for k,v in row.items() if k != "start"}
        rows = [row, dict(row, val="100.000"), amendment, instant, dict(row, unit="shares")]
        self.assertEqual(assess(rows, c["submissions"], "2027-01-01T00:00:00.000000Z"),
                         dict(accepted=4, quarantine=0, conflicts=0, missing_join=1, strict_pit=0))

    def test_filing_route(self):
        schema = json.loads((ROOT / "contracts/v1/provider-parameters.schema.json").read_text())
        defs = schema["$defs"]
        self.assertNotIn("filing_metadata", defs["Fixture"]["properties"]["record_family"]["enum"])
        self.assertIn("submissions", defs["Sec"]["properties"]["endpoint"]["enum"])


if __name__ == "__main__":
    unittest.main()
