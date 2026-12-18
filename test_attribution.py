import unittest
from itertools import permutations
from statistics import mean

from analysis import build_tables
from attribution import compare, decompose, path


class DebtTests(unittest.TestCase):
    def test_compounding(self):
        self.assertAlmostEqual(path(100, [10, 10], [0, 0], [2, 0], [0, 1]), 24.2)
        self.assertEqual(path(85, [4], [4], [-1], [1]), 0)

    def test_reject_invalid_panel(self):
        with self.assertRaises(ValueError):
            path(10, [0], [-100], [0], [0])
        with self.assertRaises(ValueError):
            path(10, [0], [0], [], [0])

    def test_against_all_orders(self):
        a = [60, (3, 2), (1, 4), (2, 1), (1, -1)]
        b = [110, (4, 1), (3, 2), (1, 2), (0, 2)]
        changes = [[] for _ in a]
        for order in permutations(range(5)):
            state = a.copy()
            for j in order:
                before = path(*state)
                state[j] = b[j]
                changes[j].append(path(*state) - before)
        for j, row in enumerate(decompose(a, b)):
            alone = a.copy()
            alone[j] = b[j]
            self.assertAlmostEqual(row["single_swap_pp"], path(*alone) - path(*a))
            self.assertAlmostEqual(row["contribution_pp"], mean(changes[j]))
            self.assertEqual(row["minimum_pp"], min(changes[j]))
            self.assertEqual(row["maximum_pp"], max(changes[j]))

    def test_windows_reconcile(self):
        annual, flows, summaries, _, _ = build_tables()
        rows = list(compare(annual, flows))
        self.assertEqual(len(rows), 15)
        for year in (2021, 2022, 2023):
            group = [r for r in rows if r["base_year"] == year]
            expected = sum(r["debt_ratio_change_pp"] * (1 if r["country"] == "FR" else -1)
                           for r in flows if r["year"] > year)
            self.assertAlmostEqual(sum(r["contribution_pp"] for r in group), expected)
        self.assertAlmostEqual(rows[0]["gap_pp"], 5.808524, places=6)
        self.assertAlmostEqual(rows[2]["single_swap_pp"], 0.555656, places=6)
        self.assertAlmostEqual(rows[2]["contribution_pp"], 0.736261, places=6)
        self.assertAlmostEqual(rows[3]["contribution_pp"], 5.702811, places=6)
