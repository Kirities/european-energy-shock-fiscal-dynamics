import unittest
from repricing import simulate, scenarios


class RepricingTests(unittest.TestCase):
    def test_constant_rate(self):
        for row in simulate(100, -3, .02, .04, 0, 0):
            self.assertAlmostEqual(row["required_pct"], -2/1.04)

    def test_terminal_target(self):
        rows = list(scenarios())
        self.assertEqual(len(rows), 72)
        for i in range(0, len(rows), 3):
            block = rows[i:i+3]
            start = block[0]["debt_pct"] - block[0]["change_pp"]
            for t, target in enumerate(block):
                debt = start
                for r in block[:t+1]:
                    debt *= (100+r["effective_pct"])/(100+r["growth_pct"])
                    debt -= target["required_pct"]
                self.assertAlmostEqual(debt, start, delta=.00001)
