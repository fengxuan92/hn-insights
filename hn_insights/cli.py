"""Command-line entry point for HN Insights."""

import argparse
import json
from pathlib import Path

from .analyze import summary, to_dataframe, top_domains, top_stories
from .scraper import fetch_stories
from .visualize import plot_points_histogram, plot_top_domains, plot_top_stories


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Scrape Hacker News and produce insights + charts."
    )
    parser.add_argument(
        "--pages", type=int, default=1, help="number of HN pages to scrape (~30 stories each)"
    )
    parser.add_argument("--top", type=int, default=10, help="top N items in the charts")
    parser.add_argument("--output", default="output", help="output directory")
    args = parser.parse_args(argv)

    out_dir = Path(args.output)
    out_dir.mkdir(parents=True, exist_ok=True)

    print(f"Scraping {args.pages} page(s) of Hacker News...")
    stories = fetch_stories(pages=args.pages)
    df = to_dataframe(stories)
    if df.empty:
        print("No stories found.")
        return 1

    csv_path = out_dir / "stories.csv"
    df.to_csv(csv_path, index=False)

    charts = [
        plot_top_domains(top_domains(df, args.top), out_dir),
        plot_top_stories(top_stories(df, args.top), out_dir),
        plot_points_histogram(df, out_dir),
    ]

    print(f"Collected {len(df)} stories.")
    print(json.dumps(summary(df), indent=2))
    print(f"Saved CSV and charts to {out_dir.resolve()}/")
    for chart in charts:
        print(f"  - {chart.name}")
    return 0
