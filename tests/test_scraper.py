"""Tests for HTML parsing (no network requests)."""

from hn_insights.scraper import parse_stories

FIXTURE = """
<table class="itemlist">
  <tr class="athing" id="1">
    <td class="title"><span class="rank">1.</span></td>
    <td class="title"><span class="titleline"><a href="https://example.com/story">Example Story</a></span></td>
  </tr>
  <tr>
    <td colspan="2"></td>
    <td class="subtext">
      <span class="score">123 points</span>
      <a href="item?id=1">45 comments</a>
    </td>
  </tr>
  <tr class="athing" id="2">
    <td class="title"><span class="rank">2.</span></td>
    <td class="title"><span class="titleline"><a href="https://other.org/post">Another Post</a></span></td>
  </tr>
  <tr>
    <td colspan="2"></td>
    <td class="subtext">
      <span class="score">7 points</span>
      <a href="item?id=2">2 comments</a>
    </td>
  </tr>
  <tr class="athing" id="3">
    <td class="title"><span class="rank">3.</span></td>
    <td class="title"><span class="titleline"><a href="item?id=3">Ask HN: Discussion</a></span></td>
  </tr>
  <tr>
    <td colspan="2"></td>
    <td class="subtext"><span class="score">55 points</span></td>
  </tr>
</table>
"""


def test_parse_stories_extracts_fields():
    stories = parse_stories(FIXTURE)
    assert len(stories) == 3
    first = stories[0]
    assert first["title"] == "Example Story"
    assert first["url"] == "https://example.com/story"
    assert first["domain"] == "example.com"
    assert first["points"] == 123
    assert first["comments"] == 45


def test_parse_stories_internal_link_uses_hn_domain():
    stories = parse_stories(FIXTURE)
    third = stories[2]
    assert third["url"] == "item?id=3"
    assert third["domain"] == "news.ycombinator.com"
    assert third["comments"] == 0
