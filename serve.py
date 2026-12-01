#!/usr/bin/env python3
"""
Local UTF-8 static server for Board Exam Study Hub.

- Binds to 127.0.0.1 on port 8797 by default (override via PORT env var or --port).
- Serves the repository directory as the web root.
- Optionally mounts a private external media directory at /media/ via STUDY_MEDIA_DIR.
- Contains zero hardcoded personal paths and uses only the Python 3 standard library.
"""

from __future__ import annotations

import argparse
import mimetypes
import os
import posixpath
import sys
from http import HTTPStatus
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlsplit


DEFAULT_HOST = "127.0.0.1"
DEFAULT_PORT = 8797
MEDIA_URL_PREFIX = "/media/"

TEXT_MIME_PREFIXES = (
    "text/",
    "application/javascript",
    "application/json",
    "application/xml",
    "image/svg+xml",
)


def _resolve_media_dir(raw_dir: str | None) -> Path | None:
    if not raw_dir:
        return None
    candidate = Path(raw_dir).expanduser().resolve()
    if candidate.is_dir():
        return candidate
    return None


def _safe_join(base_dir: Path, rel_url_path: str) -> Path | None:
    """Resolve a URL path under base_dir while blocking directory traversal."""
    normalized = posixpath.normpath(unquote(rel_url_path)).lstrip("/")
    if normalized in ("", "."):
        return base_dir
    parts = [p for p in normalized.split("/") if p and p not in (".", "..")]
    target = (base_dir / Path(*parts)).resolve()
    try:
        target.relative_to(base_dir)
    except ValueError:
        return None
    return target


class StudyHubHandler(SimpleHTTPRequestHandler):
    """Static file handler with explicit UTF-8 headers and optional /media/ mount."""

    media_dir: Path | None = None

    def end_headers(self) -> None:
        self.send_header("Cache-Control", "no-store, must-revalidate")
        self.send_header("X-Content-Type-Options", "nosniff")
        super().end_headers()

    def guess_type(self, path: str | os.PathLike[str]) -> str:
        ctype, _ = mimetypes.guess_type(str(path))
        if not ctype:
            ctype = "application/octet-stream"
        if any(ctype.startswith(prefix) for prefix in TEXT_MIME_PREFIXES):
            return f"{ctype}; charset=utf-8"
        return ctype

    def translate_path(self, path: str) -> str:
        parsed = urlsplit(path).path
        if parsed == "/media" or parsed.startswith(MEDIA_URL_PREFIX):
            if self.media_dir is None:
                # Point to a guaranteed non-existent path so BaseHandler returns 404.
                return str(Path(self.directory) / "__study_media_not_configured__")
            rel = parsed[len(MEDIA_URL_PREFIX) :] if parsed.startswith(MEDIA_URL_PREFIX) else ""
            resolved = _safe_join(self.media_dir, rel)
            if resolved is None:
                return str(Path(self.directory) / "__invalid_media_path__")
            return str(resolved)
        return super().translate_path(path)

    def do_GET(self) -> None:
        parsed = urlsplit(self.path).path
        if (parsed == "/media" or parsed.startswith(MEDIA_URL_PREFIX)) and self.media_dir is None:
            self.send_error(
                HTTPStatus.NOT_FOUND,
                "STUDY_MEDIA_DIR is not set or does not exist.",
            )
            return
        super().do_GET()


def main() -> int:
    parser = argparse.ArgumentParser(description="Board Exam Study Hub local static server")
    parser.add_argument(
        "--host",
        default=os.environ.get("HOST", DEFAULT_HOST),
        help=f"Host interface to bind (default: {DEFAULT_HOST})",
    )
    parser.add_argument(
        "--port",
        type=int,
        default=int(os.environ.get("PORT", DEFAULT_PORT)),
        help=f"Port to listen on (default: {DEFAULT_PORT})",
    )
    parser.add_argument(
        "--media-dir",
        default=os.environ.get("STUDY_MEDIA_DIR", ""),
        help="Optional external media directory mounted at /media/ (default: STUDY_MEDIA_DIR env var)",
    )
    args = parser.parse_args()

    root_dir = Path(__file__).resolve().parent
    media_dir = _resolve_media_dir(args.media_dir)

    class BoundHandler(StudyHubHandler):
        def __init__(self, *h_args, **h_kwargs):
            super().__init__(*h_args, directory=str(root_dir), **h_kwargs)

    BoundHandler.media_dir = media_dir

    mimetypes.init()
    mimetypes.add_type("text/markdown", ".md")
    mimetypes.add_type("application/javascript", ".js")
    mimetypes.add_type("text/css", ".css")

    server = ThreadingHTTPServer((args.host, args.port), BoundHandler)
    print(f"Board Exam Study Hub server running at http://{args.host}:{args.port}/index.html")
    print(f"Web root: {root_dir}")
    if media_dir:
        print(f"Media mount (/media/): {media_dir}")
    else:
        print("Media mount (/media/): disabled (set STUDY_MEDIA_DIR to enable)")
    print("Press Ctrl+C to stop.")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
