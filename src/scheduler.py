from apscheduler.schedulers.blocking import BlockingScheduler
from apscheduler.triggers.cron import CronTrigger

from config.settings import TWITTER_SCHEDULE, LINKEDIN_SCHEDULE
from src.twitter_client import post_tweet
from src.linkedin_client import post_to_linkedin
from src.logger import logger


def create_scheduler():
    """Create and configure the APScheduler with all posting jobs."""
    scheduler = BlockingScheduler(timezone="UTC")

    for i, slot in enumerate(TWITTER_SCHEDULE):
        scheduler.add_job(
            post_tweet,
            trigger=CronTrigger(hour=slot["hour"], minute=slot["minute"]),
            id=f"twitter_{i}",
            name=f"Twitter post at {slot['hour']:02d}:{slot['minute']:02d} UTC",
            misfire_grace_time=300,
        )
        logger.info(f"Scheduled Twitter post at {slot['hour']:02d}:{slot['minute']:02d} UTC")

    for i, slot in enumerate(LINKEDIN_SCHEDULE):
        scheduler.add_job(
            post_to_linkedin,
            trigger=CronTrigger(hour=slot["hour"], minute=slot["minute"]),
            id=f"linkedin_{i}",
            name=f"LinkedIn post at {slot['hour']:02d}:{slot['minute']:02d} UTC",
            misfire_grace_time=300,
        )
        logger.info(f"Scheduled LinkedIn post at {slot['hour']:02d}:{slot['minute']:02d} UTC")

    return scheduler


def start_scheduler():
    """Start the blocking scheduler."""
    scheduler = create_scheduler()
    logger.info("Scheduler started. Press Ctrl+C to stop.")
    try:
        scheduler.start()
    except (KeyboardInterrupt, SystemExit):
        logger.info("Scheduler stopped.")
