import json
import os
import random
from datetime import datetime, timezone

from openai import OpenAI

from config.settings import (
    OPENAI_API_KEY,
    OPENAI_BASE_URL,
    OPENAI_MODEL,
    TOPICS,
    TWITTER_SYSTEM_PROMPT,
    LINKEDIN_SYSTEM_PROMPT,
    POSTS_FILE,
)
from src.logger import logger

client = OpenAI(api_key=OPENAI_API_KEY, base_url=OPENAI_BASE_URL)

IMAGES_DIR = os.path.join(os.path.dirname(__file__), "..", "content", "images")
os.makedirs(IMAGES_DIR, exist_ok=True)


def _load_post_history():
    os.makedirs(os.path.dirname(POSTS_FILE), exist_ok=True)
    if not os.path.exists(POSTS_FILE):
        return []
    with open(POSTS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def _save_post(post_entry):
    history = _load_post_history()
    history.append(post_entry)
    with open(POSTS_FILE, "w", encoding="utf-8") as f:
        json.dump(history, f, indent=2, ensure_ascii=False)


def _get_recent_posts(platform, count=20):
    history = _load_post_history()
    platform_posts = [p for p in history if p.get("platform") == platform]
    return [p["text"] for p in platform_posts[-count:]]


def generate_content(platform):
    """Generate a unique post for the given platform ('twitter' or 'linkedin')."""
    topic = random.choice(TOPICS)
    recent = _get_recent_posts(platform)

    system_prompt = TWITTER_SYSTEM_PROMPT if platform == "twitter" else LINKEDIN_SYSTEM_PROMPT

    user_prompt = f"Write a post about: {topic}"
    if recent:
        recent_sample = recent[-5:]
        user_prompt += (
            "\n\nAvoid repeating these recent posts:\n"
            + "\n".join(f"- {p[:100]}..." for p in recent_sample)
        )

    try:
        response = client.chat.completions.create(
            model=OPENAI_MODEL,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            max_tokens=200 if platform == "linkedin" else 100,
            temperature=0.8,
        )
        content = response.choices[0].message.content.strip()

        if platform == "twitter" and len(content) > 280:
            content = content[:277] + "..."
        elif platform == "linkedin" and len(content) > 500:
            content = content[:497] + "..."

        logger.info(f"Generated {platform} content ({len(content)} chars): {content[:80]}...")
        return content

    except Exception as e:
        logger.error(f"Content generation failed for {platform}: {e}")
        return None


def generate_image(post_text):
    """Generate an image for a post using DALL-E and save locally."""
    prompt = (
        f"A realistic, high-quality photograph related to this AI topic: "
        f"{post_text[:200]}. "
        f"Photorealistic style, real-world setting with people or technology in use, "
        f"natural lighting, shot on a professional DSLR camera. "
        f"No text, no graphics, no illustrations, no digital art."
    )
    try:
        response = client.images.generate(
            model="dall-e-3",
            prompt=prompt,
            size="1024x1024",
            quality="standard",
            n=1,
        )
        image_url = response.data[0].url

        # Download the image
        import requests
        img_response = requests.get(image_url)
        img_response.raise_for_status()

        filename = f"post_{datetime.now(timezone.utc).strftime('%Y%m%d_%H%M%S')}.png"
        filepath = os.path.join(IMAGES_DIR, filename)
        with open(filepath, "wb") as f:
            f.write(img_response.content)

        logger.info(f"Generated image: {filepath}")
        return filepath

    except Exception as e:
        logger.error(f"Image generation failed: {e}")
        return None


def log_post(platform, text, status="posted", image_path=None):
    """Save a posted entry to history."""
    entry = {
        "platform": platform,
        "text": text,
        "status": status,
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }
    if image_path:
        entry["image"] = image_path
    _save_post(entry)
