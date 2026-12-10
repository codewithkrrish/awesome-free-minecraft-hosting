"""Tests for scripts/check_links.py and for the list itself.

Only the parsing and the status logic are tested here — the live network
is not a test dependency. Where a fetch is involved, urlopen is mocked.
The list-shape tests (links.json well-formed, README links all present
in links.json) run offline against the real files.
"""

from __future__ import annotations

import json
import sys
import urllib.error
from pathlib import Path
from unittest.mock import MagicMock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import check_links  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parents[1]


# --- extract_links -------------------------------------------------------


def test_extract_links_finds_markdown_links() -> None:
    text = "- [Aternos](https://aternos.org) — the one.\n"
    assert check_links.extract_links(text) == ["https://aternos.org"]


def test_extract_links_dedupes_and_keeps_order() -> None:
    text = (
        "[a](https://example.com/one) [b](https://example.com/two) "
        "[a again](https://example.com/one)"
    )
    assert check_links.extract_links(text) == [
        "https://example.com/one",
        "https://example.com/two",
    ]


def test_extract_links_skips_images_anchors_and_mailto() -> None:
    text = (
        "![badge](https://example.com/badge.svg)\n"
        "[section](#my-setup)\n"
        "[mail](mailto:someone@example.com)\n"
        "[real](https://example.com/real)\n"
    )
    assert check_links.extract_links(text) == ["https://example.com/real"]


def test_extract_links_ignores_non_http() -> None:
    assert check_links.extract_links("[local](CONTRIBUTING.md)") == []


def test_extract_links_keeps_badge_target_but_not_badge_image() -> None:
    text = "[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)"
    assert check_links.extract_links(text) == ["https://awesome.re"]


def test_extract_links_skips_self_repo_links() -> None:
    text = (
        "[workflow](https://github.com/codewithkrrish/"
        "awesome-free-minecraft-hosting/actions/workflows/links.yml)"
    )
    assert check_links.extract_links(text) == []


def test_extract_links_skips_shields() -> None:
    text = "[badge](https://img.shields.io/badge/x-y-green)"
    assert check_links.extract_links(text) == []


# --- check_url (mocked network) ------------------------------------------


def _mock_response(status: int) -> MagicMock:
    response = MagicMock()
    response.status = status
    response.__enter__.return_value = response
    return response


def test_check_url_ok_on_200() -> None:
    with patch.object(
        check_links.urllib.request, "urlopen",
        return_value=_mock_response(200),
    ):
        status, detail = check_links.check_url("https://example.com")
    assert status == "ok"
    assert "200" in detail


def test_check_url_guarded_on_403() -> None:
    error = urllib.error.HTTPError("https://example.com", 403, "Forbidden", None, None)
    with patch.object(
        check_links.urllib.request, "urlopen", side_effect=error
    ):
        status, _ = check_links.check_url("https://example.com")
    assert status == "guarded"


def test_check_url_dead_on_404() -> None:
    error = urllib.error.HTTPError("https://example.com", 404, "Not Found", None, None)
    with patch.object(
        check_links.urllib.request, "urlopen", side_effect=error
    ):
        status, _ = check_links.check_url("https://example.com")
    assert status == "dead"


def test_check_url_guarded_on_525() -> None:
    error = urllib.error.HTTPError(
        "https://example.com", 525, "SSL Handshake Failed", None, None
    )
    with patch.object(
        check_links.urllib.request, "urlopen", side_effect=error
    ):
        status, _ = check_links.check_url("https://example.com")
    assert status == "guarded"


def test_check_url_guarded_when_server_resets_but_dns_resolves() -> None:
    with (
        patch.object(
            check_links.urllib.request, "urlopen",
            side_effect=urllib.error.URLError("Remote end closed connection"),
        ),
        patch.object(check_links.socket, "gethostbyname", return_value="93.184.216.34"),
    ):
        status, _ = check_links.check_url("https://example.com")
    assert status == "guarded"


def test_check_url_dead_on_dns_failure() -> None:
    import socket

    with (
        patch.object(
            check_links.urllib.request, "urlopen",
            side_effect=urllib.error.URLError("Name or service not known"),
        ),
        patch.object(
            check_links.socket, "gethostbyname",
            side_effect=socket.gaierror("Name or service not known"),
        ),
    ):
        status, _ = check_links.check_url("https://no-such-host.example")
    assert status == "dead"


# --- the list itself -------------------------------------------------------


def _load_links_json() -> dict:
    return json.loads((REPO_ROOT / "links.json").read_text(encoding="utf-8"))


def test_links_json_is_well_formed() -> None:
    data = _load_links_json()
    assert isinstance(data["categories"], list) and data["categories"]
    assert isinstance(data["entries"], list) and len(data["entries"]) >= 10
    assert data["meta"]["list"] == "awesome-free-minecraft-hosting"
    assert data["meta"]["updated"] == "2026-12-10"


def test_every_entry_has_name_url_category_and_note() -> None:
    data = _load_links_json()
    for entry in data["entries"]:
        assert entry["name"].strip(), entry
        assert entry["url"].startswith("https://"), entry
        assert entry["category"] in data["categories"], entry
        assert entry["note"].strip(), entry


def test_no_duplicate_urls_in_links_json() -> None:
    data = _load_links_json()
    urls = [entry["url"] for entry in data["entries"]]
    assert len(urls) == len(set(urls))


def test_every_readme_link_is_in_links_json() -> None:
    """The README must never link somewhere links.json doesn't track."""
    readme_text = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
    readme_urls = set(check_links.extract_links(readme_text))
    listed_urls = {entry["url"] for entry in _load_links_json()["entries"]}
    missing = readme_urls - listed_urls
    assert not missing, f"README links missing from links.json: {missing}"


def test_readme_has_a_section_per_free_host() -> None:
    readme_text = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
    for host in ("PowerUpStack", "Aternos", "FreeMcServer", "FalixNodes",
                 "Minehut", "Minefort", "Kixa"):
        assert f"## {host}" in readme_text, f"missing section: {host}"


def test_readme_comparison_table_names_every_host() -> None:
    readme_text = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
    table = readme_text.split("## Pick in 30 seconds")[1].split("## Contents")[0]
    for host in ("PowerUpStack", "Aternos", "FreeMcServer", "FalixNodes",
                 "Minehut", "Minefort", "Kixa"):
        assert host in table, f"{host} missing from comparison table"


def test_repo_files_exist() -> None:
    for name in ("README.md", "LICENSE", "CONTRIBUTING.md", "links.json",
                 "scripts/check_links.py", ".github/workflows/links.yml",
                 "docs/link-check-2026-12-10.md"):
        assert (REPO_ROOT / name).is_file(), f"missing file: {name}"
