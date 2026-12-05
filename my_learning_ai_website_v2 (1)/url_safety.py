"""Safe parsing helpers for links submitted to My Learning AI."""
from __future__ import annotations

import ipaddress
import re
from urllib.parse import parse_qs, urlsplit, urlunsplit


def validate_public_url(raw_url: str) -> str:
    """Accept HTTPS public URLs only; reject local/private targets before provider fetch."""
    value = raw_url.strip()
    if not value or len(value) > 2048 or any(ord(ch) < 32 or ch.isspace() for ch in value):
        raise ValueError("Enter a valid public HTTPS link (up to 2,048 characters).")

    try:
        parsed = urlsplit(value)
        hostname = (parsed.hostname or "").rstrip(".").lower()
        port = parsed.port
    except ValueError as exc:
        raise ValueError("Use a valid public HTTPS webpage or YouTube video link.") from exc

    if parsed.scheme.lower() != "https" or not hostname or parsed.username or parsed.password:
        raise ValueError("Use a valid public HTTPS webpage or YouTube video link.")
    if port not in (None, 443):
        raise ValueError("Only standard public HTTPS links are supported.")
    if hostname in {"localhost", "localhost.localdomain"} or hostname.endswith((".localhost", ".local", ".internal", ".test")):
        raise ValueError("Private or local network links are not allowed.")

    try:
        ip = ipaddress.ip_address(hostname)
    except ValueError:
        ip = None
    if ip is not None and not ip.is_global:
        raise ValueError("Private or local network links are not allowed.")

    # Reject malformed host labels and dotless local machine names.
    if ip is None and ("." not in hostname or not re.fullmatch(r"[a-z0-9.-]+", hostname)):
        raise ValueError("Use a valid public website address.")

    return urlunsplit(("https", parsed.netloc, parsed.path or "/", parsed.query, ""))


def normalize_youtube_url(raw_url: str) -> str | None:
    """Return a canonical public YouTube watch URL, or None for other public URLs."""
    parsed = urlsplit(raw_url)
    host = (parsed.hostname or "").lower().rstrip(".")
    allowed_hosts = {
        "youtube.com", "www.youtube.com", "m.youtube.com", "youtu.be",
        "www.youtube-nocookie.com", "youtube-nocookie.com",
    }
    if host not in allowed_hosts:
        return None

    video_id = ""
    if host == "youtu.be":
        video_id = parsed.path.strip("/").split("/")[0]
    elif parsed.path == "/watch":
        video_id = parse_qs(parsed.query).get("v", [""])[0]
    elif parsed.path.startswith(("/shorts/", "/embed/", "/live/")):
        parts = parsed.path.strip("/").split("/")
        if len(parts) >= 2:
            video_id = parts[1]

    if not re.fullmatch(r"[A-Za-z0-9_-]{11}", video_id):
        raise ValueError("That YouTube link does not look like a valid video URL. Use a public video, not a private or unlisted one.")
    return f"https://www.youtube.com/watch?v={video_id}"
