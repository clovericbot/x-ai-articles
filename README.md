# x-ai-articles

An OpenClaw skill that scrapes high-quality AI long-form articles and threads from X (Twitter).

## What it does

- Searches X for popular AI-related threads, articles, deep dives, tutorials, and breakdowns
- Filters for substantive long-form content (not one-liners or memes)
- Generates a curated daily digest sorted by engagement
- Delivers via Telegram/Discord or any OpenClaw channel

## Requirements

- [OpenClaw](https://github.com/openclaw/openclaw) with browser access
- An active X/Twitter login session in the OpenClaw browser (profile=openclaw)

## Installation

```bash
# Copy to your OpenClaw skills directory
cp -r x-ai-articles ~/.openclaw/skills/
```

Or install the `.skill` package via OpenClaw.

## Usage

Ask your OpenClaw agent:
- "帮我抓一下X上的AI长文"
- "Show me today's top AI threads on X"
- "X AI articles daily digest"

## Search Parameters

| Parameter | Default | Description |
|-----------|---------|-------------|
| Keywords | AI, LLM, AGI, Claude, GPT, OpenAI, Anthropic | Core search terms |
| min_faves | 200 | Minimum likes threshold |
| Time range | Past 24 hours | Adjustable for weekly digests |
| Content type | Threads, articles, deep dives, tutorials | Filtered for quality |

## Helper Script

```bash
# Generate search URL for yesterday
python3 scripts/build_search_url.py

# Specific date
python3 scripts/build_search_url.py 2026-03-17

# Date range with custom threshold
python3 scripts/build_search_url.py 2026-03-15 2026-03-18 --min-faves=500
```

## License

MIT
