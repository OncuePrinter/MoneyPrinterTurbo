"""Minimal HTTPS client. Tokens never appear in the errors it raises."""
import http.client
import json
import urllib.error
import urllib.parse
import urllib.request


class ApiError(Exception):
    """The service answered and refused. Nothing was published by this call."""

    def __init__(self, message: str, status: int = 0, code: str = ""):
        super().__init__(message)
        self.status = status
        self.code = code


class ConnectionLost(Exception):
    """No usable answer arrived, so the outcome of the call is not known."""


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    # A redirect could carry a token to another host. It would also hide the
    # 308 answer that YouTube uses for "upload not finished yet".
    def redirect_request(self, *args, **kwargs):
        return None


SCHEME = "https://"
_opener = urllib.request.build_opener(_NoRedirect)


def _error_details(body: bytes) -> tuple[str, str]:
    try:
        data = json.loads(body)
    except ValueError:
        return "", ""
    if not isinstance(data, dict):
        return "", ""
    error = data.get("error")
    if isinstance(error, dict):
        reasons = error.get("errors")
        reason = ""
        if isinstance(reasons, list) and reasons and isinstance(reasons[0], dict):
            reason = str(reasons[0].get("reason", ""))
        message = error.get("error_user_msg") or error.get("message") or ""
        return str(message), reason or str(error.get("code", ""))
    if isinstance(error, str):
        return str(data.get("error_description") or error), error
    return "", ""


def call(method, url, *, headers=None, query=None, form=None, body=None, timeout=60):
    """Return ``(status, headers, bytes)`` for a 2xx or 308 answer."""
    if not url.startswith(SCHEME):
        raise ApiError("Refusing to use a connection that is not encrypted")
    if query:
        url = f"{url}?{urllib.parse.urlencode(query)}"
    headers = dict(headers or {})
    if form is not None:
        body = urllib.parse.urlencode(form).encode()
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    request = urllib.request.Request(url, data=body, headers=headers, method=method)
    try:
        with _opener.open(request, timeout=timeout) as response:
            return response.status, response.headers, response.read()
    except urllib.error.HTTPError as error:
        try:
            details = error.read()
        except (OSError, http.client.HTTPException):
            details = b""
        if error.code == 308:
            return error.code, error.headers, details
        message, code = _error_details(details)
        raise ApiError(
            message or f"The service answered with error {error.code}", error.code, code
        ) from None
    except (OSError, http.client.HTTPException) as error:
        raise ConnectionLost(f"Connection problem ({type(error).__name__})") from None


def call_json(method, url, **kwargs) -> dict:
    _, _, body = call(method, url, **kwargs)
    try:
        data = json.loads(body)
    except ValueError:
        raise ConnectionLost("The service sent an answer that could not be read") from None
    if not isinstance(data, dict):
        raise ConnectionLost("The service sent an answer that could not be read")
    return data
