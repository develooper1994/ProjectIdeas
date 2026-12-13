"""Design-only SEC-09..12 boundary vectors. No network or payload retention."""
import json
from pathlib import Path
import unittest

CAP = 16 * 1024 * 1024
FIELDS = ("accessionNumber", "filingDate", "reportDate", "acceptanceDateTime",
          "form", "primaryDocument")


def boundary(*, rights=True, endpoint="companyfacts", recent=None, chunks=(),
             retry_after=None, remaining=30):
    # All other preflight checks assumed satisfied. Count simulated dispatches.
    if rights is not True:
        return "RIGHTS_DENIED before HTTP", 0
    if endpoint not in ("companyfacts", "submissions"):
        return "INVALID_ARGUMENT", 0
    if retry_after is not None:
        if retry_after >= remaining:
            return "UNAVAILABLE without retry", 1
        return "recheck policy before retry", 1
    total = 0
    for length in chunks:
        if type(length) is not int or length < 0:
            return "SCHEMA_MISMATCH", 1
        if length > CAP - total:
            return "PARTIAL", 1
        total += length
    if endpoint == "submissions":
        if not isinstance(recent, dict) or any(
                not isinstance(recent.get(field), list) for field in FIELDS):
            return "SCHEMA_MISMATCH", 1
        if len({len(recent[field]) for field in FIELDS}) != 1:
            return "SCHEMA_MISMATCH", 1
    return "continue validation", 1


class SecBoundaries(unittest.TestCase):
    def test_pinned_scenarios(self):
        fixture = Path(__file__).resolve().parents[1] / "sec-edgar-design.json"
        expected = {c["id"]: c["expected"] for c in
                    json.loads(fixture.read_text())["unexecuted"]}
        arrays = {field: ["synthetic"] for field in FIELDS}
        arrays["form"] = []
        tests = {
            "SEC-09": (dict(rights=False), 0),
            "SEC-10": (dict(endpoint="submissions", recent=arrays), 1),
            "SEC-11": (dict(chunks=[CAP - 1, 2]), 1),
            "SEC-12": (dict(retry_after=31), 1),
        }
        for key, (args, attempts) in tests.items():
            with self.subTest(case=key):
                self.assertEqual(boundary(**args), (expected[key], attempts))

    def test_early_stop(self):
        for invalid in (-1, True, 0.5):
            self.assertEqual(boundary(chunks=[invalid, CAP + 1]), ("SCHEMA_MISMATCH", 1))

        def chunks():
            yield CAP
            yield 1
            self.fail("read beyond first excess byte")
        self.assertEqual(boundary(chunks=chunks()), ("PARTIAL", 1))
        self.assertEqual(boundary(chunks=[CAP]), ("continue validation", 1))
        self.assertEqual(boundary(retry_after=30), ("UNAVAILABLE without retry", 1))

    def test_endpoint_and_array_shape(self):
        for invalid in ("false", 1, None):
            self.assertEqual(boundary(rights=invalid), ("RIGHTS_DENIED before HTTP", 0))
        for endpoint in ("frames", "history", "companyconcept"):
            self.assertEqual(boundary(endpoint=endpoint), ("INVALID_ARGUMENT", 0))
        arrays = {field: [] for field in FIELDS}
        self.assertEqual(boundary(endpoint="submissions", recent=arrays),
                         ("continue validation", 1))
        for bad in ({}, dict(arrays, form=""), dict(arrays, form=None)):
            self.assertEqual(boundary(endpoint="submissions", recent=bad),
                             ("SCHEMA_MISMATCH", 1))


if __name__ == "__main__":
    unittest.main()
