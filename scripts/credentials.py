#!/usr/bin/env python3
"""Load four-platform credentials and open isolated, authenticated API sessions."""
from __future__ import annotations

import argparse
import http.cookiejar
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

FIELDS = {
    "facemarket": ("email", "password", "api_key"),
    "fastdh": ("username", "password"),
    "manager": ("email", "password"),
    "vivalive": ("username", "password"),
}
ENV_PATH = "WATCHALONG_CREDENTIALS_FILE"
DEFAULT_PATH = Path.home() / ".config" / "watchalong-live-config" / "credentials.json"
TEMPLATE_PATH = Path(__file__).resolve().parent.parent / "credentials.example.json"
BASES = {
    "facemarket": "https://facemarket.ai",
    "fastdh": "https://www.vivalive.ai/viva-live-fastdh",
    "manager": "https://manager.vivalive.ai/vih/manager/v1/admin",
    "vivalive": "https://www.vivalive.ai/viva-live-business-admin",
}
LOGIN_URL = "https://liveavatar.newportai.com/newportai-account/user/email/login"
TOKEN_URL = "https://facemarket.ai/vih/asset/user/get_token"


class CredentialError(Exception):
    """An error safe to display without including secrets or response bodies."""


def credential_path(path: Path | str | None = None) -> Path:
    return Path(path or os.environ.get(ENV_PATH) or DEFAULT_PATH).expanduser()


def load_credentials(path: Path | str | None = None) -> dict[str, dict[str, str]]:
    file = credential_path(path)
    try:
        credentials = json.loads(file.read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise CredentialError("Credentials file missing. Run credentials.py init first.") from None
    except (OSError, UnicodeError, ValueError):
        raise CredentialError("Cannot read credentials file as UTF-8 JSON.") from None
    if not isinstance(credentials, dict) or set(credentials) != set(FIELDS):
        raise CredentialError("Credentials file must contain the four template platform sections.")
    for platform, fields in FIELDS.items():
        section = credentials[platform]
        if not isinstance(section, dict) or set(section) - set(fields):
            raise CredentialError(f"Invalid fields in {platform}; use the template.")
        for field in fields:
            value = section.get(field, "")
            if not isinstance(value, str):
                raise CredentialError(f"{platform}.{field} must be a string.")
            if field != "api_key" and not value.strip():
                raise CredentialError(f"Missing {platform}.{field}.")
    return credentials


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


class PlatformSession:
    """One platform session; credentials and returned tokens stay in process memory."""

    def __init__(self, platform: str, credentials: dict[str, dict[str, str]]) -> None:
        if platform not in BASES:
            raise CredentialError("Unknown platform.")
        self.platform = platform
        self._credentials = credentials[platform]
        self._headers: dict[str, str] = {}
        self._opener = urllib.request.build_opener(
            NoRedirect(), urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar())
        )
        self._logged_in = False

    def _send(self, url: str, method: str, payload: Any = None,
              headers: dict[str, str] | None = None, raw_body: bytes | None = None,
              timeout: int = 45) -> Any:
        request_headers = {"Accept": "application/json", **(headers or {})}
        body = raw_body
        if payload is not None:
            if raw_body is not None:
                raise CredentialError("Choose either JSON payload or raw body.")
            body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
            request_headers.setdefault("Content-Type", "application/json")
        request = urllib.request.Request(url, data=body, headers=request_headers, method=method)
        try:
            with self._opener.open(request, timeout=timeout) as response:
                raw = response.read()
            return json.loads(raw) if raw else {}
        except urllib.error.HTTPError as exc:
            raise CredentialError(f"{self.platform}: HTTP {exc.code}.") from None
        except (OSError, ValueError):
            raise CredentialError(f"{self.platform}: connection failed or invalid response.") from None

    def _expect_code(self, response: Any, code: str) -> dict:
        if not isinstance(response, dict) or str(response.get("code")) != code:
            raise CredentialError(f"{self.platform}: API rejected the request; check account and permissions.")
        return response

    def login(self) -> None:
        """Authenticate independently, using only fixed platform HTTPS origins."""
        user = self._credentials
        if self.platform in ("facemarket", "manager"):
            login = self._expect_code(self._send(LOGIN_URL, "POST", {
                "email": user["email"], "password": user["password"], "source": "vivalive-manager"
            }), "0")
            login_code = (login.get("data") or {}).get("code")
            if not login_code:
                raise CredentialError(f"{self.platform}: no login code returned.")
            token = self._expect_code(self._send(TOKEN_URL, "POST", {"code": login_code}, {"appid": "vih"}), "0")
            if self.platform == "manager":
                access_token = (token.get("data") or {}).get("accessToken")
                if not access_token:
                    raise CredentialError("manager: no access token returned.")
                self._headers = {"Authorization": f"Bearer {access_token}"}
            else:
                self._headers = {"appid": "vih"}
        elif self.platform == "fastdh":
            self._send(BASES[self.platform] + "/api/auth/login", "POST", {
                "username": user["username"], "password": user["password"]
            })
            me = self._send(BASES[self.platform] + "/api/auth/me", "GET")
            if not isinstance(me, dict) or not me.get("user"):
                raise CredentialError("fastdh: authenticated user not returned.")
        else:
            self._expect_code(self._send(BASES[self.platform] + "/admin-auth/v1/login", "POST", {
                "username": user["username"], "password": user["password"]
            }), "10000")
        self._logged_in = True

    def request(self, path: str, method: str = "GET", payload: Any = None,
                headers: dict[str, str] | None = None, raw_body: bytes | None = None,
                timeout: int = 45) -> Any:
        """Call a verified relative API path. Inspect the business response before saving again."""
        if not path.startswith("/") or path.startswith("//") or "\\" in path:
            raise CredentialError("Use a relative API path beginning with one slash.")
        if not self._logged_in:
            self.login()
        return self._send(BASES[self.platform] + path, method, payload,
                          {**self._headers, **(headers or {})}, raw_body, timeout)

    def probe(self) -> None:
        """Verify a read-only business request after login, without outputting its data."""
        if self.platform == "facemarket":
            self._expect_code(self.request("/vih/asset/avatar/v2/ttsConfig/list"), "0")
        elif self.platform == "fastdh":
            result = self.request("/api/fastdh/bot-profiles")
            if not isinstance(result, dict) or not isinstance(result.get("bot_profiles"), list):
                raise CredentialError("fastdh: Agent list not returned.")
        elif self.platform == "manager":
            self._expect_code(self.request("/live-rooms?page=1&pageSize=1"), "0")
        else:
            self._expect_code(self.request("/live-room/v1/list", "POST", {"pageNo": 1, "pageSize": 1}), "10000")


def initialize(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    except FileExistsError:
        raise CredentialError("Credentials file already exists; edit it in place.") from None
    with os.fdopen(fd, "w", encoding="utf-8") as destination:
        destination.write(TEMPLATE_PATH.read_text(encoding="utf-8"))
    print(f"Created template: {path}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("init", "check", "probe"))
    parser.add_argument("--file", type=Path, help=f"Override {ENV_PATH} or the default file location")
    args = parser.parse_args()
    try:
        if args.command == "init":
            initialize(credential_path(args.file))
            return 0
        credentials = load_credentials(args.file)
        if args.command == "check":
            print("OK: all four platform credential sections are filled. No network request made.")
            return 0
        failures = 0
        for platform in FIELDS:
            try:
                PlatformSession(platform, credentials).probe()
                print(f"OK: {platform} login and read-only check")
            except CredentialError as exc:
                print(f"ERROR: {exc}", file=sys.stderr)
                failures += 1
        return int(failures > 0)
    except (CredentialError, OSError) as exc:
        print(f"ERROR: {exc}" if isinstance(exc, CredentialError) else "ERROR: cannot initialize credentials file.", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
