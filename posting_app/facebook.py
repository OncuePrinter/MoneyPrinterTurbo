"""Facebook Page Reels through our own Meta app.

https://developers.facebook.com/documentation/video-api/guides/reels-publishing
https://developers.facebook.com/docs/graph-api/reference/page/video_reels/
"""
import time
from pathlib import Path

from posting_app import net

VERSION = "v25.0"
GRAPH = f"https://graph.facebook.com/{VERSION}"
UPLOAD = f"https://rupload.facebook.com/video-upload/{VERSION}"
NEEDED = {"pages_show_list", "pages_read_engagement", "pages_manage_posts"}


def connect(app_id: str, app_secret: str, short_token: str) -> list[dict]:
    """Swap a short-lived token for lasting Page tokens.

    The app secret and the personal token are used here and then forgotten.
    Only the token of each Page is kept.
    """
    token = net.call_json(
        "GET",
        f"{GRAPH}/oauth/access_token",
        query={
            "grant_type": "fb_exchange_token",
            "client_id": app_id,
            "client_secret": app_secret,
            "fb_exchange_token": short_token,
        },
    )["access_token"]
    permissions = net.call_json(
        "GET", f"{GRAPH}/me/permissions", query={"access_token": token}
    )
    granted = {
        item["permission"]
        for item in permissions.get("data", [])
        if item.get("status") == "granted"
    }
    if NEEDED - granted:
        raise net.ApiError(
            "The token is missing: " + ", ".join(sorted(NEEDED - granted))
            + ". Add these and generate the token again."
        )
    pages = net.call_json(
        "GET",
        f"{GRAPH}/me/accounts",
        query={"fields": "id,name,access_token,tasks", "limit": 100, "access_token": token},
    ).get("data", [])
    found = [
        {
            "id": f"facebook:{page['id']}",
            "platform": "facebook",
            "name": page["name"],
            "page_id": page["id"],
            "token": page["access_token"],
        }
        for page in pages
        if page.get("access_token") and "CREATE_CONTENT" in page.get("tasks", [])
    ]
    if not found:
        raise net.ApiError("No Facebook Page was found that this token can post to.")
    return found


def _safe(function, *args, **kwargs) -> dict:
    """Before the finish step nothing is public, so a lost answer is a plain failure."""
    try:
        return function(*args, **kwargs)
    except net.ConnectionLost as error:
        raise net.ApiError(str(error)) from None


def upload(account: dict, video: Path, details: dict, sleep=time.sleep) -> dict:
    """Publish one Reel. Raises ConnectionLost only if it may be public."""
    size = video.stat().st_size
    token = account["token"]
    reels = f"{GRAPH}/{account['page_id']}/video_reels"
    started = _safe(
        net.call_json, "POST", reels, form={"upload_phase": "start", "access_token": token}
    )
    video_id = str(started.get("video_id", ""))
    if not video_id.isdigit():
        raise net.ApiError("Facebook did not open the upload. Please try again.")
    with video.open("rb") as file:
        _safe(
            net.call_json,
            "POST",
            f"{UPLOAD}/{video_id}",
            headers={
                "Authorization": f"OAuth {token}",
                "offset": "0",
                "file_size": str(size),
                "Content-Length": str(size),
                "Content-Type": "application/octet-stream",
            },
            body=file,
            timeout=600,
        )
    form = {
        "upload_phase": "finish",
        "video_id": video_id,
        "video_state": "SCHEDULED" if details["publish_at"] else "PUBLISHED",
        "title": details["title"],
        "description": f"{details['title']}\n\n{details['description']}".strip(),
        "is_ai_generated": "true" if details["made_with_ai"] else "false",
        "access_token": token,
    }
    if details["publish_at"]:
        form["scheduled_publish_time"] = str(int(details["publish_at"]))
    try:
        finished = net.call_json("POST", reels, form=form)
    except net.ApiError as error:
        if error.status >= 500:
            raise net.ConnectionLost(str(error)) from None
        raise
    if finished.get("success") is not True:
        raise net.ConnectionLost("Facebook did not confirm the post")
    note = _wait_until_processed(video_id, token, bool(details["publish_at"]), sleep)
    return {"url": f"https://www.facebook.com/reel/{video_id}", "note": note}


def _wait_until_processed(video_id, token, scheduled, sleep) -> str:
    """Facebook accepts a Reel first and checks the video afterwards."""
    for _ in range(20):
        sleep(15)
        try:
            status = net.call_json(
                "GET",
                f"{GRAPH}/{video_id}",
                query={"fields": "status", "access_token": token},
            ).get("status", {})
        except (net.ApiError, net.ConnectionLost):
            continue
        phases = [status.get(f"{name}_phase", {}) for name in ("processing", "publishing")]
        for phase in phases:
            if phase.get("status") == "error" or phase.get("error"):
                message = (phase.get("error") or {}).get("message", "unknown reason")
                raise net.ApiError(f"Facebook could not use the video: {message}")
        # A scheduled Reel only finishes its publishing phase at the chosen time.
        if phases[0 if scheduled else 1].get("status") == "complete":
            return ""
    return "Facebook accepted it but is still processing. Check the Page in a while."
