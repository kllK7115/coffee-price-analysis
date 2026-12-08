"""Summarize coffee prices from a CSV and compare raw and weight-adjusted prices."""

import argparse
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd


def analyze(source, output):
    data = pd.read_csv(source)
    required = {"price", "weight_g", "process"}
    if not required.issubset(data.columns):
        raise ValueError("CSV requires price, weight_g and process columns")

    for column in ("price", "weight_g"):
        data[column] = pd.to_numeric(data[column], errors="raise")
        if not (data[column].gt(0) & data[column].lt(float("inf"))).all():
            raise ValueError(f"{column} must contain only finite positive values")

    data["process"] = data["process"].astype("string").str.strip().str.lower()
    if data["process"].fillna("").eq("").any():
        raise ValueError("Every row needs a processing method")
    if len(data) < 2:
        raise ValueError("Provide at least two products")

    data["price_per_100g"] = 100 * data["price"] / data["weight_g"]
    output.mkdir(parents=True, exist_ok=True)
    grouped = data.groupby("process")
    summary = grouped.agg(
        products=("price", "size"),
        median_weight_g=("weight_g", "median"),
        median_package_price=("price", "median"),
        median_price_per_100g=("price_per_100g", "median"),
    )
    summary.to_csv(output / "by_process.csv", float_format="%.4f")
    measures = data[["price", "weight_g", "price_per_100g"]]
    stats = measures.describe().T.assign(variance=measures.var())
    stats.to_csv(output / "descriptive_statistics.csv", float_format="%.4f")
    correlation = data["price"].corr(data["weight_g"]) if (
        data["price"].nunique() > 1 and data["weight_g"].nunique() > 1
    ) else None
    (output / "summary.json").write_text(
        json.dumps({"products": len(data), "pearson_price_vs_weight": correlation},
                   indent=2, allow_nan=False) + "\n", encoding="utf-8"
    )

    fig, axes = plt.subplots(2, 2, figsize=(10, 6.5), layout="constrained")
    scatter, histogram, package, unit = axes.flat
    for method, rows in grouped:
        scatter.scatter(rows["weight_g"], rows["price"], label=method, alpha=0.75)
    scatter.set(title="Package price vs. weight", xlabel="Package weight (g)",
                ylabel="Price (currency units)")
    scatter.legend(title="Process", fontsize="small")
    histogram.hist(data["weight_g"], bins="auto", color="#256580")
    histogram.set(title="Package weights", xlabel="Weight (g)", ylabel="Products")
    labels = list(summary.index)
    for axis, column, title in [
        (package, "price", "Package price by process"),
        (unit, "price_per_100g", "Price per 100 g by process"),
    ]:
        axis.boxplot([grouped.get_group(label)[column] for label in labels],
                     tick_labels=labels, orientation="horizontal")
        axis.set(title=title, xlabel="Price (currency units)")
    fig.suptitle("Coffee pricing explorer")
    fig.savefig(output / "coffee_analysis.png", dpi=140)
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("--output", type=Path, default=Path("results"))
    args = parser.parse_args()
    analyze(args.source, args.output)
