# Social Media Automation Project

## Overview
Automated social media posting system that generates AI content (via OpenAI) and auto-posts to **Twitter/X** and **LinkedIn** on a schedule.

## Tech Stack
- **Language**: Python 3.12
- **AI Content Generation**: OpenAI API (GPT-4)
- **Twitter/X API**: `tweepy` library (v2 API)
- **LinkedIn API**: REST API with OAuth 2.0
- **Scheduler**: `APScheduler` (cron-based)
- **Environment Variables**: `python-dotenv`

## Project Structure
```
social-automation/
├── CLAUDE.md                # Project guidelines
├── .env                     # API keys (NEVER commit)
├── .gitignore
├── requirements.txt
├── config/
│   └── settings.py          # App config (topics, schedule, tone)
├── src/
│   ├── __init__.py
│   ├── main.py              # Entry point, scheduler setup
│   ├── content_generator.py # OpenAI-powered content creation
│   ├── twitter_client.py    # Twitter/X posting logic
│   ├── linkedin_client.py   # LinkedIn posting logic
│   ├── linkedin_auth.py     # LinkedIn OAuth 2.0 helper
│   ├── scheduler.py         # APScheduler cron jobs
│   └── logger.py            # Logging setup
├── content/
│   └── posts.json           # Post history & queue
└── logs/
    └── app.log              # Execution logs
```

## Environment Variables (.env)
```
OPENAI_API_KEY=sk-...
TWITTER_API_KEY=...
TWITTER_API_SECRET=...
TWITTER_ACCESS_TOKEN=...
TWITTER_ACCESS_TOKEN_SECRET=...
LINKEDIN_CLIENT_ID=...
LINKEDIN_CLIENT_SECRET=...
LINKEDIN_ACCESS_TOKEN=...
```

## API Rate Limits
- **Twitter/X**: 50 tweets per 24 hours (v2 free tier)
- **LinkedIn**: 100 posts per day
- **OpenAI**: Depends on tier — respect token limits

## LinkedIn OAuth 2.0
- Access token expires every **2 months** (5,184,000 seconds)
- Use `src/linkedin_auth.py` to refresh tokens
- Redirect URL: `http://localhost:3000/callback`
- Required scopes: `openid`, `profile`, `w_member_social`

## Content Generation Rules
- Twitter: Max 280 characters, concise, hashtags (2-3 max)
- LinkedIn: 500-1500 characters, professional tone, can include line breaks
- Never generate harmful, misleading, or spammy content
- Each post must be unique — check against `content/posts.json` history

## Commands
```bash
# Install dependencies
pip install -r requirements.txt

# Run LinkedIn OAuth setup (first time only)
python -m src.linkedin_auth

# Start the scheduler (runs continuously)
python -m src.main

# Generate and post once (manual trigger)
python -m src.main --once

# Test content generation without posting
python -m src.main --dry-run
```

## Key Design Decisions
- Posts are logged to `content/posts.json` to prevent duplicates
- Failed posts are retried up to 3 times with exponential backoff
- Scheduler uses UTC timezone for consistency
- Content is platform-tailored: short for Twitter, long-form for LinkedIn
- All API calls have error handling and logging

## Development Guidelines
- Never commit `.env` or any file containing API keys
- Test with `--dry-run` before enabling live posting
- Keep content/posts.json backed up — it's the post history
- Monitor `logs/app.log` for errors and rate limit warnings
- When modifying content generation prompts, test output quality first

## Posting Schedule (Default)
- **Twitter**: 3 posts/day — 9:00 AM, 1:00 PM, 6:00 PM UTC
- **LinkedIn**: 1 post/day — 10:00 AM UTC
- Configurable in `config/settings.py`

## Topics (Configurable)
Default topics for AI content generation:
- AI & Machine Learning trends
- Software development tips
- Tech industry news
- Programming best practices
- Developer productivity
