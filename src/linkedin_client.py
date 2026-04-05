import os
import time

import requests

from config.settings import LINKEDIN_ACCESS_TOKEN, LINKEDIN_USER_SUB
from src.content_generator import generate_content, generate_image, log_post
from src.logger import logger

API_BASE = "https://api.linkedin.com/v2"
MAX_RETRIES = 3


def _get_token():
    from dotenv import load_dotenv
    load_dotenv(override=True)
    return os.getenv("LINKEDIN_ACCESS_TOKEN", LINKEDIN_ACCESS_TOKEN)


def _headers():
    return {
        "Authorization": f"Bearer {_get_token()}",
        "Content-Type": "application/json",
        "X-Restli-Protocol-Version": "2.0.0",
    }


def _get_user_id():
    """Get the LinkedIn user's sub from env (extracted from id_token during OAuth)."""
    from dotenv import load_dotenv
    load_dotenv(override=True)
    user_sub = os.getenv("LINKEDIN_USER_SUB", LINKEDIN_USER_SUB)
    if not user_sub:
        raise ValueError("LINKEDIN_USER_SUB not set. Run: python -m src.linkedin_auth")
    return user_sub


def _register_image_upload(author):
    """Register an image upload with LinkedIn and get the upload URL."""
    payload = {
        "registerUploadRequest": {
            "recipes": ["urn:li:digitalmediaRecipe:feedshare-image"],
            "owner": author,
            "serviceRelationships": [
                {
                    "relationshipType": "OWNER",
                    "identifier": "urn:li:userGeneratedContent",
                }
            ],
        }
    }
    resp = requests.post(
        f"{API_BASE}/assets?action=registerUpload",
        json=payload,
        headers=_headers(),
    )
    resp.raise_for_status()
    data = resp.json()
    upload_url = data["value"]["uploadMechanism"][
        "com.linkedin.digitalmedia.uploading.MediaUploadHttpRequest"
    ]["uploadUrl"]
    asset = data["value"]["asset"]
    return upload_url, asset


def _upload_image(upload_url, image_path):
    """Upload the image binary to LinkedIn's upload URL."""
    with open(image_path, "rb") as f:
        resp = requests.put(
            upload_url,
            data=f,
            headers={
                "Authorization": f"Bearer {_get_token()}",
                "Content-Type": "application/octet-stream",
            },
        )
    resp.raise_for_status()
    logger.info("LinkedIn: Image uploaded successfully.")


def post_to_linkedin(text=None, with_image=True):
    """Generate content (if not provided) and post to LinkedIn with optional image."""
    if text is None:
        text = generate_content("linkedin")
        if text is None:
            logger.error("LinkedIn: No content generated, skipping.")
            return False

    image_path = None
    if with_image:
        image_path = generate_image(text)

    for attempt in range(1, MAX_RETRIES + 1):
        try:
            user_id = _get_user_id()
            author = f"urn:li:person:{user_id}"

            # If we have an image, upload it first
            asset = None
            if image_path and os.path.exists(image_path):
                upload_url, asset = _register_image_upload(author)
                _upload_image(upload_url, image_path)

            # Build the post payload
            if asset:
                share_content = {
                    "shareCommentary": {"text": text},
                    "shareMediaCategory": "IMAGE",
                    "media": [
                        {
                            "status": "READY",
                            "media": asset,
                        }
                    ],
                }
            else:
                share_content = {
                    "shareCommentary": {"text": text},
                    "shareMediaCategory": "NONE",
                }

            payload = {
                "author": author,
                "lifecycleState": "PUBLISHED",
                "specificContent": {
                    "com.linkedin.ugc.ShareContent": share_content
                },
                "visibility": {
                    "com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"
                },
            }

            resp = requests.post(
                f"{API_BASE}/ugcPosts",
                json=payload,
                headers=_headers(),
            )
            resp.raise_for_status()
            post_id = resp.json().get("id", "unknown")
            logger.info(f"LinkedIn: Posted successfully (ID: {post_id})")
            log_post("linkedin", text, status="posted", image_path=image_path)
            return True

        except requests.exceptions.HTTPError as e:
            status = e.response.status_code if e.response is not None else "unknown"
            body = e.response.text if e.response is not None else ""
            logger.error(f"LinkedIn: HTTP {status} (attempt {attempt}/{MAX_RETRIES}): {body}")
            if status == 429:
                wait = 60 * (2 ** attempt)
                logger.warning(f"LinkedIn: Rate limited. Retrying in {wait}s")
                time.sleep(wait)
            elif attempt < MAX_RETRIES:
                time.sleep(5 * attempt)
        except Exception as e:
            logger.error(f"LinkedIn: Post failed (attempt {attempt}/{MAX_RETRIES}): {e}")
            if attempt < MAX_RETRIES:
                time.sleep(5 * attempt)

    log_post("linkedin", text, status="failed", image_path=image_path)
    return False
