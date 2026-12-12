"""Tests for the pandas aggregation layer."""

import pandas as pd

from hn_insights.analyze import summary, top_domains, top_stories


def make_df() -> pd.DataFrame:
    return pd.DataFrame(
        [
            {"title": "A", "domain": "example.com", "points": 100},
            {"title": "B", "domain": "example.com", "points": 50},
            {"title": "C", "domain": "other.org", "points": 10},
        ]
    )


def test_top_domains():
    top = top_domains(make_df())
    assert top.iloc[0]["domain"] == "example.com"
    assert top.iloc[0]["stories"] == 2


def test_top_stories():
    top = top_stories(make_df(), 2)
    assert top.iloc[0]["title"] == "A"
    assert top.iloc[0]["points"] == 100


def test_summary():
    s = summary(make_df())
    assert s["total_stories"] == 3
    assert s["total_points"] == 160
    assert s["top_domain"] == "example.com"
