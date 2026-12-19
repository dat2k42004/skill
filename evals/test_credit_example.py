"""Replay the proposed fix on synthetic data. This checks the example, not agent activation."""
import unittest


def baseline(balances, seen, account, request, amount):
    if request in seen:
        return
    seen.add(request)
    balances[account] = balances.get(account, 0) + amount


def proposed(balances, seen, account, request, amount):
    key = (account, request)
    if key in seen:
        return
    seen.add(key)
    balances[account] = balances.get(account, 0) + amount


class CreditExample(unittest.TestCase):
    def run_pair(self, fn, account, request):
        balances, seen = {}, set()
        fn(balances, seen, "A", "R1", 10)
        fn(balances, seen, account, request, 10)
        return balances

    def test_independent_accounts(self):
        self.assertEqual(self.run_pair(baseline, "B", "R1"), {"A": 10})
        self.assertEqual(self.run_pair(proposed, "B", "R1"), {"A": 10, "B": 10})

    def test_replay_and_distinct_requests(self):
        self.assertEqual(self.run_pair(proposed, "A", "R1"), {"A": 10})
        self.assertEqual(self.run_pair(proposed, "A", "R2"), {"A": 20})
