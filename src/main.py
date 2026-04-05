"""Social Media Automation — Entry Point.

Usage:
    python -m src.main                  # Start the scheduler (runs continuously)
    python -m src.main --once           # Generate and post to all platforms once
    python -m src.main --once-linkedin  # Post to LinkedIn only (used by GitHub Actions)
    python -m src.main --once-twitter   # Post to Twitter only
    python -m src.main --dry-run        # Generate content without posting
"""

import argparse

from src.content_generator import generate_content
from src.twitter_client import post_tweet
from src.linkedin_client import post_to_linkedin
from src.scheduler import start_scheduler
from src.logger import logger


def run_once():
    """Generate and post to all platforms once."""
    logger.info("Running one-time post to all platforms...")
    post_tweet()
    post_to_linkedin()
    logger.info("One-time posting complete.")


def dry_run():
    """Generate content for all platforms without posting."""
    logger.info("=== DRY RUN — No posts will be published ===")

    print("\n--- Twitter ---")
    tweet = generate_content("twitter")
    if tweet:
        print(f"[{len(tweet)} chars]\n{tweet}\n")

    print("--- LinkedIn ---")
    li_post = generate_content("linkedin")
    if li_post:
        print(f"[{len(li_post)} chars]\n{li_post}\n")

    logger.info("Dry run complete.")


def main():
    parser = argparse.ArgumentParser(description="Social Media Automation")
    parser.add_argument("--once", action="store_true", help="Post to all platforms once and exit")
    parser.add_argument("--once-linkedin", action="store_true", help="Post to LinkedIn only")
    parser.add_argument("--once-twitter", action="store_true", help="Post to Twitter only")
    parser.add_argument("--dry-run", action="store_true", help="Generate content without posting")
    args = parser.parse_args()

    if args.dry_run:
        dry_run()
    elif args.once_linkedin:
        logger.info("Running one-time LinkedIn post...")
        post_to_linkedin()
        logger.info("LinkedIn posting complete.")
    elif args.once_twitter:
        logger.info("Running one-time Twitter post...")
        post_tweet()
        logger.info("Twitter posting complete.")
    elif args.once:
        run_once()
    else:
        start_scheduler()


if __name__ == "__main__":
    main()
