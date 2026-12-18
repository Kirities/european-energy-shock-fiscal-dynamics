"""Rebuild analytical tables and figures from the bundled Eurostat extracts."""

import csv
import json
from datetime import date
from itertools import product
from math import isclose
from pathlib import Path

from attribution import compare
import matplotlib

matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
COUNTRIES = {"DE": "Germany", "FR": "France"}
COLORS = {"DE": "#106a75", "FR": "#9a3b23"}
YEARS = range(2019, 2025)
TERMS = {
    "primary_deficit_pp": ("Primary balance contribution", "#a4402a", ""),
    "interest_pp": ("Interest expenditure", "#71558e", "///"),
    "nominal_growth_pp": ("Nominal GDP growth", "#20747d", ""),
    "stock_flow_pp": ("Stock-flow adjustment", "#7e838d", "..."),
}


def load_extract(filename):
    """Decode the dimensions and values of a Eurostat JSON-stat response."""
    payload = json.loads((ROOT / "data" / filename).read_text(encoding="utf-8-sig"))
    dimensions = {
        field: sorted(
            payload["dimension"][field]["category"]["index"],
            key=payload["dimension"][field]["category"]["index"].get,
        )
        for field in payload["id"]
    }
    values = payload["value"]
    flags = payload.get("status") or {}
    observations = {}
    for index, coordinate in enumerate(product(*dimensions.values())):
        fields = dict(zip(dimensions, coordinate))
        observations[tuple(fields.values())] = (
            values.get(str(index)) if isinstance(values, dict) else values[index],
            flags.get(str(index), "") if isinstance(flags, dict) else flags[index],
        )
    return dimensions, observations


def series(filename, **selection):
    dimensions, observations = load_extract(filename)
    keys = {
        key: [selection[key]] if key in selection else values
        for key, values in dimensions.items()
    }
    for coordinates in product(*keys.values()):
        fields = dict(zip(keys, coordinates))
        value, flag = observations[coordinates]
        if value is None:
            raise ValueError(f"Missing observation in {filename}: {fields}")
        yield fields, float(value), flag


def require_close(actual, expected, tolerance):
    if not isclose(actual, expected, rel_tol=0, abs_tol=tolerance):
        raise ValueError(f"Expected {expected} within {tolerance}, got {actual}")


def build_tables():
    fiscal = {}
    indicators = {
        "B1GQ": "gdp_eur_mn",
        "GD": "debt_eur_mn",
        "B9": "net_lending_eur_mn",
        "D41PAY": "interest_eur_mn",
        "TR": "revenue_pct_gdp",
        "TE": "expenditure_pct_gdp",
    }
    for filename, unit, sector in (
        ("gdp.json", "MIO_EUR", "S1"),
        ("government.json", "MIO_EUR", "S13"),
        ("fiscal-flows.json", "PC_GDP", "S13"),
    ):
        for fields, value, flag in series(filename, freq="A", unit=unit, sector=sector):
            key = (fields["geo"], int(fields["time"]))
            row = fiscal.setdefault(key, {"country": key[0], "year": key[1]})
            column = indicators[fields["na_item"]]
            row[column] = value
            row[f"{column}_status"] = flag

    annual = []
    contributions = []
    sensitivity = []
    for country, year in product(COUNTRIES, YEARS):
        row = fiscal[country, year]
        gdp = row["gdp_eur_mn"]
        debt = row["debt_eur_mn"]
        balance = row["net_lending_eur_mn"]
        interest = row["interest_eur_mn"]
        row["debt_pct_gdp"] = 100 * debt / gdp
        row["balance_pct_gdp"] = 100 * balance / gdp
        row["primary_balance_pct_gdp"] = 100 * (balance + interest) / gdp
        row["interest_pct_gdp"] = 100 * interest / gdp
        require_close(
            row["revenue_pct_gdp"] - row["expenditure_pct_gdp"],
            row["balance_pct_gdp"],
            0.11,
        )
        annual.append(row)
        if year == min(YEARS):
            continue
        previous = fiscal[country, year - 1]
        preceding_debt = previous["debt_eur_mn"]
        preceding_gdp = previous["gdp_eur_mn"]
        growth = gdp / preceding_gdp - 1
        stock_flow = debt - preceding_debt + balance
        effective_rate = interest / preceding_debt
        result = {
            "country": country,
            "year": year,
            "nominal_gdp_growth_pct": 100 * growth,
            "effective_interest_pct": 100 * effective_rate,
            "nominal_debt_change_eur_mn": debt - preceding_debt,
            "stock_flow_eur_mn": stock_flow,
            "primary_deficit_pp": -row["primary_balance_pct_gdp"],
            "interest_pp": row["interest_pct_gdp"],
            "nominal_growth_pp": -previous["debt_pct_gdp"] * growth / (1 + growth),
            "stock_flow_pp": 100 * stock_flow / gdp,
            "debt_ratio_change_pp": row["debt_pct_gdp"] - previous["debt_pct_gdp"],
        }
        require_close(sum(result[term] for term in TERMS), result["debt_ratio_change_pp"], 1e-10)
        contributions.append(result)
        if year == 2024:
            for scenario_growth in (0.01, 0.03, 0.05):
                required = (
                    (effective_rate - scenario_growth)
                    / (1 + scenario_growth)
                    * row["debt_pct_gdp"]
                )
                sensitivity.append({
                    "country": country,
                    "assumed_nominal_gdp_growth_pct": 100 * scenario_growth,
                    "effective_interest_pct": 100 * effective_rate,
                    "starting_debt_pct_gdp": row["debt_pct_gdp"],
                    "required_primary_balance_pct_gdp": required,
                    "implied_debt_ratio_change_pp": required - row["primary_balance_pct_gdp"],
                })

    hicp = sorted(
        (
            {"country": fields["geo"], "month": fields["time"], "inflation_yoy_pct": value, "status": flag}
            for fields, value, flag in series(
                "hicp.json", freq="M", unit="RCH_A", coicop="CP00"
            )
        ),
        key=lambda row: (row["country"], row["month"]),
    )
    expected = set(product(COUNTRIES, (f"{year}-{month:02d}" for year in YEARS for month in range(1, 13))))
    if {(row["country"], row["month"]) for row in hicp} != expected or len(hicp) != len(expected):
        raise ValueError("HICP extract does not cover the expected monthly panel.")

    summaries = []
    for country in COUNTRIES:
        window = [row for row in contributions if row["country"] == country and row["year"] >= 2022]
        base, end = fiscal[country, 2021], fiscal[country, 2024]
        peak = max(
            (row for row in hicp if row["country"] == country),
            key=lambda row: row["inflation_yoy_pct"],
        )
        summary = {
            "country": country,
            "debt_2021_pct_gdp": base["debt_pct_gdp"],
            "debt_2024_pct_gdp": end["debt_pct_gdp"],
            "debt_ratio_change_pp": end["debt_pct_gdp"] - base["debt_pct_gdp"],
            "nominal_debt_change_eur_mn": end["debt_eur_mn"] - base["debt_eur_mn"],
            "peak_month": peak["month"],
            "peak_hicp_yoy_pct": peak["inflation_yoy_pct"],
            **{term: sum(row[term] for row in window) for term in TERMS},
        }
        require_close(sum(summary[term] for term in TERMS), summary["debt_ratio_change_pp"], 1e-10)
        summaries.append(summary)
    return annual, contributions, summaries, hicp, sensitivity


def write_csv(filename, rows):
    with (ROOT / "results" / filename).open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows({
            key: f"{value:.6f}" if isinstance(value, float) else value
            for key, value in row.items()
        } for row in rows)


def style(ax, title, ylabel, zero=False):
    ax.set_title(title, loc="left", fontsize=12, fontweight="bold", pad=8)
    ax.set_ylabel(ylabel)
    ax.grid(axis="y", color="#e2e6ea", linewidth=0.8)
    ax.set_axisbelow(True)
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.spines["bottom"].set_color("#acb3bb")
    ax.tick_params(length=0, pad=6)
    if zero:
        ax.axhline(0, linewidth=0.9, color="#8b949d", zorder=1)


def save(fig, filename, title, caption):
    fig.text(0.105, 0.96, title, fontsize=18, fontweight="bold", va="top")
    fig.text(0.105, 0.036, caption, fontsize=9, color="#424c58", va="bottom")
    fig.savefig(ROOT / "figures" / filename, dpi=144, metadata={"Title": title})
    plt.close(fig)


def plot_trajectories(annual, hicp):
    fig, axes = plt.subplots(3, 1, figsize=(9, 9))
    fig.subplots_adjust(left=0.105, right=0.96, top=0.86, bottom=0.105, hspace=0.50)
    inflation, debt, balance = axes
    style(inflation, "A  HICP inflation", "% year over year", zero=True)
    style(debt, "B  Gross public debt", "% of GDP")
    style(balance, "C  General-government balance", "% of GDP", zero=True)
    inflation.axvspan(date(2022, 2, 1), date(2022, 3, 1), color="#dce5ec", zorder=0)
    for code, name in COUNTRIES.items():
        monthly = [row for row in hicp if row["country"] == code]
        yearly = [row for row in annual if row["country"] == code]
        line = {"color": COLORS[code], "linestyle": "-" if code == "DE" else "--", "linewidth": 2.2}
        inflation.plot(
            [date.fromisoformat(row["month"] + "-01") for row in monthly],
            [row["inflation_yoy_pct"] for row in monthly], label=name, **line,
        )
        for ax, key in ((debt, "debt_pct_gdp"), (balance, "balance_pct_gdp")):
            ax.plot(
                list(YEARS), [row[key] for row in yearly],
                marker="o" if code == "DE" else "s", markersize=5, **line,
            )
    inflation.set_xlim(date(2019, 1, 1), date(2024, 12, 31))
    inflation.xaxis.set_major_locator(mdates.YearLocator())
    inflation.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    debt.set_xticks(list(YEARS))
    balance.set_xticks(list(YEARS))
    inflation.legend(loc="lower left", bbox_to_anchor=(0, 1.14), ncols=2, frameon=False)
    save(
        fig, "macroeconomic-trajectories.png", "Inflation and public finances, 2019–2024",
        "Source: Eurostat. Shading marks February 2022, the month of Russia’s full-scale invasion of Ukraine.",
    )


def plot_decomposition(contributions):
    fig, axes = plt.subplots(1, 2, figsize=(10, 5.3), sharey=True)
    fig.subplots_adjust(left=0.105, right=0.96, top=0.77, bottom=0.27, wspace=0.13)
    for ax, (code, name) in zip(axes, COUNTRIES.items()):
        style(ax, name, "Percentage points of GDP" if code == "DE" else "", zero=True)
        rows = [row for row in contributions if row["country"] == code and row["year"] >= 2022]
        for row in rows:
            positive, negative = 0, 0
            for term, (label, color, hatch) in TERMS.items():
                value = row[term]
                ax.bar(
                    row["year"], value, bottom=positive if value >= 0 else negative,
                    width=0.54, color=color, hatch=hatch, edgecolor="white", linewidth=0.5,
                    label=label if row["year"] == 2022 else None,
                )
                positive += max(value, 0)
                negative += min(value, 0)
        ax.scatter(
            [row["year"] for row in rows], [row["debt_ratio_change_pp"] for row in rows],
            color="#102231", edgecolor="white", linewidth=0.7, marker="D", s=54,
            zorder=3, label="Observed change",
        )
        ax.set_xticks([2022, 2023, 2024])
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower left", bbox_to_anchor=(0.10, 0.095), ncols=3, frameon=False)
    save(
        fig, "debt-decomposition.png", "What moved the public debt ratio?",
        "Source: decomposition of Eurostat EDP data. Diamonds show the net sum of the four contributions.",
    )


def plot_gap(rows):
    fig, ax = plt.subplots(figsize=(10, 5.3))
    fig.subplots_adjust(left=.25, right=.95, top=.75, bottom=.22)
    rows = sorted(rows[:5], key=lambda r: r["contribution_pp"], reverse=True)
    names = {"opening_debt": "Opening debt ratio", "effective_interest_pct": "Effective interest rate",
             "nominal_gdp_growth_pct": "Nominal GDP growth", "primary_deficit_pp": "Primary deficit",
             "stock_flow_pp": "Stock-flow adjustment"}
    ax.axvline(0, color="#324658", lw=1)
    for i, row in enumerate(rows):
        x = row["contribution_pp"]
        color = "#923e22" if x > 0 else "#106a75"
        ax.hlines(i, 0, x, lw=11, color=color, alpha=.22)
        ax.hlines(i, row["minimum_pp"], row["maximum_pp"], color=color, lw=2)
        ax.scatter(x, i, s=66, color=color, zorder=3)
        label_x = row["maximum_pp"] + .24 if x > 0 else row["minimum_pp"] - .24
        ax.text(label_x, i, f"{x:+.2f}", va="center", ha="left" if x > 0 else "right",
                weight="bold", color=color)
    ax.set_yticks(range(5), [names[r["driver"]] for r in rows])
    ax.set_ylim(4.55, -.55)
    ax.set_xlim(min(r["minimum_pp"] for r in rows)-1.6, max(r["maximum_pp"] for r in rows)+1.5)
    ax.set_xlabel("Contribution to the change in France’s debt ratio relative to Germany (pp)", labelpad=8)
    ax.spines[:].set_visible(False)
    ax.grid(axis="x", color="#dfe6eb")
    ax.set_axisbelow(True)
    ax.tick_params(length=0, pad=7)
    fig.text(.105, .83, f"End-2021 to end-2024    /    France minus Germany    /    Net gap  {rows[0]['gap_pp']:+.2f} pp",
             color="#365267", fontsize=11)
    save(fig, "gap-attribution.png", "What explains the gap in debt trajectories?",
         "Eurostat fiscal accounts. Dots average all 120 replacement orders. Thin lines span the smallest and largest effects.")


def main():
    annual, contributions, summaries, hicp, sensitivity = build_tables()
    for directory in ("results", "figures"):
        (ROOT / directory).mkdir(exist_ok=True)
    effects = list(compare(annual, contributions))
    write_csv("gap-attribution.csv", effects)
    for filename, rows in (
        ("annual-fiscal.csv", annual),
        ("debt-decomposition.csv", contributions),
        ("window-summary.csv", summaries),
        ("monthly-hicp.csv", hicp),
        ("stabilization-sensitivity.csv", sensitivity),
    ):
        write_csv(filename, rows)
    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "font.size": 10,
        "text.color": "#102231",
        "axes.labelcolor": "#354456",
        "xtick.color": "#354456",
        "ytick.color": "#354456",
    })
    plot_trajectories(annual, hicp)
    plot_decomposition(contributions)
    plot_gap(effects)
    print(f"Validated {len(annual)} fiscal observations, {len(hicp)} HICP observations, "
          f"{len(contributions)} annual decompositions, and {len(sensitivity)} scenarios.")


if __name__ == "__main__":
    main()
