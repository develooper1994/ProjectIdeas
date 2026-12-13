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


def period(row):
    end = date.fromisoformat(row["end"])
    start = date.fromisoformat(row.get("start", row["end"]))
    if start > end:
        raise ValueError("inverted period")
    return tuple(d.isoformat() + "T00:00:00.000000Z"
                 for d in (start, end + timedelta(days=1)))


def assess(rows, submissions, cutoff=None):
    values = defaultdict(set)
    visible = set()
    rejected = 0
    for row in rows:
        if (row["unit"] not in ("USD", "shares", "USD/shares", "pure") or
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
        if cutoff and row.get("available_latest"):
            if datetime.fromisoformat(row["available_latest"]) <= datetime.fromisoformat(cutoff):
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
        self.assertEqual(assess(rows, c["submissions"], "2027-01-01T00:00:00Z"),
                         dict(accepted=4, quarantine=0, conflicts=0, missing_join=1, strict_pit=0))

    def test_filing_route(self):
        schema = json.loads((ROOT / "contracts/v1/provider-parameters.schema.json").read_text())
        defs = schema["$defs"]
        self.assertNotIn("filing_metadata", defs["Fixture"]["properties"]["record_family"]["enum"])
        self.assertIn("submissions", defs["Sec"]["properties"]["endpoint"]["enum"])


if __name__ == "__main__":
    unittest.main()
