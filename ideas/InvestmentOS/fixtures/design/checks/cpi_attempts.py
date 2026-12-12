"""H08 + BLS synthetic attempt timeline. Integers in ms, no actual I/O."""
import unittest


def timeline(responses, *, deadline=30000, prior=(), revoke_at=None, jitter=(0, 0)):
    # A serial worker shares an already settled history of charged attempts.
    attempts = []
    due = 0
    for index, (status, duration, retry_after) in enumerate(responses[:3]):
        history = sorted((*prior, *attempts))
        # Rolling windows exclude the attempt exactly one window ago.
        for count, window in ((6, 60000), (10, 86400000)):
            if len(history) >= count:
                due = max(due, history[-count] + window)
        if due >= deadline:
            return "deferred", attempts
        if revoke_at is not None and due >= revoke_at:
            return "denied", attempts
        attempts.append(due)
        finish = due + duration
        if finish >= deadline:
            return "timeout", attempts
        if revoke_at is not None and finish >= revoke_at:
            return "denied", attempts
        if status == 200:
            return "decode", attempts
        if status not in (429, 503, "timeout") or index == 2:
            return "unavailable", attempts
        delay = jitter[index]
        if not 0 <= delay <= 250:
            raise ValueError("invalid fixture jitter")
        due = finish + max(1000 << index, retry_after, 0) + delay
    raise ValueError("incomplete synthetic response script")


class Attempts(unittest.TestCase):
    busy = (429, 100, 0)
    ok = (200, 50, 0)

    def test_charged_attempts_and_jitter(self):
        self.assertEqual(timeline([self.busy, (503, 200, 5000), self.ok],
                                  jitter=(250, 50)), ("decode", [0, 1350, 6600]))
        self.assertEqual(timeline([self.busy] * 3 + [self.ok]),
                         ("unavailable", [0, 1100, 3200]))

    def test_deadline_and_permanent_errors(self):
        self.assertEqual(timeline([(429, 100, 29900), self.ok]), ("deferred", [0]))
        self.assertEqual(timeline([(200, 30000, 0)]), ("timeout", [0]))
        for status in (401, 403, "schema"):
            self.assertEqual(timeline([(status, 10, 0), self.ok]), ("unavailable", [0]))

    def test_shared_budget(self):
        recent = [-6000, -5000, -4000, -3000, -2000, -1000]
        self.assertEqual(timeline([self.ok], prior=recent), ("deferred", []))
        self.assertEqual(timeline([self.ok], prior=recent, deadline=60000),
                         ("decode", [54000]))
        earlier = [-i * 60000 for i in range(1, 10)]
        self.assertEqual(timeline([self.busy, self.ok], prior=earlier),
                         ("deferred", [0]))

    def test_revoke_during_backoff(self):
        self.assertEqual(timeline([self.busy, self.ok], revoke_at=1100),
                         ("denied", [0]))
        self.assertEqual(timeline([self.ok], revoke_at=50), ("denied", [0]))


if __name__ == "__main__":
    unittest.main()
