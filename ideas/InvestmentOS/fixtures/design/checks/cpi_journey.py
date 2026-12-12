"""Synthetic P1 design oracle. No transport, persistence, authority or wall clock."""
import unittest
from decimal import Decimal

MONTHS = tuple(f"M{i:02}" for i in range(1, 13))
YEAR = dict(zip(MONTHS, map(str, range(100, 112))))
YEAR["M13"] = "999"
FIRST = {m: v for m, v in YEAR.items() if m != "M02"}
REVISED = dict(YEAR, M01="104.00")


class Journey(unittest.TestCase):
    def setUp(self):
        self.receipts = {}
        self.views = [{}]
        self.attempts = 0
        self.watermark = 0

    def capture(self, key, rows, *, year=2025, permit=True, fence=True,
                partial=False, lose_ack=False):
        # One scope, profile, epoch and calendar. Year represents request digest
        # differences here. Response bytes never participate in request identity.
        if not permit:
            return "denied"
        if key in self.receipts:
            prior, result = self.receipts[key]
            return result if prior == year else "conflict"
        self.attempts += 1
        if not fence:
            return "stale"
        if not rows:
            return "unreconciled"
        if rows.keys() - set(MONTHS) - {"M13"}:
            return "invalid"
        missing = tuple(m for m in MONTHS if m not in rows)
        if len(missing) == 12 or (missing and not partial):
            return "gap"
        view = self.views[-1].copy()
        for month in MONTHS:
            if month in rows:
                value = Decimal(rows[month])
                history = view.get(month, ())
                if not history or history[-1][1] != value:
                    view[month] = history + ((len(self.views), value),)
        # Abstract indivisible commit. Only full-year proofs in this example.
        self.views.append(view)
        if not missing:
            self.watermark = 12
        result = ("partial" if missing else "committed", len(self.views)-1,
                  self.watermark, missing)
        self.receipts[key] = (year, result)
        return "unknown" if lose_ack else result

    def january(self, pin, cutoff, *, public=False, permit=True):
        # Ordinal commit times, all public availability bounds unknown.
        if not permit:
            raise PermissionError
        for accepted, value in reversed(self.views[pin].get("M01", ())):
            if accepted <= cutoff and not public:
                return value
        return None

    def test_gap_replay_repair_revision(self):
        first = ("partial", 1, 0, ("M02",))
        self.assertEqual(self.capture("A", FIRST, partial=True, lose_ack=True), "unknown")
        self.assertEqual(self.capture("A", None, partial=True), first)
        self.assertEqual(self.attempts, 1)
        self.assertEqual(set(self.views[1]), set(MONTHS) - {"M02"})
        self.assertEqual(self.capture("B", YEAR, partial=True), ("committed", 2, 12, ()))
        self.assertEqual(self.capture("C", REVISED, partial=True), ("committed", 3, 12, ()))
        self.assertEqual(self.capture("A", None, partial=True), first)
        self.assertEqual(self.watermark, 12)
        self.assertEqual(self.january(2, 3), 100)
        self.assertEqual(self.january(3, 2), 100)
        self.assertEqual(self.january(3, 3), 104)
        self.assertIsNone(self.january(3, 3, public=True))
        with self.assertRaises(PermissionError):
            self.january(2, 3, permit=False)
        self.assertEqual(sum(map(len, self.views[3].values())), 13)
        self.assertEqual((self.attempts, len(self.receipts), len(self.views)-1), (3,3,3))

    def test_denied_and_stale(self):
        self.assertEqual(self.capture("D", YEAR, permit=False), "denied")
        self.assertEqual(self.attempts, 0)
        self.assertEqual(self.capture("D", YEAR, fence=False), "stale")
        self.assertEqual((self.attempts, self.receipts, self.views), (1, {}, [{}]))

    def test_no_false_coverage(self):
        for rows, outcome in [(FIRST,"gap"), ({},"unreconciled"),
                              ({"M13":"999"},"gap"), (dict(YEAR,M14="0"),"invalid")]:
            self.assertEqual(self.capture("E", rows), outcome)
        self.assertEqual((self.watermark, self.receipts, self.views), (0, {}, [{}]))

    def test_replay_fences(self):
        self.capture("F", YEAR)
        self.assertEqual(self.capture("F", None, year=2024), "conflict")
        self.assertEqual(self.capture("F", None, permit=False), "denied")
        self.assertEqual((self.attempts, len(self.views)), (1, 2))


if __name__ == "__main__":
    unittest.main()
