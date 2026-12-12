"""Aggregate scraped stories into insights using pandas."""

import pandas as pd


def to_dataframe(stories: list[dict]) -> pd.DataFrame:
    return pd.DataFrame(stories)


def top_domains(df: pd.DataFrame, n: int = 10) -> pd.DataFrame:
    counts = df["domain"].value_counts().head(n)
    return counts.rename_axis("domain").rename("stories").reset_index()


def top_stories(df: pd.DataFrame, n: int = 10) -> pd.DataFrame:
    return df.nlargest(n, "points")[["title", "points", "domain"]].reset_index(drop=True)


def summary(df: pd.DataFrame) -> dict:
    if df.empty:
        return {"total_stories": 0}
    return {
        "total_stories": len(df),
        "total_points": int(df["points"].sum()),
        "avg_points": round(float(df["points"].mean()), 1),
        "top_domain": str(df["domain"].value_counts().index[0]),
        "top_story": str(df.loc[df["points"].idxmax(), "title"]),
    }
