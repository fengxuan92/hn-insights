"""Render charts with matplotlib.

Design follows the dataviz method: a single sequential hue encodes magnitude,
the grid is recessive, bars carry direct value labels, and there are no dual axes.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

# Reference palette (light mode)
BLUE = "#257de0"
INK = "#191919"
SECONDARY_INK = "#666666"
GRIDLINE = "#e7e7e7"
BASELINE = "#c2c2c2"
SURFACE = "#ffffff"

plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "text.color": INK,
        "axes.labelcolor": SECONDARY_INK,
        "axes.edgecolor": BASELINE,
        "xtick.color": SECONDARY_INK,
        "ytick.color": SECONDARY_INK,
        "axes.grid": True,
        "grid.color": GRIDLINE,
        "grid.linewidth": 0.8,
        "axes.axisbelow": True,
        "figure.facecolor": SURFACE,
        "axes.facecolor": SURFACE,
    }
)


def _style_axes(ax) -> None:
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)


def _hbar(values, labels, title, xlabel, path: Path, figsize=(8, 5.5)) -> None:
    fig, ax = plt.subplots(figsize=figsize)
    y = list(range(len(labels)))
    ax.barh(y, values, color=BLUE, height=0.6)
    ax.set_yticks(y)
    ax.set_yticklabels(labels)
    ax.invert_yaxis()  # largest value at the top
    ax.set_xlabel(xlabel)
    ax.set_title(title, loc="left", fontweight="bold")
    for yi, value in zip(y, values):
        ax.text(value, yi, f" {value}", va="center", color=SECONDARY_INK, fontsize=9)
    ax.margins(x=0.15)
    _style_axes(ax)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def plot_top_domains(top_df: pd.DataFrame, out_dir: Path) -> Path:
    path = out_dir / "top_domains.png"
    labels = [d if len(d) <= 28 else d[:27] + "…" for d in top_df["domain"]]
    _hbar(top_df["stories"].tolist(), labels, "Top domains by story count", "stories", path)
    return path


def plot_top_stories(top_df: pd.DataFrame, out_dir: Path) -> Path:
    path = out_dir / "top_stories.png"
    labels = [t if len(t) <= 44 else t[:43] + "…" for t in top_df["title"]]
    _hbar(top_df["points"].tolist(), labels, "Top stories by points", "points", path)
    return path


def plot_points_histogram(df: pd.DataFrame, out_dir: Path) -> Path:
    path = out_dir / "points_distribution.png"
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.hist(df["points"], bins=15, color=BLUE, edgecolor=SURFACE, linewidth=2)
    ax.set_xlabel("points")
    ax.set_ylabel("stories")
    ax.set_title("Points distribution", loc="left", fontweight="bold")
    _style_axes(ax)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)
    return path
