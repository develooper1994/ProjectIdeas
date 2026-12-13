"""Design vector only. Frozen bytes stand for an immutable handle, no actual file parsing."""
from hashlib import sha256
from unittest.mock import Mock

def admit(record, data, *, authorized, authenticated, generation, reader):
    if authorized is not True or authenticated is not True:
        return "DENIED"
    if type(data) is not bytes or type(generation) is not int or generation != record["generation"]:
        return "UNAVAILABLE"
    if record["writer"] != "local-v1" or len(data) != record["length"]:
        return "UNAVAILABLE"
    if sha256(data).hexdigest() != record["sha256"]:
        return "UNAVAILABLE"
    return reader(data)


if __name__ == "__main__":
    data = b"synthetic"
    record = dict(writer="local-v1", generation=1, length=len(data), sha256=sha256(data).hexdigest())
    reader = Mock(return_value="OK")
    base = dict(record=record, data=data, authorized=True, authenticated=True, generation=1, reader=reader)
    for change in (dict(authorized=False), dict(authorized="true"), dict(authenticated=False),
                   dict(record=dict(record, writer="import")), dict(generation=2),
                   dict(generation=True), dict(data=bytearray(data)), dict(data=data[:-1]),
                   dict(data=b"Synthetic"), dict(data=b"Synthetic", authenticated=False,
                   record=dict(record, sha256=sha256(b"Synthetic").hexdigest()))):
        assert admit(**{**base, **change}) in ("DENIED", "UNAVAILABLE")
        reader.assert_not_called()
    assert admit(**base) == "OK"
    reader.assert_called_once_with(data)
    print("10 denied before decoder, 1 trusted read")
