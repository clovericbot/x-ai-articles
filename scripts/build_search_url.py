#!/usr/bin/env python3
"""Build X advanced search URL for AI long-form content.

Usage:
    python3 build_search_url.py                    # Yesterday's articles
    python3 build_search_url.py 2026-03-17         # Specific date
    python3 build_search_url.py 2026-03-15 2026-03-18  # Date range
    python3 build_search_url.py --min-faves 500    # Custom threshold
"""

import sys
import urllib.parse
from datetime import datetime, timedelta

def build_url(since=None, until=None, min_faves=200, extra_keywords=None):
    today = datetime.now()
    if since is None:
        since = (today - timedelta(days=1)).strftime("%Y-%m-%d")
    if until is None:
        until = today.strftime("%Y-%m-%d")

    # Core AI keywords
    ai_keywords = [
        "AI", "LLM", "AGI", "Claude", "GPT", "OpenAI",
        "Anthropic", '"coding agent"', '"AI agent"'
    ]

    # Long-form content indicators
    content_indicators = [
        "thread", "🧵", "article", '"deep dive"',
        '"here\'s what"', '"lessons"', '"breakdown"',
        '"tutorial"', '"guide"', '"wrote about"', '"published"'
    ]

    if extra_keywords:
        ai_keywords.extend(extra_keywords)

    query_parts = [
        "(" + " OR ".join(ai_keywords) + ")",
        "(" + " OR ".join(content_indicators) + ")",
        f"min_faves:{min_faves}",
        f"since:{since}",
        f"until:{until}",
    ]

    query = " ".join(query_parts)
    encoded = urllib.parse.quote(query)
    url = f"https://x.com/search?q={encoded}&src=typed_query&f=top"

    print(f"Query: {query}")
    print(f"URL: {url}")
    return url


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    flags = {a.split("=")[0]: a.split("=")[1] for a in sys.argv[1:] if a.startswith("--") and "=" in a}

    since = args[0] if len(args) > 0 else None
    until = args[1] if len(args) > 1 else None
    min_faves = int(flags.get("--min-faves", 200))

    build_url(since=since, until=until, min_faves=min_faves)
