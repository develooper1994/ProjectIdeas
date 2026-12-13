"""Synthetic P1 design oracle. No transport, persistence, authority or wall clock."""
import re
import unittest
from decimal import Decimal

MONTHS = tuple(f"M{i:02}" for i in range(1, 13))
YEAR = dict(zip(MONTHS, map(str, range(100, 112))))
YEAR["M13"] = "999"
FIRST = {m: v for m, v in YEAR.items() if m != "M02"}
REVISED = dict(YEAR, M01="104.00")


def parse_value(raw):
    # This scenario accepts only bounded, ordinary provider decimal strings.
    if not isinstance(raw, str) or len(raw) > 64 or not re.fullmatch(
            r"-?(?:0|[1-9][0-9]*)(?:[.][0-9]+)?", raw):
        raise ValueError
    integer, _, fraction = raw.lstrip("-").partition(".")
    fraction = fraction.rstrip("0")
    if len(fraction) > 18 or len((integer + fraction).lstrip("0")) > 28:
        raise ValueError
    return Decimal(raw) or Decimal(0)


class Journey(unittest.TestCase):
    def setUp(self):
        self.receipts = {}
        self.views = [{}]
        self.attempts = 0
        self.watermark = 0

    def capture(self, key, rows, *, year=2025, permit=True, fence=True,
                partial=False, lose_ack=False, full_scope=True, quota=True,
                publish_permit=True, notes=None, decoder=None):
        # One scope, profile, epoch and calendar. Year represents request digest
        # differences here. Response bytes never participate in request identity.
        if permit is not True or full_scope is not True:
            return "denied"
        if type(year) is not int or type(partial) is not bool or type(lose_ack) is not bool:
            return "invalid"
        if not isinstance(key, str) or not key:
            return "denied"
        identity = (year, partial)
        if key in self.receipts:
            prior, result = self.receipts[key]
            return result if prior == identity else "conflict"
        if year != 2025:
            return "denied"
        if quota is not True:
            return "quota"
        self.attempts += 1
        if publish_permit is not True:
            return "denied"
        if fence is not True:
            return "stale"
        if decoder is not None:
            try:
                rows, notes = decoder()
            except (ValueError, RecursionError):
                return "invalid"
        if not rows:
            return "unreconciled"
        if rows.keys() - set(MONTHS) - {"M13"}:
            return "invalid"
        missing = tuple(m for m in MONTHS if m not in rows)
        if len(missing) == 12 or (missing and not partial):
            return "gap"
        if notes is not None and (not isinstance(notes, dict) or
                                  notes.keys() - rows.keys() or
                                  any(type(code) is not str for code in notes.values())):
            return "invalid"
        view = self.views[-1].copy()
        for month in MONTHS:
            if month in rows:
                try:
                    value = parse_value(rows[month])
                except ValueError:
                    return "invalid"
                note = (notes or {}).get(month)
                history = view.get(month, ())
                if not history or history[-1][1:] != (value, note):
                    view[month] = history + ((len(self.views), value, note),)
        # Abstract indivisible commit. Only full-year proofs in this example.
        self.views.append(view)
        if not missing:
            self.watermark = 12
        result = ("partial" if missing else "committed", len(self.views)-1,
                  self.watermark, missing)
        self.receipts[key] = (identity, result)
        return "unknown" if lose_ack else result

    def january(self, pin, cutoff, *, public=False, permit=True):
        # Ordinal commit times, all public availability bounds unknown.
        if permit is not True:
            raise PermissionError
        if type(public) is not bool or type(cutoff) is not int:
            raise ValueError("invalid knowledge selector")
        if type(pin) is not int or not 1 <= pin < len(self.views):
            raise ValueError("unknown snapshot")
        for accepted, value, _ in reversed(self.views[pin].get("M01", ())):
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

    def test_strict_controls_and_receipt_identity(self):
        for bad in ("false", 1, None, []):
            for flag, status in (("permit","denied"), ("full_scope","denied"),
                                 ("partial","invalid"), ("quota","quota"),
                                 ("publish_permit","denied"), ("fence","stale")):
                self.assertEqual(self.capture("T", YEAR, **{flag: bad}), status)
        self.assertEqual((self.views, self.receipts), ([{}], {}))
        self.capture("T", FIRST, partial=True)
        self.assertEqual(self.capture("T", None, partial=1), "invalid")
        self.assertEqual(self.capture("T", None, partial=True, year=2025.0), "invalid")
        with self.assertRaises(PermissionError):
            self.january(1, 1, permit="false")
        for selector in (dict(public=None), dict(cutoff=True)):
            with self.assertRaises(ValueError):
                self.january(1, **dict({"cutoff": 1}, **selector))

    def test_no_false_coverage(self):
        for index, (rows, outcome) in enumerate([(FIRST,"gap"), ({},"unreconciled"),
                              ({"M13":"999"},"gap"), (dict(YEAR,M14="0"),"invalid")]):
            self.assertEqual(self.capture(f"E{index}", rows), outcome)
        self.assertEqual((self.watermark, self.receipts, self.views), (0, {}, [{}]))

    def test_scope_quota_and_revocation(self):
        self.assertEqual(self.capture("G", YEAR, year=2024), "denied")
        self.assertEqual(self.capture("H", YEAR, full_scope=False), "denied")
        self.assertEqual(self.capture("I", YEAR, quota=False), "quota")
        self.assertEqual(self.attempts, 0)
        self.assertEqual(self.capture("J", YEAR, publish_permit=False), "denied")
        self.assertEqual((self.attempts, self.views, self.receipts, self.watermark),
                         (1, [{}], {}, 0))

    def test_changed_policy_is_not_replay(self):
        self.capture("K", FIRST, partial=True)
        self.assertEqual(self.capture("K", None, partial=False), "conflict")
        self.assertEqual(self.capture("K", None, partial=True, quota=False)[0], "partial")
        self.assertEqual(self.attempts, 1)

    def test_invalid_decimal_cannot_publish(self):
        for i, raw in enumerate(["NaN", "N/A", "Inf", "+1", "01", "1e2", 23,
                                 "9"*29, "0."+"0"*18+"1", "1"*1000]):
            with self.subTest(case=i):
                self.assertEqual(self.capture(str(i), dict(YEAR, M12=raw)), "invalid")
                self.assertEqual((self.views, self.receipts, self.watermark), ([{}], {}, 0))
        self.assertEqual(parse_value("0."+"0"*17+"1"), Decimal("1e-18"))
        self.assertEqual(parse_value("9"*28), 10**28-1)
        self.assertFalse(parse_value("-0.00").is_signed())

    def test_preliminary_to_final(self):
        self.capture("L", YEAR, notes={"M01":"P"})
        self.capture("M", dict(YEAR, M01="100.000"), notes={"M01":"P"})
        self.capture("N", YEAR)
        self.assertEqual(self.views[3]["M01"], ((1, 100, "P"), (3, 100, None)))

    def test_immutable_pin(self):
        self.assertEqual(self.capture("O", YEAR, notes={"M01": ["P"]}), "invalid")
        notes = {"M01": "P"}
        self.capture("P", YEAR, notes=notes)
        notes.clear()
        self.assertEqual(self.views[1]["M01"], ((1, 100, "P"),))
        for pin in (-1, 0, 2, True):
            with self.assertRaises(ValueError):
                self.january(pin, 1)

    def test_replay_fences(self):
        self.capture("F", YEAR)
        self.assertEqual(self.capture("F", None, year=2024), "conflict")
        self.assertEqual(self.capture("F", None, permit=False), "denied")
        self.assertEqual((self.attempts, len(self.views)), (1, 2))


if __name__ == "__main__":
    unittest.main()
