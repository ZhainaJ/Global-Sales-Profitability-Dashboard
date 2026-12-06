"""Recomputes the dashboard KPIs from the CSV in data/ and checks them against the dashboard.

The dashboard is built on the *Global* Superstore data (7 markets). This repository
contains only the US-market extract, so the script checks that its totals equal the
US bar of the "Sales by Market" chart ($2.30M).

Usage:  python scripts/validate_kpis.py
"""
from pathlib import Path

import pandas as pd

DATA = Path(__file__).resolve().parent.parent / "data" / "SampleSuperstore_US.csv"
DASHBOARD_US_SALES_M = 2.30  # "Sales by Market" -> US, as shown in dashboard_preview.png


def kpis(df: pd.DataFrame) -> dict:
    sales, profit = df["Sales"].sum(), df["Profit"].sum()
    return {
        "rows": len(df),
        "sales": round(sales, 2),
        "profit": round(profit, 2),
        "profit_margin_pct": round(100 * profit / sales, 2),
        "loss_making_rows_pct": round(100 * (df["Profit"] < 0).mean(), 1),
    }


def main() -> None:
    df = pd.read_csv(DATA)
    assert set(df["Country"]) == {"United States"}, "expected the US extract only"
    assert df[["Sales", "Quantity", "Profit"]].notna().all().all(), "missing numeric values"
    assert (df["Sales"] > 0).all() and df["Discount"].between(0, 1).all(), "invalid values"

    k = kpis(df)
    for name, value in k.items():
        print(f"{name:>22}: {value:,}")
    assert round(k["sales"] / 1e6, 2) == DASHBOARD_US_SALES_M, "US sales differ from the dashboard"
    print(f"\nOK: US sales ${k['sales'] / 1e6:.2f}M match the dashboard's US market bar.")

    print("\nProfit margin by category:")
    by_cat = df.groupby("Category")[["Sales", "Profit"]].sum()
    print((100 * by_cat["Profit"] / by_cat["Sales"]).round(1).sort_values().to_string())
    print("\nLoss-making sub-categories (profit < 0):")
    sub = df.groupby("Sub-Category")["Profit"].sum().sort_values()
    print(sub[sub < 0].round(0).to_string())
    print("\nProfit margin by discount level:")
    bands = pd.cut(df["Discount"], [-0.01, 0, 0.2, 0.4, 1], labels=["0%", "1-20%", "21-40%", ">40%"])
    g = df.groupby(bands, observed=True)[["Sales", "Profit"]].sum()
    print((100 * g["Profit"] / g["Sales"]).round(1).to_string())


if __name__ == "__main__":
    main()
