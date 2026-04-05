import time
import tweepy

from config.settings import (
    TWITTER_API_KEY,
    TWITTER_API_SECRET,
    TWITTER_ACCESS_TOKEN,
    TWITTER_ACCESS_TOKEN_SECRET,
)
from src.content_generator import generate_content, log_post
from src.logger import logger

MAX_RETRIES = 3


def _get_client():
    return tweepy.Client(
        consumer_key=TWITTER_API_KEY,
        consumer_secret=TWITTER_API_SECRET,
        access_token=TWITTER_ACCESS_TOKEN,
        access_token_secret=TWITTER_ACCESS_TOKEN_SECRET,
    )


def post_tweet(text=None):
    """Generate content (if not provided) and post to Twitter/X."""
    if text is None:
        text = generate_content("twitter")
        if text is None:
            logger.error("Twitter: No content generated, skipping.")
            return False

    for attempt in range(1, MAX_RETRIES + 1):
        try:
            client = _get_client()
            response = client.create_tweet(text=text)
            tweet_id = response.data["id"]
            logger.info(f"Twitter: Posted tweet {tweet_id}")
            log_post("twitter", text, status="posted")
            return True
        except tweepy.TooManyRequests:
            wait = 60 * (2 ** attempt)
            logger.warning(f"Twitter: Rate limited. Retrying in {wait}s (attempt {attempt}/{MAX_RETRIES})")
            time.sleep(wait)
        except Exception as e:
            logger.error(f"Twitter: Post failed (attempt {attempt}/{MAX_RETRIES}): {e}")
            if attempt < MAX_RETRIES:
                time.sleep(5 * attempt)

    log_post("twitter", text, status="failed")
    return False
