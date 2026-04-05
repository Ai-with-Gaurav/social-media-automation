"""LinkedIn OAuth 2.0 helper.

Run this module directly to complete the OAuth flow and get an access token:
    python -m src.linkedin_auth
"""

import http.server
import os
import threading
import urllib.parse
import webbrowser

import requests
from dotenv import set_key

from config.settings import LINKEDIN_CLIENT_ID, LINKEDIN_CLIENT_SECRET
from src.logger import logger

REDIRECT_URI = "http://localhost:3000/callback"
SCOPES = "openid profile w_member_social"
AUTH_URL = "https://www.linkedin.com/oauth/v2/authorization"
TOKEN_URL = "https://www.linkedin.com/oauth/v2/accessToken"

_auth_code = None


class _CallbackHandler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        global _auth_code
        query = urllib.parse.urlparse(self.path).query
        params = urllib.parse.parse_qs(query)

        if "code" in params:
            _auth_code = params["code"][0]
            self.send_response(200)
            self.send_header("Content-Type", "text/html")
            self.end_headers()
            self.wfile.write(b"<h2>Authorization successful! You can close this tab.</h2>")
            logger.info("LinkedIn: Authorization code received.")
        else:
            self.send_response(400)
            self.end_headers()
            self.wfile.write(b"<h2>Authorization failed. No code received.</h2>")
            logger.error(f"LinkedIn: OAuth callback missing code. Params: {params}")

    def log_message(self, format, *args):
        pass  # suppress default HTTP logs


def _exchange_code_for_token(code):
    resp = requests.post(TOKEN_URL, data={
        "grant_type": "authorization_code",
        "code": code,
        "redirect_uri": REDIRECT_URI,
        "client_id": LINKEDIN_CLIENT_ID,
        "client_secret": LINKEDIN_CLIENT_SECRET,
    })
    resp.raise_for_status()
    data = resp.json()

    # Extract user sub from id_token if present
    id_token = data.get("id_token")
    user_sub = None
    if id_token:
        import json
        import base64
        # Decode JWT payload (second segment)
        payload = id_token.split(".")[1]
        payload += "=" * (4 - len(payload) % 4)  # pad base64
        claims = json.loads(base64.urlsafe_b64decode(payload))
        user_sub = claims.get("sub")
        logger.info(f"LinkedIn: Extracted user sub from id_token: {user_sub}")

    return data["access_token"], data.get("expires_in"), user_sub


def run_oauth_flow():
    """Open browser for LinkedIn OAuth and return access token."""
    global _auth_code
    _auth_code = None

    auth_params = urllib.parse.urlencode({
        "response_type": "code",
        "client_id": LINKEDIN_CLIENT_ID,
        "redirect_uri": REDIRECT_URI,
        "scope": SCOPES,
    })
    full_url = f"{AUTH_URL}?{auth_params}"

    server = http.server.HTTPServer(("localhost", 3000), _CallbackHandler)
    server_thread = threading.Thread(target=server.handle_request, daemon=True)
    server_thread.start()

    print(f"\nOpening browser for LinkedIn authorization...")
    print(f"If browser doesn't open, visit:\n{full_url}\n")
    webbrowser.open(full_url)

    server_thread.join(timeout=120)
    server.server_close()

    if not _auth_code:
        logger.error("LinkedIn: No authorization code received within timeout.")
        return None

    access_token, expires_in, user_sub = _exchange_code_for_token(_auth_code)
    logger.info(f"LinkedIn: Access token obtained (expires in {expires_in}s)")

    env_path = os.path.join(os.path.dirname(__file__), "..", ".env")
    set_key(env_path, "LINKEDIN_ACCESS_TOKEN", access_token)
    if user_sub:
        set_key(env_path, "LINKEDIN_USER_SUB", user_sub)
    logger.info("LinkedIn: Access token saved to .env")

    return access_token


if __name__ == "__main__":
    token = run_oauth_flow()
    if token:
        print(f"\nAccess token saved to .env successfully!")
        print(f"Token (first 20 chars): {token[:20]}...")
    else:
        print("\nFailed to obtain access token.")
