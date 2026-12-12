"""Scrape Hacker News front-page stories with requests + BeautifulSoup."""

import re
import time

import requests
from bs4 import BeautifulSoup

HN_URL = "https://news.ycombinator.com"
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; HNInsights/1.0)"}


def _extract_domain(url: str) -> str:
    """Return the host for absolute URLs, else the HN domain for internal links."""
    if not url:
        return "news.ycombinator.com"
    match = re.match(r"https?://([^/]+)", url)
    return match.group(1) if match else "news.ycombinator.com"


def parse_stories(html: str) -> list[dict]:
    """Parse HN list HTML into story dicts (pure function, no network I/O)."""
    soup = BeautifulSoup(html, "html.parser")
    stories = []
    for rank, row in enumerate(soup.select("tr.athing"), start=1):
        title_el = row.select_one("span.titleline > a") or row.select_one("a.storylink")
        if not title_el:
            continue
        title = title_el.get_text(strip=True)
        url = title_el.get("href", "")

        points = 0
        comments = 0
        subtext = row.find_next_sibling("tr")
        if subtext:
            score_el = subtext.select_one("span.score")
            if score_el:
                points = int(re.sub(r"\D", "", score_el.get_text()) or 0)
            for link in subtext.select("a"):
                link_text = link.get_text(strip=True)
                if "comment" in link_text:
                    comments = int(re.sub(r"\D", "", link_text) or 0)
                    break

        stories.append(
            {
                "rank": rank,
                "title": title,
                "url": url,
                "domain": _extract_domain(url),
                "points": points,
                "comments": comments,
            }
        )
    return stories


def fetch_stories(pages: int = 1, timeout: int = 15, pause: float = 1.0) -> list[dict]:
    """Fetch and parse the first `pages` pages of the HN front page."""
    stories = []
    for page in range(1, pages + 1):
        url = HN_URL if page == 1 else f"{HN_URL}/news?p={page}"
        response = requests.get(url, headers=HEADERS, timeout=timeout)
        response.raise_for_status()
        stories.extend(parse_stories(response.text))
        if page < pages:
            time.sleep(pause)
    return stories
