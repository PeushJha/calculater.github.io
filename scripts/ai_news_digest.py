#!/usr/bin/env python3
"""
AI News Digest - Daily automation that collects AI news from the past 24 hours,
updates a Google Sheet, and sends a formatted Slack message.
"""

import json
import os
import re
import sys
from datetime import datetime, timedelta, timezone

import feedparser
import gspread
import requests
from google.oauth2.service_account import Credentials

# ── Secrets from environment ──────────────────────────────────────────────────
SLACK_WEBHOOK_URL = os.environ.get("SLACK_WEBHOOK_URL", "")
TWITTER_BEARER_TOKEN = os.environ.get("TWITTER_BEARER_TOKEN", "")
GOOGLE_SERVICE_ACCOUNT_JSON = os.environ.get("GOOGLE_SERVICE_ACCOUNT_JSON", "")
GOOGLE_SPREADSHEET_ID = os.environ.get("GOOGLE_SPREADSHEET_ID", "")

# ── RSS feeds ─────────────────────────────────────────────────────────────────
RSS_FEEDS = [
    {"name": "TechCrunch AI",       "url": "https://techcrunch.com/category/artificial-intelligence/feed/"},
    {"name": "VentureBeat AI",      "url": "https://venturebeat.com/category/ai/feed/"},
    {"name": "The Verge AI",        "url": "https://www.theverge.com/rss/ai-artificial-intelligence/index.xml"},
    {"name": "MIT Technology Review","url": "https://www.technologyreview.com/feed/"},
    {"name": "Hugging Face Blog",   "url": "https://huggingface.co/blog/feed.xml"},
    {"name": "Google AI Blog",      "url": "https://blog.google/technology/ai/rss/"},
    {"name": "Wired AI",            "url": "https://www.wired.com/feed/tag/ai/latest/rss"},
    {"name": "ArXiv CS.AI",         "url": "http://arxiv.org/rss/cs.AI"},
    {"name": "IEEE Spectrum AI",    "url": "https://spectrum.ieee.org/feeds/topic/artificial-intelligence.rss"},
    {"name": "ZDNET AI",            "url": "https://www.zdnet.com/topic/artificial-intelligence/rss.xml"},
]

# ── Helpers ───────────────────────────────────────────────────────────────────

def strip_html(text: str) -> str:
    """Remove HTML tags and collapse whitespace."""
    text = re.sub(r"<[^>]+>", " ", text or "")
    return re.sub(r"\s+", " ", text).strip()


def parse_date(entry) -> datetime | None:
    """Return a timezone-aware datetime from a feedparser entry, or None."""
    for attr in ("published_parsed", "updated_parsed"):
        t = getattr(entry, attr, None)
        if t:
            try:
                return datetime(*t[:6], tzinfo=timezone.utc)
            except Exception:
                pass
    return None


# ── News sources ──────────────────────────────────────────────────────────────

def get_rss_news(hours: int = 24) -> list[dict]:
    """Return articles published in the last *hours* hours from all RSS feeds."""
    cutoff = datetime.now(timezone.utc) - timedelta(hours=hours)
    articles: list[dict] = []

    for feed_info in RSS_FEEDS:
        try:
            feed = feedparser.parse(feed_info["url"])
            for entry in feed.entries:
                published = parse_date(entry)
                if published is None or published < cutoff:
                    continue

                summary = strip_html(
                    getattr(entry, "summary", "") or getattr(entry, "description", "")
                )

                articles.append(
                    {
                        "title": strip_html(entry.get("title", "No title"))[:150],
                        "url": entry.get("link", ""),
                        "source": feed_info["name"],
                        "published": published.strftime("%Y-%m-%d %H:%M UTC"),
                        "summary": summary[:300],
                        "type": "article",
                    }
                )
        except Exception as exc:
            print(f"[RSS] Error fetching {feed_info['name']}: {exc}", file=sys.stderr)

    return articles


def get_twitter_news(hours: int = 24) -> list[dict]:
    """Return recent AI-related tweets via Twitter API v2 (requires Bearer Token)."""
    if not TWITTER_BEARER_TOKEN:
        print("[Twitter] No bearer token — skipping Twitter search.")
        return []

    start_time = (
        datetime.now(timezone.utc) - timedelta(hours=hours)
    ).strftime("%Y-%m-%dT%H:%M:%SZ")

    # Focused query: major AI launches, model releases, announcements
    query = (
        "(#AI OR #MachineLearning OR #LLM OR #GenerativeAI OR #OpenAI OR #Anthropic "
        "OR #GoogleAI OR #HuggingFace OR #Mistral OR #Llama OR #Gemini OR #Claude) "
        "(launch OR release OR announce OR update OR breakthrough OR model) "
        "-is:retweet -is:reply lang:en has:links"
    )

    headers = {"Authorization": f"Bearer {TWITTER_BEARER_TOKEN}"}
    params = {
        "query": query,
        "start_time": start_time,
        "max_results": 50,
        "tweet.fields": "created_at,author_id,entities,text",
        "expansions": "author_id",
        "user.fields": "name,username",
    }

    try:
        resp = requests.get(
            "https://api.twitter.com/2/tweets/search/recent",
            headers=headers,
            params=params,
            timeout=30,
        )
        resp.raise_for_status()
        data = resp.json()

        users = {u["id"]: u for u in data.get("includes", {}).get("users", [])}
        tweets: list[dict] = []

        for tweet in data.get("data", []):
            author = users.get(tweet.get("author_id", ""), {})
            username = author.get("username", "unknown")

            # Prefer external links over t.co/twitter links
            ext_urls = [
                u["expanded_url"]
                for u in tweet.get("entities", {}).get("urls", [])
                if "twitter.com" not in u.get("expanded_url", "")
                and "x.com" not in u.get("expanded_url", "")
            ]
            url = ext_urls[0] if ext_urls else f"https://x.com/{username}/status/{tweet['id']}"

            # Clean tweet text (strip t.co links)
            text = re.sub(r"https://t\.co/\S+", "", tweet["text"]).strip()

            tweets.append(
                {
                    "title": text[:120] + ("…" if len(text) > 120 else ""),
                    "url": url,
                    "source": f"Twitter / @{username}",
                    "published": tweet.get("created_at", "")[:16].replace("T", " ") + " UTC",
                    "summary": text[:300],
                    "type": "tweet",
                }
            )

        print(f"[Twitter] Found {len(tweets)} tweets.")
        return tweets

    except Exception as exc:
        print(f"[Twitter] Error: {exc}", file=sys.stderr)
        return []


# ── Google Sheets ─────────────────────────────────────────────────────────────

def update_google_sheet(articles: list[dict]) -> str | None:
    """
    Write today's articles to a dated worksheet in the configured spreadsheet.
    Returns the URL of that worksheet, or None on failure / if not configured.
    """
    if not GOOGLE_SERVICE_ACCOUNT_JSON or not GOOGLE_SPREADSHEET_ID:
        print("[Sheets] Not configured — skipping Google Sheets update.")
        return None

    try:
        creds_dict = json.loads(GOOGLE_SERVICE_ACCOUNT_JSON)
        scopes = ["https://www.googleapis.com/auth/spreadsheets"]
        creds = Credentials.from_service_account_info(creds_dict, scopes=scopes)
        gc = gspread.authorize(creds)

        spreadsheet = gc.open_by_key(GOOGLE_SPREADSHEET_ID)
        today = datetime.now().strftime("%Y-%m-%d")
        sheet_name = f"AI News {today}"

        # Create or clear today's tab
        try:
            ws = spreadsheet.worksheet(sheet_name)
            ws.clear()
        except gspread.WorksheetNotFound:
            ws = spreadsheet.add_worksheet(title=sheet_name, rows=300, cols=6)

        # Header row
        rows = [["Date", "Title", "Source", "URL", "Summary", "Type"]]
        for a in articles:
            rows.append(
                [
                    a.get("published", ""),
                    a.get("title", ""),
                    a.get("source", ""),
                    a.get("url", ""),
                    a.get("summary", ""),
                    a.get("type", "article"),
                ]
            )

        ws.update(rows, "A1")

        # Bold the header
        ws.format("A1:F1", {"textFormat": {"bold": True}})

        sheet_url = (
            f"https://docs.google.com/spreadsheets/d/{GOOGLE_SPREADSHEET_ID}"
            f"/edit#gid={ws.id}"
        )
        print(f"[Sheets] Updated: {sheet_url}")
        return sheet_url

    except Exception as exc:
        print(f"[Sheets] Error: {exc}", file=sys.stderr)
        return None


# ── Slack ─────────────────────────────────────────────────────────────────────

def build_slack_blocks(articles: list[dict], sheet_url: str | None) -> list[dict]:
    """Build Slack Block Kit payload for the digest message."""
    today = datetime.now().strftime("%B %d, %Y")
    total = len(articles)
    top = articles[:12]

    blocks: list[dict] = [
        {
            "type": "header",
            "text": {"type": "plain_text", "text": f"AI News Digest — {today}", "emoji": True},
        },
        {
            "type": "section",
            "text": {
                "type": "mrkdwn",
                "text": (
                    f"*{total} AI updates* from the past 24 hours. "
                    "Top picks below — full list in the sheet."
                ),
            },
        },
        {"type": "divider"},
    ]

    for i, article in enumerate(top, 1):
        icon = ":bird:" if article.get("type") == "tweet" else ":newspaper:"
        summary = article.get("summary", "")
        summary_line = (summary[:160] + "…") if len(summary) > 160 else summary

        blocks.append(
            {
                "type": "section",
                "text": {
                    "type": "mrkdwn",
                    "text": (
                        f"{icon} *{i}. <{article['url']}|{article['title']}>*\n"
                        f"_{article['source']}_ · {article.get('published', '')[:16]}\n"
                        f"{summary_line}"
                    ),
                },
            }
        )

    blocks.append({"type": "divider"})

    if sheet_url:
        blocks.append(
            {
                "type": "section",
                "text": {
                    "type": "mrkdwn",
                    "text": f":bar_chart: *<{sheet_url}|Open Full Digest in Google Sheets>* — {total} items",
                },
            }
        )
    else:
        blocks.append(
            {
                "type": "section",
                "text": {
                    "type": "mrkdwn",
                    "text": f"_Showing top {len(top)} of {total} items. Configure Google Sheets to see all._",
                },
            }
        )

    blocks.append(
        {
            "type": "context",
            "elements": [
                {
                    "type": "mrkdwn",
                    "text": "Sources: TechCrunch · VentureBeat · The Verge · MIT TR · HuggingFace · Google AI · Wired · ArXiv · IEEE · ZDNET" + (" · Twitter/X" if TWITTER_BEARER_TOKEN else ""),
                }
            ],
        }
    )

    return blocks


def send_slack_message(articles: list[dict], sheet_url: str | None) -> None:
    if not SLACK_WEBHOOK_URL:
        print("[Slack] SLACK_WEBHOOK_URL not set — aborting.", file=sys.stderr)
        sys.exit(1)

    blocks = build_slack_blocks(articles, sheet_url)
    payload = {
        "text": f"AI News Digest — {datetime.now().strftime('%B %d, %Y')} ({len(articles)} updates)",
        "blocks": blocks,
    }

    resp = requests.post(SLACK_WEBHOOK_URL, json=payload, timeout=30)
    resp.raise_for_status()
    print(f"[Slack] Message sent successfully ({resp.status_code}).")


# ── Main ──────────────────────────────────────────────────────────────────────

def main() -> None:
    print("=" * 60)
    print(f"AI News Digest — {datetime.now().strftime('%Y-%m-%d %H:%M UTC')}")
    print("=" * 60)

    rss_articles = get_rss_news(hours=24)
    print(f"[RSS] Found {len(rss_articles)} articles.")

    twitter_articles = get_twitter_news(hours=24)

    all_articles = rss_articles + twitter_articles

    # Deduplicate by URL
    seen: set[str] = set()
    unique: list[dict] = []
    for a in all_articles:
        if a["url"] not in seen:
            seen.add(a["url"])
            unique.append(a)

    # Sort newest first
    unique.sort(key=lambda x: x.get("published", ""), reverse=True)
    print(f"[Total] {len(unique)} unique items after dedup.")

    if not unique:
        print("No articles found in the past 24 hours — sending a heads-up to Slack.")
        requests.post(
            SLACK_WEBHOOK_URL,
            json={"text": f"AI News Digest: No items found for {datetime.now().strftime('%Y-%m-%d')}. Check RSS feeds."},
            timeout=30,
        )
        return

    sheet_url = update_google_sheet(unique)
    send_slack_message(unique, sheet_url)

    print("Done.")


if __name__ == "__main__":
    main()
