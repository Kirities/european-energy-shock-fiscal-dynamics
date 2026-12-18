"""Exact Shapley attribution of differences in cumulative debt-ratio changes."""
from itertools import combinations
from math import comb, fsum, isclose

FACTORS = ("opening_debt", "effective_interest_pct", "nominal_gdp_growth_pct",
           "primary_deficit_pp", "stock_flow_pp")


def path(initial, rates, growth, deficits, adjustments):
    """Debt ratios and flows use percentage points, rates use percent."""
    debt = initial
    for rate, g, deficit, adjustment in zip(rates, growth, deficits, adjustments, strict=True):
        if g <= -100:
            raise ValueError("Nominal GDP must remain positive.")
        debt = debt * (100 + rate) / (100 + g) + deficit + adjustment
    return debt - initial


def decompose(start, end):
    """Replace complete German histories with French histories in every subset."""
    n = len(FACTORS)
    values = {}
    for size in range(n + 1):
        for indices in combinations(range(n), size):
            subset = frozenset(indices)
            values[subset] = path(*(end[j] if j in subset else start[j] for j in range(n)))
    for j, driver in enumerate(FACTORS):
        effects = [(len(s), values[s | {j}] - v) for s, v in values.items() if j not in s]
        yield dict(driver=driver,
                   contribution_pp=fsum(x / (n * comb(n - 1, k)) for k, x in effects),
                   minimum_pp=min(x for _, x in effects), maximum_pp=max(x for _, x in effects),
                   single_swap_pp=effects[0][1])


def compare(annual, contributions):
    debt = {(r["country"], r["year"]): r["debt_pct_gdp"] for r in annual}
    flows = {(r["country"], r["year"]): r for r in contributions}
    for first in (2021, 2022, 2023):
        histories = []
        for country in ("DE", "FR"):
            rows = [flows[country, y] for y in range(first + 1, 2025)]
            history = [debt[country, first], *[tuple(r[key] for r in rows) for key in FACTORS[1:]]]
            if not isclose(path(*history), debt[country, 2024] - history[0], abs_tol=1e-10):
                raise ArithmeticError("Debt recursion failed to reproduce observed change")
            histories.append(history)
        gap = path(*histories[1]) - path(*histories[0])
        effects = list(decompose(*histories))
        if not isclose(fsum(e["contribution_pp"] for e in effects), gap, abs_tol=1e-10):
            raise ArithmeticError("Attribution did not reconcile")
        for effect in effects:
            yield dict(base_year=first, end_year=2024, gap_pp=gap, **effect)
