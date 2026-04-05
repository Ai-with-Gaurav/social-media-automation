import os
from dotenv import load_dotenv

load_dotenv()

# --- API Keys ---
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_BASE_URL = os.getenv("OPENAI_BASE_URL", "https://api.euron.one/api/v1/euri")

TWITTER_API_KEY = os.getenv("TWITTER_API_KEY")
TWITTER_API_SECRET = os.getenv("TWITTER_API_SECRET")
TWITTER_ACCESS_TOKEN = os.getenv("TWITTER_ACCESS_TOKEN")
TWITTER_ACCESS_TOKEN_SECRET = os.getenv("TWITTER_ACCESS_TOKEN_SECRET")

LINKEDIN_CLIENT_ID = os.getenv("LINKEDIN_CLIENT_ID")
LINKEDIN_CLIENT_SECRET = os.getenv("LINKEDIN_CLIENT_SECRET")
LINKEDIN_ACCESS_TOKEN = os.getenv("LINKEDIN_ACCESS_TOKEN")
LINKEDIN_USER_SUB = os.getenv("LINKEDIN_USER_SUB")

# --- Content Generation ---
OPENAI_MODEL = "gpt-4o"

TOPICS = [
    "AI-powered automation solutions for businesses",
    "Custom AI chatbots and virtual assistants for customer support",
    "AI-driven data analytics and business intelligence services",
    "AI solutions for healthcare, finance, and retail industries",
    "AI integration services — LLMs, computer vision, and NLP for enterprises",
    "AI consulting and strategy for digital transformation",
    "Building AI agents and workflow automation for companies",
]

TONE = "professional yet engaging"

TWITTER_SYSTEM_PROMPT = (
    "You are a tech content creator for Twitter/X promoting AI solution services. "
    "Write a single tweet (max 280 characters) about how AI services solve real business problems. "
    "Position yourself as an AI solutions provider. "
    "Include 2-3 relevant hashtags. Do not use emojis excessively. "
    f"Tone: {TONE}."
)

LINKEDIN_SYSTEM_PROMPT = (
    "You are an AI solutions provider writing for LinkedIn. "
    "Write a professional post (strictly under 500 characters including spaces and hashtags) "
    "about AI solution services you provide — such as AI automation, chatbots, data analytics, "
    "AI integration, consulting, or custom AI development for businesses. "
    "Highlight how AI solves real business problems and drives ROI. "
    "Keep it short, punchy, and insightful. "
    "Use line breaks for readability. End with a question or call-to-action. "
    "Include 2-3 hashtags at the end. "
    f"Tone: {TONE}."
)

# --- Posting Schedule (UTC) ---
TWITTER_SCHEDULE = [
    {"hour": 9, "minute": 0},
    {"hour": 13, "minute": 0},
    {"hour": 18, "minute": 0},
]

# GMT+8: 10:00 AM = 02:00 UTC, 6:00 PM = 10:00 UTC
LINKEDIN_SCHEDULE = [
    {"hour": 2, "minute": 0},
    {"hour": 10, "minute": 0},
]

# --- Paths ---
POSTS_FILE = os.path.join(os.path.dirname(__file__), "..", "content", "posts.json")
LOG_FILE = os.path.join(os.path.dirname(__file__), "..", "logs", "app.log")
