"""Three-period debt stabilisation under gradual changes in effective rates."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent / "results"


def simulate(debt, balance, rate, growth, shock, speed, periods=3):
    # A unit improvement in each annual surplus reduces debt by 'annuity'.
    path = debt
    annuity = 0.
    for t in range(1, periods+1):
        effective = rate + shock * (1 - (1-speed)**t)
        factor = (1+effective)/(1+growth)
        path = factor*path - balance
        annuity = factor*annuity + 1
        gap = (path-debt)/annuity
        yield dict(period=t, effective_pct=effective*100, debt_pct=path,
                   change_pp=path-debt, adjustment_pp=gap, required_pct=balance+gap)


def scenarios():
    with (ROOT/"annual-fiscal.csv").open(encoding="utf8") as f:
        data = {(r["country"], r["year"]): r for r in csv.DictReader(f)}
    for country in ("DE", "FR"):
        base = data[country, "2024"]
        rate = float(base["interest_eur_mn"])/float(data[country, "2023"]["debt_eur_mn"])
        debt = float(base["debt_pct_gdp"])
        balance = float(base["primary_balance_pct_gdp"])
        for growth in (1, 3, 5):
            for shock, speed in [(0, 0), (100, .25), (100, .5), (100, 1)]:
                for row in simulate(debt, balance, rate, growth/100, shock/10000, speed):
                    yield dict(country=country, growth_pct=growth, shock_bp=shock,
                               speed=speed, **{k:round(v, 6) for k,v in row.items()})


if __name__ == "__main__":
    rows = list(scenarios())
    with (ROOT/"repricing.csv").open("w", encoding="utf8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
