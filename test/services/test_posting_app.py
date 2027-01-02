"""Offline tests for posting_app. The platforms are played by a local server."""
import json
import threading
import time
import urllib.parse
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import pytest

from posting_app import facebook, net, server, youtube
from posting_app.store import Store

VIDEO = bytes(range(256)) * 4096
CLIENT = {"id": "client", "secret": "google-secret"}
CHANNEL = {
    "id": "youtube:UC1",
    "platform": "youtube",
    "name": "Don't Panic, Kevin",
    "refresh_token": "refresh-1",
    "made_for_kids": False,
    "client": CLIENT,
}
PAGE = {
    "id": "facebook:77",
    "platform": "facebook",
    "name": "Don't Panic, Kevin",
    "page_id": "77",
    "token": "page-token",
}
DETAILS = {
    "title": "Title",
    "description": "Text",
    "publish_at": None,
    "made_with_ai": True,
    "realistic_ai": False,
}


class Platform:
    """Answers with ``replies`` in order and records every request."""

    def __init__(self):
        self.requests = []
        self.replies = []
        outer = self

        class Handler(BaseHTTPRequestHandler):
            def log_message(self, *args):
                pass

            def answer(self):
                size = int(self.headers.get("Content-Length") or 0)
                body = self.rfile.read(size)
                outer.requests.append((self.command, self.path, dict(self.headers), body))
                status, headers, data = outer.replies.pop(0)
                if status == "drop":
                    self.connection.close()
                    return
                data = json.dumps(data).encode()
                self.send_response(status)
                for name, value in headers.items():
                    self.send_header(name, value)
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)

            do_GET = do_POST = do_PUT = answer

            def handle_one_request(self):
                try:
                    super().handle_one_request()
                except (OSError, ValueError):
                    self.close_connection = True

        self.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.url = f"http://127.0.0.1:{self.server.server_address[1]}"
        threading.Thread(target=self.server.serve_forever, daemon=True).start()

    def reply(self, status, data=None, **headers):
        self.replies.append((status, headers, data))

    def form(self, index):
        return dict(urllib.parse.parse_qsl(self.requests[index][3].decode()))


@pytest.fixture
def platform(monkeypatch):
    fake = Platform()
    monkeypatch.setattr(net, "SCHEME", "http://127.0.0.1:")
    monkeypatch.setattr(
        net, "_opener",
        urllib.request.build_opener(net._NoRedirect, urllib.request.ProxyHandler({})),
    )
    monkeypatch.setattr(youtube, "TOKEN_URL", f"{fake.url}/token")
    monkeypatch.setattr(youtube, "CHANNELS_URL", f"{fake.url}/channels")
    monkeypatch.setattr(youtube, "UPLOAD_URL", f"{fake.url}/upload")
    monkeypatch.setattr(facebook, "GRAPH", f"{fake.url}/graph")
    monkeypatch.setattr(facebook, "UPLOAD", f"{fake.url}/rupload")
    monkeypatch.setattr(youtube, "UPLOAD_HOST", fake.url.removeprefix("http://"))
    yield fake
    fake.server.shutdown()
    fake.server.server_close()


@pytest.fixture
def video(tmp_path):
    folder = tmp_path / "videos"
    folder.mkdir()
    path = folder / "ep01.mp4"
    path.write_bytes(VIDEO)
    path.with_suffix(".json").write_text(
        json.dumps({"title": "Saved title", "channel": "Don't Panic, Kevin"}), "utf-8"
    )
    return path


def open_upload(platform):
    platform.reply(200, {"access_token": "access"})
    platform.reply(200, {}, Location=f"{platform.url}/session")


def test_upload_address_on_another_host_gets_no_token(platform, video):
    platform.reply(200, {"access_token": "access"})
    platform.reply(200, {}, Location="https://evil.example/session")
    with pytest.raises(net.ApiError, match="did not open"):
        youtube.upload(CLIENT, CHANNEL, video, DETAILS)


# --- YouTube ---------------------------------------------------------------


def test_youtube_upload_sends_whole_file_and_declarations(platform, video):
    open_upload(platform)
    platform.reply(201, {"id": "abc", "status": {"privacyStatus": "public"}})
    result = youtube.upload(CLIENT, CHANNEL, video, DETAILS)
    assert result == {"url": "https://www.youtube.com/watch?v=abc", "note": ""}
    assert json.loads(platform.requests[1][3])["status"] == {
        "privacyStatus": "public",
        "selfDeclaredMadeForKids": False,
        "containsSyntheticMedia": False,
    }
    assert platform.requests[2][3] == VIDEO


def test_youtube_schedule_is_private_until_its_time(platform, video):
    open_upload(platform)
    platform.reply(201, {"id": "abc", "status": {"privacyStatus": "private"}})
    youtube.upload(CLIENT, CHANNEL, video, {**DETAILS, "publish_at": 1800000000})
    status = json.loads(platform.requests[1][3])["status"]
    assert status["privacyStatus"] == "private"
    assert status["publishAt"] == "2027-01-15T08:00:00Z"


def test_youtube_resumes_from_the_byte_the_server_confirms(platform, video):
    open_upload(platform)
    platform.reply("drop")
    platform.reply(308, {}, Range="bytes=0-999")
    platform.reply(201, {"id": "abc"})
    youtube.upload(CLIENT, CHANNEL, video, DETAILS, sleep=lambda _: None)
    _, _, headers, body = platform.requests[-1]
    assert headers["Content-Range"] == f"bytes 1000-{len(VIDEO) - 1}/{len(VIDEO)}"
    assert body == VIDEO[1000:]


def test_youtube_lost_answer_does_not_upload_twice(platform, video):
    open_upload(platform)
    platform.reply("drop")
    platform.reply(200, {"id": "abc"})
    result = youtube.upload(CLIENT, CHANNEL, video, DETAILS, sleep=lambda _: None)
    assert result["url"].endswith("abc")
    assert sum(1 for request in platform.requests if request[3] == VIDEO) == 1


def test_youtube_reports_unknown_when_connection_never_returns(platform, video):
    open_upload(platform)
    for _ in range(youtube.MAX_ATTEMPTS):
        platform.reply("drop")
    with pytest.raises(net.ConnectionLost):
        youtube.upload(CLIENT, CHANNEL, video, DETAILS, sleep=lambda _: None)


def test_youtube_expired_connection_asks_to_reconnect(platform, video):
    platform.reply(400, {"error": "invalid_grant", "error_description": "Bad"})
    with pytest.raises(net.ApiError, match="Connect a YouTube channel"):
        youtube.upload(CLIENT, CHANNEL, video, DETAILS)


def test_youtube_sign_in_uses_pkce_and_names_the_channel(platform):
    url, state, verifier = youtube.begin_sign_in("client", "http://127.0.0.1:1/google")
    assert "code_challenge_method=S256" in url and state in url and verifier not in url
    platform.reply(200, {"access_token": "a", "refresh_token": "r", "scope": youtube.SCOPES})
    platform.reply(200, {"items": [{"id": "UC1", "snippet": {"title": "Kevin"}}]})
    account = youtube.finish_sign_in(CLIENT, "code", verifier, "http://127.0.0.1:1/google")
    assert (account["id"], account["name"]) == ("youtube:UC1", "Kevin")
    assert platform.form(0)["code_verifier"] == verifier


def test_youtube_sign_in_needs_both_permissions(platform):
    platform.reply(200, {"access_token": "a", "refresh_token": "r", "scope": "openid"})
    with pytest.raises(net.ApiError, match="tick every box"):
        youtube.finish_sign_in(CLIENT, "code", "v", "http://127.0.0.1:1/google")


@pytest.mark.parametrize("text", ["nope", "[]", "{}", '{"web": {"client_id": "x"}}'])
def test_wrong_google_key_file_is_refused(text):
    with pytest.raises(ValueError):
        youtube.read_client_file(text)


@pytest.mark.parametrize("title", ["", "x" * 101, "a <b>"])
def test_youtube_title_rules(title):
    with pytest.raises(ValueError):
        youtube.check_text(title, "")


# --- Facebook ----------------------------------------------------------------


def test_facebook_publishes_reel_and_keeps_token_out_of_addresses(platform, video):
    platform.reply(200, {"video_id": "55", "upload_url": "ignored"})
    platform.reply(200, {"success": True})
    platform.reply(200, {"success": True})
    platform.reply(200, {"status": {"publishing_phase": {"status": "complete"}}})
    result = facebook.upload(PAGE, video, DETAILS, sleep=lambda _: None)
    assert result["url"] == "https://www.facebook.com/reel/55"
    assert platform.requests[1][3] == VIDEO
    assert platform.requests[1][2]["Authorization"] == "OAuth page-token"
    form = platform.form(2)
    assert form["video_state"] == "PUBLISHED" and form["is_ai_generated"] == "true"
    assert all("page-token" not in request[1] for request in platform.requests[:3])


def test_facebook_schedule(platform, video):
    platform.reply(200, {"video_id": "55"})
    platform.reply(200, {"success": True})
    platform.reply(200, {"success": True})
    platform.reply(200, {"status": {"processing_phase": {"status": "complete"}}})
    facebook.upload(PAGE, video, {**DETAILS, "publish_at": 1800000000}, sleep=lambda _: None)
    form = platform.form(2)
    assert form["video_state"] == "SCHEDULED"
    assert form["scheduled_publish_time"] == "1800000000"


def test_facebook_failure_before_publishing_is_a_plain_failure(platform, video):
    platform.reply(200, {"video_id": "55"})
    platform.reply("drop")
    with pytest.raises(net.ApiError):
        facebook.upload(PAGE, video, DETAILS)


@pytest.mark.parametrize("last", ["drop", 500])
def test_facebook_lost_answer_while_publishing_is_unknown(platform, video, last):
    platform.reply(200, {"video_id": "55"})
    platform.reply(200, {"success": True})
    platform.reply(last, {})
    with pytest.raises(net.ConnectionLost):
        facebook.upload(PAGE, video, DETAILS)


def test_facebook_rejected_video_is_reported(platform, video):
    platform.reply(200, {"video_id": "55"})
    platform.reply(200, {"success": True})
    platform.reply(200, {"success": True})
    platform.reply(200, {"status": {"processing_phase": {"status": "error", "error": {"message": "Too long"}}}})
    with pytest.raises(net.ApiError, match="Too long"):
        facebook.upload(PAGE, video, DETAILS, sleep=lambda _: None)


def test_facebook_connect_keeps_only_page_tokens(platform):
    platform.reply(200, {"access_token": "long"})
    platform.reply(200, {"data": [{"permission": name, "status": "granted"} for name in facebook.NEEDED]})
    platform.reply(200, {"data": [
        {"id": "77", "name": "Kevin", "access_token": "page", "tasks": ["CREATE_CONTENT"]},
        {"id": "78", "name": "Other", "access_token": "x", "tasks": ["ANALYZE"]},
    ]})
    pages = facebook.connect("app", "secret", "short")
    assert [page["name"] for page in pages] == ["Kevin"]
    assert not {"secret", "short", "long"} & set(pages[0].values())


def test_facebook_connect_names_missing_permissions(platform):
    platform.reply(200, {"access_token": "long"})
    platform.reply(200, {"data": [{"permission": "pages_show_list", "status": "granted"}]})
    with pytest.raises(net.ApiError, match="pages_manage_posts"):
        facebook.connect("app", "secret", "short")


# --- the local app -------------------------------------------------------------


@pytest.fixture
def app(tmp_path, video):
    store = Store(tmp_path / "data")
    store.set_google_client(**{"client_id": "client", "client_secret": "google-secret"})
    store.save_account(CHANNEL)
    store.save_account(PAGE)
    return server.App(store, video.parent)


def request(app, **changes):
    data = {
        "file": "ep01.mp4",
        "sha256": app.state()["videos"][0]["sha256"],
        "title": "Title",
        "description": "",
        "accounts": ["youtube:UC1"],
        "publish_at": None,
    }
    return {**data, **changes}


def test_same_video_is_never_posted_twice_to_one_account(app, monkeypatch):
    uploads = []
    monkeypatch.setattr(
        youtube, "upload", lambda *args: uploads.append(args) or {"url": "u", "note": ""}
    )
    app.post(request(app))
    app._jobs.join()
    answer = app.post(request(app))
    app._jobs.join()
    assert len(uploads) == 1
    assert "Skipped" in answer["message"]
    assert app.store.history()[0]["state"] == "posted"


@pytest.mark.parametrize(
    "error, state",
    [
        (net.ApiError("no"), "failed"),
        (net.ConnectionLost("gone"), "unknown"),
        (KeyError("odd"), "unknown"),
    ],
)
def test_failed_can_retry_but_unknown_needs_a_check(app, monkeypatch, error, state):
    def upload(*args):
        raise error

    monkeypatch.setattr(youtube, "upload", upload)
    app.post(request(app))
    app._jobs.join()
    post = app.store.history()[0]
    assert post["state"] == state
    blocked = bool(app.post(request(app)))
    app._jobs.join()
    assert blocked == (state == "unknown")
    if blocked:
        app.not_posted({"id": post["id"]})
        assert app.post(request(app)) is None
        app._jobs.join()


@pytest.mark.parametrize(
    "changes",
    [
        {"title": " "},
        {"accounts": []},
        {"accounts": ["youtube:other"]},
        {"sha256": "old"},
        {"file": "../ep01.mp4"},
        {"publish_at": 1},
        {"publish_at": "soon"},
        {"accounts": ["facebook:77"], "publish_at": time.time() + 60 * 86400},
    ],
)
def test_bad_posts_are_refused_before_anything_is_recorded(app, changes):
    with pytest.raises(ValueError):
        app.post(request(app, **changes))
    assert app.store.history() == []


def test_google_key_can_be_pasted(app):
    with pytest.raises(ValueError):
        app.google_key({"id": "wrong", "secret": "s"})
    app.google_key({"id": " x.apps.googleusercontent.com ", "secret": "s"})
    assert app.store.google_client() == {"id": "x.apps.googleusercontent.com", "secret": "s"}


def test_video_file_can_carry_its_time_and_ai_answer(app):
    path = next(app.videos.glob("*.mp4")).with_suffix(".json")
    path.write_text('{"publish_at": "2027-01-03T09:00", "realistic_ai": true}', "utf-8")
    shown = app.state()["videos"][0]
    assert shown["publish_at"] == "2027-01-03T09:00"
    assert shown["realistic_ai"] is True


def test_audience_must_be_chosen_first(app):
    app.store.save_account({**CHANNEL, "made_for_kids": None})
    with pytest.raises(ValueError, match="made for kids"):
        app.post(request(app))


def test_interrupted_upload_is_unknown_after_restart(app):
    post = {"id": "1", "account": "youtube:UC1", "sha256": "x"}
    app.store.claim(post)
    app.store.update_post("1", state="posting")
    assert Store(app.store.folder).history()[0]["state"] == "unknown"


def test_keys_survive_restart_and_stay_out_of_the_page(app):
    again = Store(app.store.folder)
    assert again.account("youtube:UC1")["refresh_token"] == "refresh-1"
    shown = json.dumps(app.state())
    for secret in ("refresh-1", "page-token", "google-secret"):
        assert secret not in shown


@pytest.fixture
def site(app):
    listening = server._Server(("127.0.0.1", 0), server.Handler)
    server.attach(listening, app)
    threading.Thread(target=listening.serve_forever, daemon=True).start()
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))

    def get(path, data=None, **headers):
        body = None if data is None else json.dumps(data).encode()
        call = urllib.request.Request(app.address + path, data=body, headers=headers)
        try:
            with opener.open(call, timeout=10) as response:
                return response.status, response.read()
        except urllib.error.HTTPError as error:
            return error.code, error.read()

    yield get
    listening.shutdown()
    listening.server_close()


def test_other_websites_cannot_reach_the_app(app, site):
    good = {"X-App-Token": app.token}
    assert site("/state", **good)[0] == 200
    assert site("/state")[0] == 403
    assert site("/state", **{"X-App-Token": "é"})[0] == 403
    assert site("/do/post", {})[0] == 403
    assert site("/", Host="evil.example")[0] == 403
    assert site("/video?file=ep01.mp4")[0] == 403


def test_video_preview_supports_seeking_and_stays_in_the_folder(app, site):
    token = urllib.parse.quote(app.token)
    status, body = site(f"/video?file=ep01.mp4&token={token}", Range="bytes=10-19")
    assert (status, body) == (206, VIDEO[10:20])
    assert site(f"/video?file=..%2Fdata%2Fkeys.dat&token={token}")[0] == 404


def test_each_channel_keeps_the_key_it_was_connected_with(app, site, platform):
    url = app.google_begin({})["url"]
    state = urllib.parse.parse_qs(urllib.parse.urlsplit(url).query)["state"][0]
    platform.reply(200, {"access_token": "a", "refresh_token": "r", "scope": youtube.SCOPES})
    platform.reply(200, {"items": [{"id": "UC2", "snippet": {"title": "Pat Pat Patch"}}]})
    assert b"Pat Pat Patch is connected" in site(f"/google?state={state}&code=x")[1]
    app.store.set_google_client("second", "second-secret")
    account = app.store.account("youtube:UC2")
    assert account["client"]["id"] == "client"
    assert account["made_for_kids"] is None


def test_sign_in_answer_needs_the_matching_request(app, site, platform):
    assert b"expired" in site("/google?state=made-up&code=x")[1]
    assert platform.requests == []


def test_bad_page_requests_get_a_plain_answer(app, site):
    status, body = site("/do/post", {}, **{"X-App-Token": app.token})
    assert status == 400 and b"missing" in body
    assert site("/do/nothing", {}, **{"X-App-Token": app.token})[0] == 400
