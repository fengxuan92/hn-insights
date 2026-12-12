# HN Insights

> Portfolio project by **Jack Feng** — Python developer (scraping, data & automation).

A command-line tool that scrapes the Hacker News front page, analyzes the data
with pandas, and renders charts with matplotlib.

Built to demonstrate:

- **Web scraping** — `requests` + `BeautifulSoup`, polite pagination
- **Data processing** — pandas for aggregation and summary statistics
- **Data visualization** — clean, single-hue matplotlib charts
- **Testing** — pytest with offline HTML fixtures

## What it produces

Running one command collects the current top stories and saves:

- `stories.csv` — every story with rank, title, url, domain, points, comments
- `top_domains.png` — the most-posted domains
- `top_stories.png` — the highest-scoring stories
- `points_distribution.png` — histogram of story scores

### Sample output

![Top domains](examples/top_domains.png)

![Top stories](examples/top_stories.png)

![Points distribution](examples/points_distribution.png)

## Install

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Usage

```bash
# Scrape the front page (default)
python -m hn_insights

# Scrape more pages and show more items per chart
python -m hn_insights --pages 3 --top 15 --output output
```

Example terminal output:

```
Scraping 1 page(s) of Hacker News...
Collected 30 stories.
{
  "total_stories": 30,
  "total_points": 3874,
  "avg_points": 129.1,
  "top_domain": "github.com",
  "top_story": "Some interesting title"
}
Saved CSV and charts to /path/to/output/
  - top_domains.png
  - top_stories.png
  - points_distribution.png
```

## Run the tests

```bash
pytest
```

## Project structure

```
hn-insights/
├── hn_insights/
│   ├── __init__.py
│   ├── __main__.py     # python -m hn_insights
│   ├── scraper.py      # fetch + parse HN (requests, BeautifulSoup)
│   ├── analyze.py      # pandas aggregation
│   ├── visualize.py    # matplotlib charts
│   └── cli.py          # argparse CLI
├── tests/
│   ├── test_scraper.py
│   └── test_analyze.py
├── examples/           # sample charts (committed)
├── requirements.txt
└── README.md
```
