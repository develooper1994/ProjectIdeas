"""COL-001 review model. One synthetic record, fixed registry and ASCII JSON only."""
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import sys
import unittest

from cpi_wire import unique, reject_constant, decode, encode, envelope
from cpi_attempts import timeline
import cpi_journey as model

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "specifications/checks"))
from quality_reference import BASE, grade, row

FIXTURE = json.loads((ROOT / "fixtures/design/collector-integrity.json").read_text())
MANIFEST = FIXTURE["manifest"]
BODY = FIXTURE["records_jsonl"].encode()
ORIGINAL = json.loads(BODY)
BINDING = ("source_id", "root_origin_id", "source_version", "dataset_key", "adapter_id",
           "adapter_version", "profile_hash", "scope", "rights_id", "format")


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()


def digest(data):
    return sha256(data).hexdigest()


def seal(obj):
    return digest(canonical({k:v for k,v in obj.items() if k != "content_hash"}))


def rebound(body, **patch):
    m = dict(MANIFEST, records_hash=digest(body), byte_count=len(body))
    m.update(patch)
    m["content_hash"] = seal(m)
    return m


def depth_ok(line):
    # Bound this single-record test before deserialization, ignoring quoted brackets.
    depth = 0
    quoted = escaped = False
    for byte in line:
        if escaped:
            escaped = False
        elif quoted and byte == 92:
            escaped = True
        elif byte == 34:
            quoted = not quoted
        elif not quoted:
            depth += int(byte in b"[{") - int(byte in b"]}")
            if not 0 <= depth <= 32:
                return False
    return depth == 0 and not quoted


def intake(m, data, *, grant=True, fence=True):
    if grant is not True or any(canonical(m.get(k)) != canonical(MANIFEST[k]) for k in BINDING):
        return "DENIED"
    if seal(m) != m.get("content_hash"):
        return "MANIFEST_HASH"
    # This byte oracle permits only the pinned synthetic manifest and byte mutations.
    # Compare canonical bytes to distinguish JSON booleans from integer counters.
    mutable = {"byte_count", "record_count", "content_hash", "records_hash"}
    if m.keys() != MANIFEST.keys() or any(
            canonical(m[k]) != canonical(MANIFEST[k]) for k in MANIFEST.keys() - mutable):
        return "MANIFEST_SHAPE"
    if any(type(m[k]) is not int or m[k] < 0 for k in ("byte_count", "record_count")):
        return "MANIFEST_SHAPE"
    if len(data) != m["byte_count"]:
        return "BYTE_COUNT"
    if digest(data) != m["records_hash"]:
        return "STREAM_HASH"
    if not data.endswith(b"\n"):
        return "FRAMING"
    lines = data[:-1].split(b"\n")
    if len(lines) != m["record_count"]:
        return "ROW_COUNT"
    for line in lines:
        if not depth_ok(line):
            return "RECORD_PARSE"
        try:
            r = json.loads(line.decode(), object_pairs_hook=unique, parse_constant=reject_constant,
                           parse_float=reject_constant)
        except (ValueError, RecursionError):
            return "RECORD_PARSE"
        if not isinstance(r, dict) or r.keys() != ORIGINAL.keys():
            return "SHAPE"
        if canonical(r) != line:
            return "NONCANONICAL"
        if seal(r) != r["content_hash"]:
            return "RECORD_HASH"
        # The synthetic allowlist includes exactly one record with unknown availability.
        if canonical(r) != canonical(ORIGINAL):
            return "UNREVIEWED"
    if len(lines) != 1:
        return "UNREVIEWED"
    return "OK" if fence is True else "DENIED"


class ImportReview(unittest.TestCase):
    def test_pinned_bytes(self):
        modified = BODY.replace(b'"100"', b'"101"')
        cases = {"OK":(MANIFEST, BODY), "MANIFEST":(dict(MANIFEST, record_count=2), BODY),
                 "TRUNCATE":(MANIFEST, BODY[:-1]), "ALTER":(MANIFEST, modified),
                 "COUNT":(rebound(BODY, record_count=2), BODY)}
        for key, raw in {"NO_LF":BODY[:-1], "RECORD_HASH":modified,
                         "DUP_KEY":b'{"record_key":"duplicate",'+BODY[1:],
                         "NONCANONICAL":BODY.replace(b":", b": ", 1),
                         "BLANK_LINE":BODY+b"\n", "BAD_UTF8":BODY.replace(b"row-1", b"\xffow-1")}.items():
            cases[key] = rebound(raw, record_count=2 if key=="BLANK_LINE" else 1), raw
        self.assertEqual({k:intake(*v) for k,v in cases.items()},
                         {c["id"]:c["expected"] for c in FIXTURE["expected_cases"]})

    def test_depth_boundary(self):
        self.assertTrue(depth_ok(b"[" * 32 + b"]" * 32))
        self.assertFalse(depth_ok(b"[" * 33 + b"]" * 33))
        self.assertTrue(depth_ok(canonical({"value": '"[' * 40})))

    def test_unrepresentable_record(self):
        for invalid in (b"1e999", b"NaN", b"[" * 2000 + b"]" * 2000):
            raw = BODY.replace(b'"100"', invalid)
            self.assertEqual(intake(rebound(raw), raw), "RECORD_PARSE")

    def test_resealed_manifest(self):
        for patch in ({"accepted_at":"forged"}, {"grade":"V2"}, {"record_count":True},
                      {"record_count":1.0}, {"byte_count":float(len(BODY))},
                      {"captured_at":"1900-01-01T00:00:00.000000Z"}, {"coverage":"forged"}):
            with self.subTest(patch=patch):
                self.assertEqual(intake(rebound(BODY, **patch), BODY), "MANIFEST_SHAPE")

    def test_resealed_untrusted_data(self):
        for key in BINDING:
            self.assertEqual(intake(rebound(BODY, **{key:None}), BODY), "DENIED")
        for field in ("accepted_at", "grade", "received_at"):
            r = dict(ORIGINAL, **{field:"forged"})
            r["content_hash"] = seal(r)
            raw = canonical(r) + b"\n"
            self.assertEqual(intake(rebound(raw), raw), "SHAPE")
        self.assertEqual(intake(MANIFEST, BODY, grant=False), "DENIED")
        self.assertEqual(intake(MANIFEST, BODY, fence=False), "DENIED")

    def test_retry_commit_replay_and_quality(self):
        state = model.Journey()
        state.setUp()
        attempts = []

        def fake_dispatch():
            outcome, times = timeline([(429, 100, 2000), (200, 50, 0)])
            attempts.extend(times)
            self.assertEqual(outcome, "decode")
            return decode(encode(envelope(model.YEAR)))

        self.assertEqual(state.capture("A", None, decoder=fake_dispatch, lose_ack=True), "unknown")
        self.assertEqual(state.capture("A", None, decoder=fake_dispatch), ("committed", 1, 12, ()))
        self.assertEqual(state.capture("A", None, permit=False, decoder=fake_dispatch), "denied")
        self.assertEqual(attempts, [0, 2100])
        self.assertEqual(len(state.receipts), 1)
        value = state.january(1, 1)
        self.assertEqual(value, 100)
        context = dict(deepcopy(BASE), rows=[row("cpi", str(value), "bls", 1)])
        self.assertEqual(grade(dict(context, fresh=False)), ("V0", None))
        known = state.january(1, 1, public=True) is not None
        self.assertEqual(grade(dict(context, pit=known)), ("ABSTAIN", None))
        self.assertEqual(state.january(1, 1), 100)

    def test_untyped_controls_deny(self):
        for invalid in ("false", 1, None):
            self.assertEqual(intake(MANIFEST, BODY, grant=invalid), "DENIED")
            self.assertEqual(intake(MANIFEST, BODY, fence=invalid), "DENIED")

    def test_grade_after_commit(self):
        self.assertEqual(intake(MANIFEST, BODY), "OK")
        pin = digest(BODY)
        # Publication permits assessment, never a claim of freshness or public knowledge.
        context = dict(deepcopy(BASE), rows=[row("source", ORIGINAL["payload"]["decimal_value"],
                                                MANIFEST["root_origin_id"], 1)])
        self.assertEqual(grade(dict(context, pit=False)), ("ABSTAIN", None))
        self.assertEqual(grade(dict(context, fresh=False)), ("V0", None))
        self.assertEqual(grade(dict(context, authorized=False)), ("DENIED", None))
        self.assertEqual(pin, MANIFEST["records_hash"])


if __name__ == "__main__":
    unittest.main()
