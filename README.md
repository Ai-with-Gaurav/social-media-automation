<div align="center">

# <img src="https://img.shields.io/badge/AI-Social%20Media%20Automation-00D4AA?style=for-the-badge&logo=robot&logoColor=white" alt="AI Social Media Automation" />

<img src="https://img.shields.io/badge/Python-3.12-3776AB?style=flat-square&logo=python&logoColor=white" /> <img src="https://img.shields.io/badge/OpenAI-GPT--4o-412991?style=flat-square&logo=openai&logoColor=white" /> <img src="https://img.shields.io/badge/DALL--E%203-Image%20Gen-FF6F00?style=flat-square&logo=openai&logoColor=white" /> <img src="https://img.shields.io/badge/LinkedIn-API-0A66C2?style=flat-square&logo=linkedin&logoColor=white" /> <img src="https://img.shields.io/badge/Twitter/X-API-000000?style=flat-square&logo=x&logoColor=white" /> <img src="https://img.shields.io/badge/GitHub%20Actions-Scheduled-2088FF?style=flat-square&logo=githubactions&logoColor=white" />

**Fully automated AI-powered social media posting system that generates content + realistic images and publishes to LinkedIn & Twitter/X on a schedule.**

---

</div>

## <img src="https://img.shields.io/badge/-Features-0A66C2?style=flat-square" />

- **AI Content Generation** — GPT-4o generates unique, platform-tailored posts about AI solution services
- **AI Image Generation** — DALL-E 3 creates realistic, photographic images for each post
- **LinkedIn Auto-Posting** — Publishes posts with images via LinkedIn API
- **Twitter/X Auto-Posting** — Posts tweets via Twitter API v2
- **Smart Scheduling** — APScheduler-based cron jobs or GitHub Actions for 24/7 operation
- **Duplicate Prevention** — Tracks post history to ensure unique content every time
- **Retry with Backoff** — Failed posts retry up to 3 times with exponential backoff
- **Dry Run Mode** — Preview generated content without publishing

---

## <img src="https://img.shields.io/badge/-Project%20Structure-00D4AA?style=flat-square" />

```
social-automation/
├── .github/
│   └── workflows/
│       └── post-linkedin.yml   # GitHub Actions auto-scheduler
├── config/
│   └── settings.py             # Topics, schedule, tone, prompts
├── src/
│   ├── main.py                 # Entry point (CLI with multiple modes)
│   ├── content_generator.py    # GPT-4o content + DALL-E 3 image generation
│   ├── twitter_client.py       # Twitter/X posting with retry logic
│   ├── linkedin_client.py      # LinkedIn posting with image upload
│   ├── linkedin_auth.py        # One-click LinkedIn OAuth 2.0 flow
│   ├── scheduler.py            # APScheduler cron jobs
│   └── logger.py               # File + console logging
├── content/
│   ├── posts.json              # Post history (auto-managed)
│   └── images/                 # Generated images stored here
├── logs/
│   └── app.log                 # Runtime logs
├── .env                        # API keys (never committed)
├── .gitignore
├── requirements.txt
├── CLAUDE.md
└── README.md
```

---

## <img src="https://img.shields.io/badge/-Quick%20Start-FF6F00?style=flat-square" />

### 1. Clone the Repository

```bash
git clone https://github.com/Ai-with-Gaurav/social-media-automation.git
cd social-media-automation
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure API Keys

Create a `.env` file in the root directory:

```env
OPENAI_API_KEY=your-openai-api-key
OPENAI_BASE_URL=https://api.euron.one/api/v1/euri

TWITTER_API_KEY=your-twitter-api-key
TWITTER_API_SECRET=your-twitter-api-secret
TWITTER_ACCESS_TOKEN=your-twitter-access-token
TWITTER_ACCESS_TOKEN_SECRET=your-twitter-access-token-secret

LINKEDIN_CLIENT_ID=your-linkedin-client-id
LINKEDIN_CLIENT_SECRET=your-linkedin-client-secret
LINKEDIN_ACCESS_TOKEN=
LINKEDIN_USER_SUB=
```

### 4. LinkedIn OAuth Setup (First Time)

```bash
python -m src.linkedin_auth
```

> This opens your browser, you authorize the app, and the access token + user ID are saved to `.env` automatically.

---

## <img src="https://img.shields.io/badge/-Usage-3776AB?style=flat-square" />

### Run Modes

| Command | Description |
|---|---|
| `python -m src.main` | Start the auto-scheduler (runs 24/7) |
| `python -m src.main --once` | Post to all platforms once and exit |
| `python -m src.main --once-linkedin` | Post to LinkedIn only |
| `python -m src.main --once-twitter` | Post to Twitter/X only |
| `python -m src.main --dry-run` | Preview AI-generated content without posting |

### Example: Dry Run

```bash
python -m src.main --dry-run
```

```
--- LinkedIn ---
[463 chars]
AI agents are transforming how businesses operate...

--- Twitter ---
[267 chars]
AI-powered automation is cutting operational costs by 40%...
```

---

## <img src="https://img.shields.io/badge/-GitHub%20Actions%20(24/7%20Auto--Posting)-2088FF?style=flat-square" />

The project includes a GitHub Actions workflow for **fully automated 24/7 posting** — no server needed.

### Schedule

| Platform | Time (GMT+8) | UTC | Frequency |
|---|---|---|---|
| LinkedIn | 10:00 AM | 02:00 UTC | Daily |
| LinkedIn | 6:00 PM | 10:00 UTC | Daily |

### Setup

1. Push the repo to GitHub

2. Go to **Settings** > **Secrets and variables** > **Actions**

3. Add these **Repository Secrets**:

| Secret Name | Value |
|---|---|
| `OPENAI_API_KEY` | Your OpenAI / Euri API key |
| `OPENAI_BASE_URL` | `https://api.euron.one/api/v1/euri` |
| `LINKEDIN_ACCESS_TOKEN` | Your LinkedIn OAuth token |
| `LINKEDIN_USER_SUB` | Your LinkedIn user sub ID |

4. GitHub Actions will automatically post at the scheduled times

5. You can also **trigger manually**: Actions tab > "Auto Post to LinkedIn" > "Run workflow"

---

## <img src="https://img.shields.io/badge/-Content%20Configuration-412991?style=flat-square" />

All content settings are in `config/settings.py`:

### Topics (AI Solution Services)

```python
TOPICS = [
    "AI-powered automation solutions for businesses",
    "Custom AI chatbots and virtual assistants for customer support",
    "AI-driven data analytics and business intelligence services",
    "AI solutions for healthcare, finance, and retail industries",
    "AI integration services — LLMs, computer vision, and NLP",
    "AI consulting and strategy for digital transformation",
    "Building AI agents and workflow automation for companies",
]
```

### Post Rules

| Platform | Max Length | Image | Hashtags |
|---|---|---|---|
| LinkedIn | 500 chars | Realistic AI-generated (DALL-E 3) | 2-3 |
| Twitter/X | 280 chars | N/A | 2-3 |

### Tone

```
Professional yet engaging
```

---

## <img src="https://img.shields.io/badge/-API%20Rate%20Limits-DC3545?style=flat-square" />

| Platform | Limit |
|---|---|
| **Twitter/X** | 50 tweets / 24 hours (free tier) |
| **LinkedIn** | 100 posts / day |
| **OpenAI** | Depends on your plan |

---

## <img src="https://img.shields.io/badge/-LinkedIn%20OAuth%202.0-0A66C2?style=flat-square" />

### Prerequisites

1. Create an app at [LinkedIn Developer Portal](https://www.linkedin.com/developers/)
2. Add these products to your app:
   - **Sign In with LinkedIn using OpenID Connect**
   - **Share on LinkedIn**
3. Add redirect URL: `http://localhost:3000/callback`
4. Run: `python -m src.linkedin_auth`

### Token Expiry

- Access token expires every **2 months** (5,184,000 seconds)
- Re-run `python -m src.linkedin_auth` to refresh
- Update the `LINKEDIN_ACCESS_TOKEN` secret in GitHub Actions after refresh

---

## <img src="https://img.shields.io/badge/-Twitter%20/X%20Setup-000000?style=flat-square" />

1. Create a developer account at [developer.x.com](https://developer.x.com)
2. Create a Project and App
3. Enable **Read and Write** permissions
4. Get your API keys and add them to `.env`

---

## <img src="https://img.shields.io/badge/-Tech%20Stack-00D4AA?style=flat-square" />

| Component | Technology |
|---|---|
| Language | Python 3.12 |
| AI Content | OpenAI GPT-4o |
| AI Images | DALL-E 3 |
| Twitter API | Tweepy (v2) |
| LinkedIn API | REST API + OAuth 2.0 |
| Scheduler | APScheduler |
| CI/CD | GitHub Actions |
| Environment | python-dotenv |

---

## <img src="https://img.shields.io/badge/-License-333333?style=flat-square" />

This project is for personal/educational use. Ensure compliance with LinkedIn and Twitter/X API terms of service.

---

<div align="center">

**Built with AI** | <img src="https://img.shields.io/badge/Powered%20by-GPT--4o%20%2B%20DALL--E%203-412991?style=flat-square&logo=openai&logoColor=white" />

</div>
