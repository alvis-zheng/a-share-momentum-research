"""Rebuild the README figure with python figures/plot_quintiles.py."""

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator
import pandas as pd


FIGURES = Path(__file__).resolve().parent
SUMMARY = FIGURES.parent / "results" / "factor_summary.csv"


def signed(value):
    return f"{value:+.2f}".replace("-", "−")


def main():
    index = ["period", "sample", "level", "window", "factor"]
    summary = pd.read_csv(SUMMARY).set_index(index)
    row = summary.loc[("all", "primary_10d", "stock", 10, "WITHIN")]
    groups = range(1, 6)
    means = [10_000 * row[f"q{q}"] for q in groups]
    spread = signed(10_000 * row["q5_minus_q1"])
    low = signed(10_000 * row["q5_minus_q1_lo95"])
    high = signed(10_000 * row["q5_minus_q1_hi95"])

    ink, muted = "#162E42", "#445A6A"
    fig, ax = plt.subplots(figsize=(8.5, 4.8), facecolor="white")
    fig.subplots_adjust(left=0.095, right=0.975, top=0.715, bottom=0.235)
    fig.text(0.055, 0.91, "Next-week returns by industry-relative momentum",
             fontsize=17.5, fontweight="bold", color=ink)
    fig.text(0.055, 0.842,
             f"Shanghai and Shenzhen A shares  ·  10-session signal  ·  {int(row['n_weeks'])} weeks",
             fontsize=11, color=muted)

    bars = ax.bar(groups, means, width=0.58,
                  color=["#44718A", "#89A6B7", "#89A6B7", "#89A6B7", "#B05234"], zorder=3)
    ax.bar_label(bars, labels=[signed(y) for y in means], padding=4, fontsize=11, color=ink,
                 bbox={"facecolor": "white", "edgecolor": "none", "pad": 0.5})
    ax.set_title("Mean gross next-week return (basis points)", loc="left", pad=7, fontsize=11, color=muted)
    ax.set_xticks(list(groups), ["Q1\nPrior laggards", "Q2", "Q3", "Q4", "Q5\nPrior winners"])
    ax.yaxis.set_major_locator(MaxNLocator(nbins=5, steps=[1, 2, 5, 10]))
    ax.tick_params(axis="both", length=0, labelsize=10, colors=muted, pad=5)
    ax.spines[:].set_visible(False)
    ax.set_axisbelow(True)
    ax.grid(axis="y", color="#E1E8EC", linewidth=0.8)
    ax.axhline(0, color="#617583", linewidth=1.0)
    ax.margins(x=0.065, y=0.19)

    fig.text(0.055, 0.074, f"Q5 − Q1   {spread} bp", fontsize=12, fontweight="bold", color=ink)
    fig.text(0.375, 0.074, f"95% Newey–West interval   [{low}, {high}] bp", fontsize=11, color=muted)
    fig.savefig(FIGURES / "within_momentum_quintiles.png", dpi=180, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    main()
