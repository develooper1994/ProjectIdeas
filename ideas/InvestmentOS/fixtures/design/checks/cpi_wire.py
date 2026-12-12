"""P1-06a synthetic BLS envelope vectors, fixed 2025 scope. No HTTP or storage."""
import json
import unittest

import cpi_journey as model

SERIES = "CUUR0000SA0"
LIMIT = 16 * 1024 * 1024


def unique(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError("duplicate member")
        obj[key] = value
    return obj


def reject_constant(_):
    raise ValueError("non-JSON number")


def decode(body):
    if not isinstance(body, bytes) or len(body) > LIMIT:
        raise ValueError("size or type")
    doc = json.loads(body.decode("utf-8"), object_pairs_hook=unique,
                     parse_constant=reject_constant)
    if not isinstance(doc, dict) or doc.get("status") != "REQUEST_SUCCEEDED":
        raise ValueError("status")
    if doc.get("message") != []:
        raise ValueError("unclassified provider message")
    results = doc.get("Results")
    groups = results if isinstance(results, list) else [results]
    if len(groups) != 1 or not isinstance(groups[0], dict):
        raise ValueError("expected one group")
    series = groups[0].get("series")
    if not isinstance(series, list) or len(series) != 1:
        raise ValueError("expected one series")
    item = series[0]
    if not isinstance(item, dict) or item.get("seriesID") != SERIES:
        raise ValueError("series mismatch")
    data = item.get("data")
    if not isinstance(data, list) or len(data) > 13:
        raise ValueError("invalid row count")
    rows, markers, seen = {}, {}, set()
    for row in data:
        if not isinstance(row, dict) or row.get("year") != "2025":
            raise ValueError("year mismatch")
        period = row.get("period")
        if period not in (*model.MONTHS, "M13") or period in seen:
            raise ValueError("unexpected or duplicate period")
        seen.add(period)
        if period == "M13":
            continue
        model.parse_value(row.get("value"))
        notes = row.get("footnotes")
        if not isinstance(notes, list):
            raise ValueError("missing footnote array")
        for note in notes:
            if not isinstance(note, dict) or any(
                    not isinstance(v, str) for v in note.values()):
                raise ValueError("invalid footnote")
            for key, value in note.items():
                key.encode("utf-8")
                value.encode("utf-8")
        meaningful = [note for note in notes if note]
        if meaningful:
            # Retain even unknown text, with stable member order, as fixture identity.
            markers[period] = json.dumps(meaningful, sort_keys=True, separators=(",", ":"))
        rows[period] = row["value"]
    return rows, markers


def envelope(months, legacy=False):
    data = [{"year": "2025", "period": key, "value": value, "footnotes": [{}]}
            for key, value in months.items()]
    group = {"series": [{"seriesID": SERIES, "data": data}]}
    return {"status": "REQUEST_SUCCEEDED", "message": [],
            "Results": [group] if legacy else group}


def encode(doc):
    return json.dumps(doc, ensure_ascii=False).encode()


class Wire(unittest.TestCase):
    def setUp(self):
        self.state = model.Journey()
        self.state.setUp()

    def ingest(self, key, body, **kwargs):
        # Decode at the model's dispatch point so a replay cannot consume bytes.
        return self.state.capture(key, None, decoder=lambda: decode(body), **kwargs)

    def test_wire_to_pinned_history(self):
        self.assertEqual(self.ingest("A", encode(envelope(model.FIRST)),
                                     partial=True, lose_ack=True), "unknown")
        self.assertEqual(self.ingest("A", b"must not decode", partial=True),
                         ("partial", 1, 0, ("M02",)))
        self.assertEqual(self.ingest("B", encode(envelope(model.YEAR, True))),
                         ("committed", 2, 12, ()))
        self.assertEqual(self.ingest("C", encode(envelope(model.REVISED))),
                         ("committed", 3, 12, ()))
        self.assertEqual(self.state.attempts, 3)
        self.assertEqual(self.state.january(2, 3), 100)
        self.assertEqual(self.state.january(3, 3), 104)
        self.assertIsNone(self.state.january(3, 3, public=True))
        self.assertNotIn("M13", self.state.views[3])

    def test_duplicate_before_mapping(self):
        for value in ("100", "101"):
            doc = envelope({"M01": "100"})
            data = doc["Results"]["series"][0]["data"]
            data.append(dict(data[0], value=value))
            self.assertEqual(self.ingest(value, encode(doc), partial=True), "invalid")
        raw = encode(envelope(model.YEAR))
        duplicate = raw.replace(b'"100"', b'"0", "value": "100"', 1)
        self.assertEqual(self.ingest("dup", duplicate), "invalid")
        self.assertEqual(self.state.views, [{}])

    def test_wrong_series_year_and_shape(self):
        for i, (field, value) in enumerate([("year", "2024"), ("period", "M00"),
                                             ("footnotes", None), ("value", 100)]):
            doc = envelope(model.YEAR)
            doc["Results"]["series"][0]["data"][-2][field] = value
            self.assertEqual(self.ingest(str(i), encode(doc)), "invalid")
        doc = envelope(model.YEAR)
        doc["Results"]["series"][0]["seriesID"] = "OTHER"
        self.assertEqual(self.ingest("wrong", encode(doc)), "invalid")
        self.assertEqual((self.state.watermark, self.state.receipts), (0, {}))

    def test_empty_and_warning_are_not_proof(self):
        doc = envelope({})
        self.assertEqual(self.ingest("empty", encode(doc)), "unreconciled")
        doc["message"] = ["invalid series"]
        self.assertEqual(self.ingest("warning", encode(doc)), "invalid")
        self.assertEqual(self.state.watermark, 0)

    def test_bad_bytes_and_preflight(self):
        for i, body in enumerate((b'\xff', b'{', b'[]', b'[' * 2000, b' ' * (LIMIT + 1))):
            self.assertEqual(self.ingest(str(i), body), "invalid")
        self.assertEqual(self.ingest("denied", b'bad', permit=False), "denied")
        self.assertEqual(self.state.attempts, 5)
        self.assertEqual(self.state.receipts, {})

    def test_multiple_groups_and_invalid_annotation(self):
        doc = envelope(model.YEAR, True)
        doc["Results"] *= 2
        self.assertEqual(self.ingest("multi", encode(doc)), "invalid")
        doc = envelope(model.YEAR)
        doc["Results"]["series"][0]["data"][0]["footnotes"] = [{"text": chr(0xd800)}]
        self.assertEqual(self.ingest("broken", json.dumps(doc).encode()), "invalid")
        self.assertEqual(self.state.receipts, {})

    def test_footnote_only_revision(self):
        doc = envelope(model.YEAR)
        row = doc["Results"]["series"][0]["data"][0]
        for key, note in [("a", {"code":"P", "text":"preliminary"}),
                          ("b", {"text":"preliminary", "code":"P"}),
                          ("c", {"code":"X", "text":"unclassified"})]:
            row["footnotes"] = [note]
            self.assertEqual(self.ingest(key, encode(doc))[0], "committed")
        self.assertEqual(len(self.state.views[3]["M01"]), 2)


if __name__ == "__main__":
    unittest.main()
