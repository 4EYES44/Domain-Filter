"""Seam: ``get_safe_block_urls`` / ``get_brave_block_urls`` (opt-in, narrower than bypass).

Patterns are for ``browser.block_urls(...)`` (CDP ``Network.setBlockedURLs``)."""

from __future__ import annotations

from domain_filter import (
    CAPTCHA_WIDGET_DOMAINS,
    get_brave_block_urls,
    get_bypass_args,
    get_safe_block_urls,
)


def bypass_hosts() -> set[str]:
    (flag,) = get_bypass_args()
    return set(flag.split("=", 1)[1].split(";"))


def test_returns_a_list_of_url_patterns():
    urls = get_safe_block_urls()

    assert isinstance(urls, list)
    assert urls
    assert all(isinstance(u, str) and u.startswith("*://") and u.endswith("/*") for u in urls)


def test_a_domain_entry_blocks_the_bare_domain_and_its_subdomains():
    urls = get_safe_block_urls()

    assert "*://doubleclick.net/*" in urls
    assert "*://*.doubleclick.net/*" in urls


def test_patterns_are_not_duplicated():
    urls = get_safe_block_urls()

    assert len(urls) == len(set(urls))


def test_brave_services_are_blocked_entirely_by_default():
    urls = get_safe_block_urls()

    assert "*://brave.com/*" in urls
    assert "*://*.brave.com/*" in urls
    assert "*://*.bravesoftware.com/*" in urls


def test_include_brave_full_false_keeps_only_brave_telemetry_hosts():
    urls = get_safe_block_urls(include_brave_full=False)

    assert "*://*.brave.com/*" not in urls
    assert "*://*.bravesoftware.com/*" not in urls
    assert "*://*.usage-ping.brave.com/*" in urls


def test_extra_and_exclude_work_like_the_bypass_api():
    urls = get_safe_block_urls(extra=["tradingview.com"], exclude=["doubleclick.net"])

    assert "*://tradingview.com/*" in urls
    assert "*://*.tradingview.com/*" in urls
    assert "*://doubleclick.net/*" not in urls
    assert "*://*.doubleclick.net/*" not in urls


def test_exclude_of_an_unknown_host_is_a_silent_noop():
    assert get_safe_block_urls(exclude=["not-in-the-list.example"]) == get_safe_block_urls()


def test_block_list_never_contains_captcha_widgets():
    urls = get_safe_block_urls()

    for domain in CAPTCHA_WIDGET_DOMAINS:
        assert f"*://{domain}/*" not in urls
        assert f"*://*.{domain}/*" not in urls


def test_block_list_never_blocks_captcha_solver_apis():
    # Blocking a solver API would silently break the scraper; those are bypass-only.
    urls = get_safe_block_urls()

    assert "*://2captcha.com/*" not in urls
    assert "*://*.capsolver.com/*" not in urls


def test_block_list_is_narrower_than_the_bypass_list():
    # Every non-Brave-full entry we would block is also a bypass entry, but the
    # bypass list is strictly larger: blocking is the riskier, smaller set.
    blocked = {
        u[len("*://"):-len("/*")]
        for u in get_safe_block_urls(include_brave_full=False)
        if not u.startswith("*://*.")
    }

    assert blocked <= bypass_hosts()
    assert len(blocked) < len(bypass_hosts()) / 2


def test_brave_block_urls_cover_only_brave_services():
    urls = get_brave_block_urls()

    assert "*://brave.com/*" in urls
    assert "*://*.brave.com/*" in urls
    assert "*://*.bravesoftware.com/*" in urls
    assert not any("doubleclick" in u for u in urls)


def test_brave_block_urls_support_extra_and_exclude():
    urls = get_brave_block_urls(extra=["brave.io"], exclude=["bravesoftware.com"])

    assert "*://brave.io/*" in urls
    assert "*://bravesoftware.com/*" not in urls
    assert "*://*.bravesoftware.com/*" not in urls
