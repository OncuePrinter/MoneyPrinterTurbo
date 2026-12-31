"""Local storage for keys, connected accounts and posting history."""
import ctypes
import json
import os
import sys
import threading
import time
from pathlib import Path

# A post in one of these states may already be on the platform.
BLOCKING = {"waiting", "posting", "posted", "scheduled", "unknown"}


def default_data_dir() -> Path:
    if sys.platform == "win32":
        base = os.environ.get("LOCALAPPDATA") or Path.home() / "AppData" / "Local"
        return Path(base) / "PostingApp"
    return Path.home() / ".posting-app"


def _dpapi(data: bytes, protect: bool) -> bytes:
    """Encrypt or decrypt with the key Windows ties to the signed-in user."""

    class Blob(ctypes.Structure):
        _fields_ = [("size", ctypes.c_uint32), ("data", ctypes.POINTER(ctypes.c_char))]

    crypt32 = ctypes.WinDLL("crypt32", use_last_error=True)
    kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
    kernel32.LocalFree.argtypes = [ctypes.c_void_p]
    kernel32.LocalFree.restype = ctypes.c_void_p
    buffer = ctypes.create_string_buffer(data, len(data))
    source = Blob(len(data), ctypes.cast(buffer, ctypes.POINTER(ctypes.c_char)))
    result = Blob()
    function = crypt32.CryptProtectData if protect else crypt32.CryptUnprotectData
    function.restype = ctypes.c_int
    # 1 = CRYPTPROTECT_UI_FORBIDDEN
    if not function(
        ctypes.byref(source), None, None, None, None, 1, ctypes.byref(result)
    ):
        raise OSError(ctypes.get_last_error(), "Windows could not protect the keys")
    try:
        return ctypes.string_at(result.data, result.size)
    finally:
        kernel32.LocalFree(ctypes.cast(result.data, ctypes.c_void_p))


class Store:
    def __init__(self, folder: Path | None = None):
        self.folder = Path(folder or default_data_dir())
        self.folder.mkdir(parents=True, exist_ok=True)
        if sys.platform != "win32":
            self.folder.chmod(0o700)
        self._lock = threading.RLock()
        self._keys = self._read_keys()
        self._history = self._read_history()
        self._recover()

    # --- files -----------------------------------------------------------
    def _write(self, name: str, data: bytes):
        target = self.folder / name
        temporary = self.folder / f"{name}.tmp"
        descriptor = os.open(temporary, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
        with os.fdopen(descriptor, "wb") as file:
            file.write(data)
            file.flush()
            os.fsync(file.fileno())
        os.replace(temporary, target)

    def _read_keys(self) -> dict:
        path = self.folder / "keys.dat"
        if not path.exists():
            return {"google": {}, "accounts": {}}
        data = path.read_bytes()
        if sys.platform == "win32":
            data = _dpapi(data, protect=False)
        return json.loads(data)

    def _save_keys(self):
        data = json.dumps(self._keys).encode()
        if sys.platform == "win32":
            data = _dpapi(data, protect=True)
        self._write("keys.dat", data)

    def _read_history(self) -> list:
        path = self.folder / "history.json"
        # A damaged history must stop the app: starting empty would remove the
        # protection against posting the same video twice.
        return json.loads(path.read_text("utf-8")) if path.exists() else []

    def _save_history(self):
        self._write(
            "history.json",
            json.dumps(self._history, indent=1, ensure_ascii=False).encode(),
        )

    def _recover(self):
        changed = False
        for post in self._history:
            if post["state"] == "waiting":
                post.update(state="failed", note="The app was closed before this started.")
                changed = True
            elif post["state"] == "posting":
                post.update(
                    state="unknown",
                    note="The app was closed during this upload. Check the channel first.",
                )
                changed = True
        if changed:
            self._save_history()

    # --- keys and accounts -------------------------------------------------
    def google_client(self) -> dict:
        with self._lock:
            return dict(self._keys["google"])

    def set_google_client(self, client_id: str, client_secret: str):
        with self._lock:
            self._keys["google"] = {"id": client_id, "secret": client_secret}
            self._save_keys()

    def accounts(self) -> list[dict]:
        with self._lock:
            return [dict(account) for account in self._keys["accounts"].values()]

    def account(self, account_id: str) -> dict | None:
        with self._lock:
            found = self._keys["accounts"].get(account_id)
            return dict(found) if found else None

    def save_account(self, account: dict):
        with self._lock:
            self._keys["accounts"][account["id"]] = dict(account)
            self._save_keys()

    def remove_account(self, account_id: str):
        with self._lock:
            self._keys["accounts"].pop(account_id, None)
            self._save_keys()

    # --- history -------------------------------------------------------------
    def history(self) -> list[dict]:
        with self._lock:
            return [dict(post) for post in self._history]

    def claim(self, post: dict) -> dict | None:
        """Record a new post, or return the earlier one that blocks it."""
        with self._lock:
            for earlier in self._history:
                if (
                    earlier["account"] == post["account"]
                    and earlier["sha256"] == post["sha256"]
                    and earlier["state"] in BLOCKING
                ):
                    return dict(earlier)
            self._history.append({**post, "state": "waiting", "note": "", "at": time.time()})
            self._save_history()
            return None

    def update_post(self, post_id: str, **changes):
        with self._lock:
            for post in self._history:
                if post["id"] == post_id:
                    post.update(changes)
                    self._save_history()
                    return

    def confirm_not_posted(self, post_id: str) -> bool:
        """Let the person retry after checking that an unclear upload is absent."""
        with self._lock:
            for post in self._history:
                if post["id"] == post_id and post["state"] == "unknown":
                    post.update(state="failed", note="You checked: it was not posted.")
                    self._save_history()
                    return True
            return False
