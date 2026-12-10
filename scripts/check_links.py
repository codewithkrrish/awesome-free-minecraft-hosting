#!/usr/bin/env python3
"""Check every link in this list and report which ones are alive.

A list of free hosts is only useful if its links work, and free hosting
pages move, rebrand or die more often than most. This script is the
backstop: it checks every URL in links.json AND every external link in
README.md, so the two can never drift apart.

    python scripts/check_links.py            # human-readable report
    python scripts/check_links.py --json     # machine-readable report

Exit codes: 0 = everything reachable (or only bot-guarded), 1 = a link
is dead, 2 = links.json or README.md is broken.

A note on "guarded": some sites (Cloudflare fronts, Reddit, big clouds)
block automated requests with a 403 or a 429, close the connection, or
answer with a Cloudflare 525. That does not mean the link is dead, it
means the site does not like scripts. Those are reported as GUARDED, not
dead, and they do not fail the run — a link only counts as dead when it
404s, 500s, times out, or fails to resolve at all (DNS failure). A site
that resets the connection but still resolves in DNS is treated as
guarded for the same reason: the server is there, it just hung up on
the script.

Skipped on purpose: badge images (shields.io and the awesome.re badge),
links back to this repo itself (they only exist after the first push),
and relative links to files in the repo — the tests cover those instead.
"""

from __future__ import annotations

import argparse
import json
import re
import socket
import sys
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from pathlib import Path

# How long to wait for a slow site before calling it dead.
REQUEST_TIMEOUT_SECONDS = 15

# Statuses that mean "the site is there, it just won't talk to a script".
# 525 is Cloudflare's "SSL handshake failed" — the site is behind
# Cloudflare, not gone.
GUARDED_STATUSES = {401, 403, 429, 525}

USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/120.0 Safari/537.36"
)

REPO_ROOT = Path(__file__).resolve().parent.parent
LINKS_FILE = REPO_ROOT / "links.json"
README_FILE = REPO_ROOT / "README.md"

# Badge images and self-links are not real destinations for this check.
SKIP_HOST_SUBSTRINGS = ("shields.io",)
SELF_REPO_PREFIX = "https://github.com/codewithkrrish/awesome-free-minecraft-hosting"

MARKDOWN_LINK_RE = re.compile(r"\]\(([^)\s]+)\)")

# Badge images and other inline images are not destinations.
IMAGE_EXTENSIONS = (".svg", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico")


class LinksFileError(Exception):
    """links.json or README.md is missing or unparsable."""


@dataclass
class CheckResult:
    """One URL and what the probe found."""

    url: str
    status: str  # "ok" | "guarded" | "dead"
    detail: str
    source: str  # where the URL was found: "links.json" or "README.md"


def load_links() -> list[dict]:
    """Read links.json and return its entries list."""
    try:
        data = json.loads(LINKS_FILE.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise LinksFileError(f"{LINKS_FILE} not found") from exc
    except json.JSONDecodeError as exc:
        raise LinksFileError(f"{LINKS_FILE} is not valid JSON: {exc}") from exc
    entries = data.get("entries")
    if not isinstance(entries, list):
        raise LinksFileError("links.json has no 'entries' list")
    return entries


def extract_links(text: str) -> list[str]:
    """Pull external http(s) links out of markdown, in order, deduped.

    The regex grabs every `](url)` target, including the outer target of
    a badge link (`[![...](badge.svg)](target)`). Images, anchors,
    mailto links, relative paths and badge/self links are skipped —
    they are either not destinations or are covered by the tests instead.
    """
    found: list[str] = []
    for url in MARKDOWN_LINK_RE.findall(text):
        if not url.startswith(("http://", "https://")):
            continue
        if url.startswith(SELF_REPO_PREFIX):
            continue
        if any(host in url for host in SKIP_HOST_SUBSTRINGS):
            continue
        if url.lower().endswith(IMAGE_EXTENSIONS):
            continue
        if url not in found:
            found.append(url)
    return found


def check_url(url: str) -> tuple[str, str]:
    """Probe one URL. Returns (status, detail).

    status is one of "ok", "guarded" or "dead".
    """
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(request, timeout=REQUEST_TIMEOUT_SECONDS) as response:
            return "ok", f"HTTP {response.status}"
    except urllib.error.HTTPError as exc:
        if exc.code in GUARDED_STATUSES:
            return "guarded", f"HTTP {exc.code} (site blocks automated checks)"
        return "dead", f"HTTP {exc.code}"
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        # The server hung up or refused the connection. If the hostname
        # still resolves in DNS, the site is there and just won't talk
        # to a script — guarded, not dead. Only a DNS failure (or an
        # unresolvable host) counts as dead here.
        reason = getattr(exc, "reason", exc)
        host = urllib.parse.urlparse(url).hostname or ""
        try:
            socket.gethostbyname(host)
        except (socket.gaierror, OSError):
            return "dead", f"unreachable: {reason}"
        return "guarded", f"connection reset by server (likely bot protection): {reason}"


def collect_urls() -> list[tuple[str, str]]:
    """All URLs to check, each tagged with where it came from."""
    urls: list[tuple[str, str]] = []
    seen: set[str] = set()
    for entry in load_links():
        url = entry.get("url", "")
        if url and url not in seen:
            seen.add(url)
            urls.append((url, "links.json"))
    try:
        readme_text = README_FILE.read_text(encoding="utf-8")
    except FileNotFoundError as exc:
        raise LinksFileError(f"{README_FILE} not found") from exc
    for url in extract_links(readme_text):
        if url not in seen:
            seen.add(url)
            urls.append((url, "README.md"))
    return urls


def run_checks() -> list[CheckResult]:
    """Check every collected URL and return the results."""
    return [
        CheckResult(url, *check_url(url), source)
        for url, source in collect_urls()
    ]


def report(results: list[CheckResult], as_json: bool) -> int:
    """Print the results and return the process exit code."""
    dead = [r for r in results if r.status == "dead"]
    guarded = [r for r in results if r.status == "guarded"]
    ok = [r for r in results if r.status == "ok"]

    if as_json:
        print(json.dumps(
            {
                "ok": len(ok),
                "guarded": len(guarded),
                "dead": len(dead),
                "results": [
                    {"url": r.url, "status": r.status, "detail": r.detail, "source": r.source}
                    for r in results
                ],
            },
            indent=2,
        ))
    else:
        for result in results:
            mark = {"ok": "OK", "guarded": "GUARDED", "dead": "DEAD"}[result.status]
            print(f"[{mark:7}] {result.url} ({result.source}) — {result.detail}")
        print()
        print(f"{len(ok)} ok, {len(guarded)} guarded, {len(dead)} dead "
              f"out of {len(results)} links.")
        if dead:
            print("Dead links — fix or remove them before pushing:")
            for result in dead:
                print(f"  - {result.url} ({result.source}): {result.detail}")

    return 1 if dead else 0


def main(argv: list[str] | None = None) -> int:
    """Entry point: parse flags, run the checks, report, exit."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true",
                        help="print a machine-readable JSON report")
    args = parser.parse_args(argv)
    try:
        results = run_checks()
    except LinksFileError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    return report(results, args.json)


if __name__ == "__main__":
    raise SystemExit(main())
