"""YouTube Data API v3: sign-in for our own Google project, and uploads.

https://developers.google.com/youtube/data/guides/auth/installed-apps
https://developers.google.com/youtube/data/guides/using_resumable_upload_protocol
"""
import base64
import hashlib
import json
import re
import secrets
import time
import urllib.parse
from datetime import datetime, timezone
from pathlib import Path

from posting_app import net

AUTH_URL = "https://accounts.google.com/o/oauth2/v2/auth"
TOKEN_URL = "https://oauth2.googleapis.com/token"
CHANNELS_URL = "https://www.googleapis.com/youtube/v3/channels"
UPLOAD_URL = "https://www.googleapis.com/upload/youtube/v3/videos"
# Upload, plus read access so the app can show which channel was connected.
SCOPES = (
    "https://www.googleapis.com/auth/youtube.upload "
    "https://www.googleapis.com/auth/youtube.readonly"
)
UPLOAD_HOST = "www.googleapis.com"
RETRY_STATUSES = {500, 502, 503, 504}
MAX_ATTEMPTS = 6


def read_client_file(text: str) -> tuple[str, str]:
    try:
        data = json.loads(text)
    except ValueError:
        data = None
    if isinstance(data, dict) and "web" in data:
        raise ValueError(
            "This key is for a website. In Google, create a new client and pick "
            "'Desktop app' as the type."
        )
    client = data.get("installed") if isinstance(data, dict) else None
    if not isinstance(client, dict) or not client.get("client_id"):
        raise ValueError("This is not the key file that Google gives you for a desktop app.")
    return str(client["client_id"]), str(client.get("client_secret", ""))


def begin_sign_in(client_id: str, redirect_uri: str) -> tuple[str, str, str]:
    """Return the Google page to open, plus the state and verifier to keep."""
    state = secrets.token_urlsafe(24)
    verifier = secrets.token_urlsafe(64)
    challenge = base64.urlsafe_b64encode(hashlib.sha256(verifier.encode()).digest())
    query = {
        "client_id": client_id,
        "redirect_uri": redirect_uri,
        "response_type": "code",
        "scope": SCOPES,
        "code_challenge": challenge.rstrip(b"=").decode(),
        "code_challenge_method": "S256",
        "state": state,
        "access_type": "offline",
        "prompt": "consent select_account",
    }
    return f"{AUTH_URL}?{urllib.parse.urlencode(query)}", state, verifier


def finish_sign_in(client: dict, code: str, verifier: str, redirect_uri: str) -> dict:
    tokens = net.call_json(
        "POST",
        TOKEN_URL,
        form={
            "client_id": client["id"],
            "client_secret": client["secret"],
            "code": code,
            "code_verifier": verifier,
            "grant_type": "authorization_code",
            "redirect_uri": redirect_uri,
        },
    )
    granted = set(str(tokens.get("scope", "")).split())
    if not set(SCOPES.split()) <= granted:
        raise net.ApiError("Google did not give both permissions. Connect again and tick every box.")
    if not tokens.get("refresh_token"):
        raise net.ApiError("Google did not send a lasting key. Please connect again.")
    channels = net.call_json(
        "GET",
        CHANNELS_URL,
        query={"part": "snippet", "mine": "true"},
        headers={"Authorization": f"Bearer {tokens['access_token']}"},
    ).get("items")
    if not channels:
        raise net.ApiError("That Google account has no YouTube channel.")
    return {
        "id": f"youtube:{channels[0]['id']}",
        "platform": "youtube",
        "name": channels[0]["snippet"]["title"],
        "refresh_token": tokens["refresh_token"],
    }


def _access_token(client: dict, account: dict) -> str:
    try:
        tokens = net.call_json(
            "POST",
            TOKEN_URL,
            form={
                "client_id": client["id"],
                "client_secret": client["secret"],
                "refresh_token": account["refresh_token"],
                "grant_type": "refresh_token",
            },
        )
        return tokens["access_token"]
    except net.ApiError as error:
        if error.code == "invalid_grant":
            raise net.ApiError(
                "Google ended this connection. Press Connect a YouTube channel to renew it."
            ) from None
        raise
    except net.ConnectionLost as error:
        # Nothing has been uploaded yet, so this is safe to try again.
        raise net.ApiError(str(error)) from None


def check_text(title: str, description: str):
    if not title.strip():
        raise ValueError("Add a title first.")
    if len(title) > 100:
        raise ValueError(f"YouTube titles can have 100 characters. This one has {len(title)}.")
    if len(description.encode()) > 5000:
        raise ValueError("That description is too long for YouTube.")
    if re.search("[<>]", title + description):
        raise ValueError("YouTube does not allow the < and > signs in titles or descriptions.")


def upload(client, account, video: Path, details: dict, sleep=time.sleep) -> dict:
    """Upload one video. Raises ConnectionLost only if it may have arrived."""
    size = video.stat().st_size
    authorization = {"Authorization": f"Bearer {_access_token(client, account)}"}
    status = {
        "privacyStatus": "public",
        "selfDeclaredMadeForKids": bool(account["made_for_kids"]),
        "containsSyntheticMedia": bool(details["realistic_ai"]),
    }
    if details["publish_at"]:
        # YouTube publishes a scheduled video by itself; until then it is private.
        moment = datetime.fromtimestamp(details["publish_at"], timezone.utc)
        status["privacyStatus"] = "private"
        status["publishAt"] = moment.strftime("%Y-%m-%dT%H:%M:%SZ")
    body = {
        "snippet": {"title": details["title"], "description": details["description"]},
        "status": status,
    }
    try:
        _, headers, _ = net.call(
            "POST",
            UPLOAD_URL,
            query={"uploadType": "resumable", "part": "snippet,status"},
            headers={
                **authorization,
                "Content-Type": "application/json; charset=UTF-8",
                "X-Upload-Content-Length": str(size),
                "X-Upload-Content-Type": "video/mp4",
            },
            body=json.dumps(body).encode(),
        )
    except net.ConnectionLost as error:
        raise net.ApiError(str(error)) from None
    session = headers.get("Location", "")
    if urllib.parse.urlsplit(session).netloc != UPLOAD_HOST:
        raise net.ApiError("YouTube did not open the upload. Please try again.")

    result = _send_file(session, authorization, video, size, sleep)
    if not result.get("id"):
        raise net.ConnectionLost("YouTube did not confirm the upload")
    actual = result.get("status", {}).get("privacyStatus")
    note = ""
    if actual and actual != status["privacyStatus"]:
        note = f"YouTube set this video to {actual}. Check it in YouTube Studio."
    return {"url": f"https://www.youtube.com/watch?v={result['id']}", "note": note}


def _send_file(session, authorization, video, size, sleep) -> dict:
    start = 0
    for attempt in range(MAX_ATTEMPTS):
        if attempt:
            sleep(min(2**attempt, 60))
        try:
            if attempt:
                # Ask what arrived rather than trusting our own count.
                code, headers, body = net.call(
                    "PUT",
                    session,
                    headers={**authorization, "Content-Range": f"bytes */{size}"},
                    body=b"",
                )
                if code != 308:
                    return json.loads(body)
                match = re.fullmatch(r"bytes=0-(\d+)", headers.get("Range") or "")
                start = int(match[1]) + 1 if match else 0
            with video.open("rb") as file:
                file.seek(start)
                headers = {
                    **authorization,
                    "Content-Type": "video/mp4",
                    "Content-Length": str(size - start),
                }
                if start:
                    headers["Content-Range"] = f"bytes {start}-{size - 1}/{size}"
                code, _, body = net.call(
                    "PUT", session, headers=headers, body=file, timeout=600
                )
            if code != 308:
                return json.loads(body)
        except net.ConnectionLost:
            continue
        except net.ApiError as error:
            if error.status not in RETRY_STATUSES:
                raise
        except ValueError:
            continue
    raise net.ConnectionLost("The connection to YouTube kept dropping")
