"""The local web page. It only listens on this computer (127.0.0.1)."""
import argparse
import hashlib
import json
import queue
import re
import secrets
import sys
import threading
import time
import urllib.parse
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from posting_app import facebook, net, youtube
from posting_app.store import Store

HERE = Path(__file__).resolve().parent
MAX_BODY = 256 * 1024
MINIMUM_NOTICE = 15 * 60
# Reels can be scheduled up to about a month ahead, YouTube videos much further.
LONGEST_NOTICE = {"facebook": 28 * 86400, "youtube": 365 * 86400}


class App:
    def __init__(self, store: Store, videos: Path):
        self.store = store
        self.videos = Path(videos)
        self.videos.mkdir(parents=True, exist_ok=True)
        self.token = secrets.token_urlsafe(32)
        self.address = ""
        self._sign_ins: dict[str, str] = {}
        self._hashes: dict[tuple, str] = {}
        self._jobs: queue.Queue = queue.Queue()
        threading.Thread(target=self._work, daemon=True).start()

    # --- videos ------------------------------------------------------------
    def video(self, name: str) -> Path:
        for path in self.videos.glob("*.mp4"):
            if path.name == name and path.is_file():
                return path
        raise ValueError("That video is no longer in the folder.")

    def _hash(self, path: Path) -> str:
        info = path.stat()
        key = (path.name, info.st_size, info.st_mtime_ns)
        if key not in self._hashes:
            with path.open("rb") as file:
                self._hashes[key] = hashlib.file_digest(file, "sha256").hexdigest()
        return self._hashes[key]

    def _describe(self, path: Path) -> dict:
        details = {}
        try:
            details = json.loads(path.with_suffix(".json").read_text("utf-8-sig"))
        except (OSError, ValueError):
            pass
        if not isinstance(details, dict):
            details = {}
        return {
            "file": path.name,
            "sha256": self._hash(path),
            "title": str(details.get("title", "")),
            "description": str(details.get("description", "")),
            "channel": str(details.get("channel", "")),
            # Local time as the page's date box writes it, such as 2027-01-03T09:00.
            "publish_at": str(details.get("publish_at", "")),
            "realistic_ai": details.get("realistic_ai") is True,
        }

    def state(self) -> dict:
        hidden = {"token", "refresh_token", "client"}
        return {
            "folder": str(self.videos),
            "google_ready": bool(self.store.google_client()),
            "accounts": [
                {key: value for key, value in account.items() if key not in hidden}
                for account in self.store.accounts()
            ],
            "videos": [
                self._describe(path)
                for path in sorted(self.videos.glob("*.mp4"), key=lambda p: p.name.lower())
            ],
            "history": self.store.history()[::-1],
        }

    # --- actions from the page ------------------------------------------------
    def google_key(self, data):
        if "text" in data:
            key = youtube.read_client_file(str(data["text"]))
        else:
            key = str(data["id"]).strip(), str(data["secret"]).strip()
            if not key[0].endswith(".apps.googleusercontent.com") or not key[1]:
                raise ValueError("Paste both the client ID and the client secret from Google.")
        self.store.set_google_client(*key)

    def google_begin(self, data):
        client = self.store.google_client()
        if not client:
            raise ValueError("Add the Google key file first.")
        url, state, verifier = youtube.begin_sign_in(client["id"], f"{self.address}/google")
        self._sign_ins = {state: verifier}
        return {"url": url}

    def google_finish(self, state: str, code: str) -> str:
        verifier = self._sign_ins.pop(state, None)
        if verifier is None:
            raise ValueError("This sign-in has expired. Start again from the app.")
        client = self.store.google_client()
        account = youtube.finish_sign_in(client, code, verifier, f"{self.address}/google")
        # Channels on different Google accounts need different keys, so each
        # channel keeps the key it was connected with.
        account["client"] = client
        earlier = self.store.account(account["id"]) or {}
        # Left unset for a new channel: the person must choose before posting.
        account["made_for_kids"] = earlier.get("made_for_kids")
        self.store.save_account(account)
        return account["name"]

    def audience(self, data):
        account = self.store.account(str(data["id"]))
        if not account or not isinstance(data["made_for_kids"], bool):
            raise ValueError("Choose who the channel is for.")
        self.store.save_account({**account, "made_for_kids": data["made_for_kids"]})

    def facebook_connect(self, data):
        values = [str(data[key]).strip() for key in ("app_id", "app_secret", "token")]
        if not all(values):
            raise ValueError("Fill in all three boxes.")
        for page in facebook.connect(*values):
            self.store.save_account(page)

    def disconnect(self, data):
        self.store.remove_account(str(data["id"]))

    def not_posted(self, data):
        if not self.store.confirm_not_posted(str(data["id"])):
            raise ValueError("That post is not waiting for a check.")

    def post(self, data):
        video = self.video(str(data["file"]))
        title = str(data["title"]).strip()
        description = str(data["description"]).strip()
        accounts = [self.store.account(str(item)) for item in data["accounts"]]
        if not accounts or None in accounts:
            raise ValueError("Pick where to post it.")
        publish_at = data.get("publish_at")
        if publish_at is not None:
            if isinstance(publish_at, bool) or not isinstance(publish_at, (int, float)):
                raise ValueError("Pick a date and time.")
            notice = publish_at - time.time()
            if notice < MINIMUM_NOTICE:
                raise ValueError("Pick a time at least 15 minutes from now.")
            for account in accounts:
                if notice > LONGEST_NOTICE[account["platform"]]:
                    raise ValueError(f"That date is too far ahead for {account['platform'].title()}.")
        if not title:
            raise ValueError("Add a title first.")
        for account in accounts:
            if account["platform"] == "youtube":
                youtube.check_text(title, description)
                if not isinstance(account.get("made_for_kids"), bool):
                    raise ValueError(f"First choose whether {account['name']} is made for kids.")
        sha256 = self._hash(video)
        if data.get("sha256") != sha256:
            raise ValueError("This video changed since you opened it. Watch it again first.")
        details = {
            "title": title,
            "description": description,
            "publish_at": publish_at,
            "made_with_ai": data.get("made_with_ai") is True,
            "realistic_ai": data.get("realistic_ai") is True,
        }
        skipped = []
        for account in accounts:
            post = {
                "id": secrets.token_hex(8),
                "account": account["id"],
                "name": account["name"],
                "platform": account["platform"],
                "file": video.name,
                "sha256": sha256,
                "title": title,
                "publish_at": publish_at,
            }
            if self.store.claim(post):
                skipped.append(f"{account['name']} ({account['platform'].title()})")
            else:
                self._jobs.put((post, video, details))
        if skipped:
            return {"message": "Skipped, because this video already went to: " + ", ".join(skipped)}

    # --- uploads, one at a time --------------------------------------------
    def _work(self):
        while True:
            job = self._jobs.get()
            try:
                self._run(*job)
            finally:
                self._jobs.task_done()

    def _run(self, post, video, details):
        self.store.update_post(post["id"], state="posting")
        try:
            account = self.store.account(post["account"])
            if account is None:
                raise net.ApiError("This account was disconnected.")
            if details["publish_at"] and details["publish_at"] - time.time() < 11 * 60:
                raise net.ApiError("The chosen time came too close while waiting. Pick a new time.")
            with video.open("rb") as file:
                if hashlib.file_digest(file, "sha256").hexdigest() != post["sha256"]:
                    raise net.ApiError("The video changed before it was uploaded.")
            if account["platform"] == "youtube":
                result = youtube.upload(account["client"], account, video, details)
            else:
                result = facebook.upload(account, video, details)
            state = "scheduled" if details["publish_at"] else "posted"
            self.store.update_post(post["id"], state=state, **result)
        except (net.ApiError, FileNotFoundError, PermissionError) as error:
            text = str(error) if isinstance(error, net.ApiError) else "The video could not be opened."
            self.store.update_post(post["id"], state="failed", note=text)
        except Exception as error:
            # Anything unexpected may have happened after publishing.
            reason = str(error) if isinstance(error, net.ConnectionLost) else type(error).__name__
            self.store.update_post(
                post["id"],
                state="unknown",
                note=f"{reason}. It may be up already, so check the channel first.",
            )


ACTIONS = {
    "google-key": App.google_key,
    "google-begin": App.google_begin,
    "audience": App.audience,
    "facebook-connect": App.facebook_connect,
    "disconnect": App.disconnect,
    "not-posted": App.not_posted,
    "post": App.post,
}


class Handler(BaseHTTPRequestHandler):
    app: App
    protocol_version = "HTTP/1.1"

    def log_message(self, *args):
        """Stay silent: request lines can hold sign-in codes."""

    def _send(self, status, body=b"", kind="application/json", extra=None):
        self.send_response(status)
        headers = {
            "Content-Type": kind,
            "Content-Length": str(len(body)),
            "Cache-Control": "no-store",
            "X-Content-Type-Options": "nosniff",
            "X-Frame-Options": "DENY",
            "Referrer-Policy": "no-referrer",
            "Content-Security-Policy": (
                "default-src 'none'; style-src 'unsafe-inline'; script-src 'self'; "
                "connect-src 'self'; media-src 'self'; frame-ancestors 'none'; "
                "base-uri 'none'; form-action 'none'"
            ),
            **(extra or {}),
        }
        for name, value in headers.items():
            self.send_header(name, value)
        self.end_headers()
        self.wfile.write(body)

    def _json(self, status, data):
        self._send(status, json.dumps(data).encode())

    def _local(self) -> bool:
        # Blocks other websites that point their own name at this computer.
        if f"http://{self.headers.get('Host', '')}" == self.app.address:
            return True
        self.close_connection = True
        self._json(403, {"error": "Not allowed"})
        return False

    def _allowed(self, token) -> bool:
        if secrets.compare_digest(str(token or "").encode(), self.app.token.encode()):
            return True
        self.close_connection = True
        self._json(403, {"error": "This page is out of date. Reload it."})
        return False

    def do_GET(self):
        if not self._local():
            return
        url = urllib.parse.urlsplit(self.path)
        query = {key: values[0] for key, values in urllib.parse.parse_qs(url.query).items()}
        if url.path == "/":
            page = (HERE / "page.html").read_text("utf-8")
            page = page.replace("__TOKEN__", self.app.token)
            self._send(200, page.encode(), "text/html; charset=utf-8")
        elif url.path == "/page.js":
            self._send(200, (HERE / "page.js").read_bytes(), "text/javascript; charset=utf-8")
        elif url.path == "/google":
            self._google(query)
        elif url.path == "/state":
            if self._allowed(self.headers.get("X-App-Token")):
                self._json(200, self.app.state())
        elif url.path == "/video":
            if self._allowed(query.get("token")):
                self._video(query.get("file", ""))
        else:
            self._json(404, {"error": "Not found"})

    def do_POST(self):
        if not self._local() or not self._allowed(self.headers.get("X-App-Token")):
            return
        action = ACTIONS.get(self.path.removeprefix("/do/"))
        length = self.headers.get("Content-Length", "")
        if not action or not length.isdigit() or int(length) > MAX_BODY:
            self.close_connection = True
            self._json(400, {"error": "That did not work."})
            return
        try:
            data = json.loads(self.rfile.read(int(length)))
            self._json(200, action(self.app, data) or {})
        except (net.ApiError, net.ConnectionLost) as error:
            self._json(400, {"error": str(error)})
        except (KeyError, TypeError, AttributeError, json.JSONDecodeError):
            self._json(400, {"error": "Something was missing. Reload the page and try again."})
        except ValueError as error:
            self._json(400, {"error": str(error)})

    def _google(self, query):
        try:
            if "error" in query:
                raise ValueError("Google sign-in was cancelled.")
            name = self.app.google_finish(query.get("state", ""), query.get("code", ""))
            text = f"{name} is connected."
        except (ValueError, net.ApiError, net.ConnectionLost, KeyError) as error:
            text = str(error) if not isinstance(error, KeyError) else "Google's answer was incomplete."
        body = f"{text}\n\nYou can close this tab and go back to the posting app."
        self._send(200, body.encode(), "text/plain; charset=utf-8")

    def _video(self, name):
        try:
            path = self.app.video(name)
            size = path.stat().st_size
        except (ValueError, OSError):
            self._json(404, {"error": "Not found"})
            return
        match = re.fullmatch(r"bytes=(\d+)-(\d*)", self.headers.get("Range", ""))
        start = int(match[1]) if match else 0
        end = min(int(match[2]) if match and match[2] else size - 1, size - 1)
        if start > end:
            self._send(416, extra={"Content-Range": f"bytes */{size}"})
            return
        self.send_response(206 if match else 200)
        self.send_header("Content-Type", "video/mp4")
        self.send_header("Accept-Ranges", "bytes")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(end - start + 1))
        if match:
            self.send_header("Content-Range", f"bytes {start}-{end}/{size}")
        self.end_headers()
        try:
            with path.open("rb") as file:
                file.seek(start)
                left = end - start + 1
                while left and (chunk := file.read(min(left, 1 << 18))):
                    self.wfile.write(chunk)
                    left -= len(chunk)
        except OSError:
            self.close_connection = True  # The browser stopped or skipped ahead.


class _Server(ThreadingHTTPServer):
    daemon_threads = True
    # On Windows this option would let a second copy share the port, and two
    # copies would not see each other's posts.
    allow_reuse_address = sys.platform != "win32"


def attach(server: ThreadingHTTPServer, app: App):
    app.address = f"http://127.0.0.1:{server.server_address[1]}"
    server.RequestHandlerClass = type("BoundHandler", (Handler,), {"app": app})


def main(arguments=None):
    parser = argparse.ArgumentParser(description="Post finished videos to our own channels.")
    parser.add_argument("--videos", type=Path, default=HERE / "Videos to post")
    parser.add_argument("--data", type=Path, help="where keys and history are kept")
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--no-browser", action="store_true")
    options = parser.parse_args(arguments)
    address = f"http://127.0.0.1:{options.port}"
    # Take the port before opening the store, so only one copy uses it.
    try:
        server = _Server(("127.0.0.1", options.port), Handler)
    except OSError:
        print(f"The posting app is already open: {address}")
        if not options.no_browser:
            webbrowser.open(address)
        return
    app = App(Store(options.data), options.videos)
    attach(server, app)
    print(f"The posting app is open at {app.address}\nKeep this window open while videos upload.")
    if not options.no_browser:
        webbrowser.open(app.address)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
