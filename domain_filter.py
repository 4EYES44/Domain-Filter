"""
domain_filter.py
================

Reusable domain filter for Botasaurus (and any Chromium-based) projects.

Goal
----
Save GBs on paid proxy services by routing bandwidth-heavy "junk" domains
(ads, trackers, analytics, fonts, Chrome update/CRX traffic, error
reporting, etc.) through the *local* ISP (DIRECT) while still sending the
real target site through the paid proxy.

How it works
------------
Chromium supports a native command-line flag:

    --proxy-bypass-list="*.foo.com;*.bar.net;..."

Any request whose host matches a pattern in that list bypasses the proxy
entirely and uses the default OS network stack. Nothing gets "blocked",
so pages still fully load -- they just hit the bypassed hosts over your
normal internet connection.

Botasaurus forwards arbitrary Chrome flags through the `add_arguments`
kwarg on `@browser(...)`, so integration is a one-liner:

    from domain_filter import get_bypass_args

    browser_kwargs['add_arguments'] = get_bypass_args()

Customize per-project:

    get_bypass_args(extra=['*.tradingview.com'])
    get_bypass_args(exclude=['fonts.gstatic.com'])   # keep fonts proxied
    get_bypass_args(replace=['*.doubleclick.net'])   # fully custom list

Run this file directly to preview the generated flag:

    python domain_filter.py

Safety notes
------------
The default list is curated to be safe for crypto-exchange signup flows.
It intentionally does NOT include reCAPTCHA / hCaptcha / Cloudflare
challenge / Arkose Labs domains -- those must stay on the proxy so the
captcha is scored from the same IP geo as the signup request.
"""

from __future__ import annotations

from typing import Iterable, List, Optional


BANDWIDTH_BLOCKLIST: List[str] = [
    # ---- Google analytics / tag management --------------------------------
    "*.google-analytics.com",
    "*.analytics.google.com",
    "*.googletagmanager.com",
    "*.googletagservices.com",
    "stats.g.doubleclick.net",
    "region1.google-analytics.com",
    "region1.analytics.google.com",

    # ---- Google / DoubleClick ads ----------------------------------------
    "*.doubleclick.net",
    "*.googlesyndication.com",
    "*.googleadservices.com",
    "adservice.google.com",
    "pagead2.googlesyndication.com",

    # ---- Ad exchanges / ad networks --------------------------------------
    "*.adnxs.com",
    "*.criteo.com",
    "*.criteo.net",
    "*.taboola.com",
    "*.outbrain.com",
    "*.rubiconproject.com",
    "*.pubmatic.com",
    "*.openx.net",
    "*.adsrvr.org",
    "*.adform.net",
    "*.smartadserver.com",
    "*.scorecardresearch.com",
    "*.quantserve.com",
    "*.moatads.com",
    "*.adsafeprotected.com",
    "*.serving-sys.com",
    "*.casalemedia.com",
    "*.bidswitch.net",
    "*.yieldmo.com",
    "*.zemanta.com",

    # ---- Social pixels / widgets -----------------------------------------
    "connect.facebook.net",
    "*.facebook.net",
    "*.fbcdn.net",
    "platform.twitter.com",
    "syndication.twitter.com",
    "static.ads-twitter.com",
    "analytics.twitter.com",
    "px.ads.linkedin.com",
    "snap.licdn.com",
    "*.pinterest.com",
    "*.tiktokcdn.com",
    "analytics.tiktok.com",
    "business-api.tiktok.com",

    # ---- Product analytics / session replay / SaaS telemetry -------------
    "*.hotjar.com",
    "*.hotjar.io",
    "*.mixpanel.com",
    "*.segment.com",
    "*.segment.io",
    "*.amplitude.com",
    "*.fullstory.com",
    "*.clarity.ms",
    "*.intercom.io",
    "*.intercomcdn.com",
    "*.drift.com",
    "*.appsflyer.com",
    "*.branch.io",
    "*.kissmetrics.com",
    "*.optimizely.com",
    "*.heap.io",
    "*.heapanalytics.com",
    "*.matomo.cloud",
    "*.chartbeat.com",
    "*.chartbeat.net",
    "*.mouseflow.com",
    "*.smartlook.com",
    "*.crazyegg.com",
    "*.luckyorange.com",
    "*.mparticle.com",

    # ---- Error / APM reporting -------------------------------------------
    "*.sentry.io",
    "*.ingest.sentry.io",
    "*.bugsnag.com",
    "*.rollbar.com",
    "*.datadoghq.com",
    "*.datadoghq.eu",
    "*.newrelic.com",
    "*.nr-data.net",
    "*.logrocket.com",
    "*.logrocket.io",
    "*.raygun.io",

    # ---- Fonts / third-party static CDNs (heavy, geo-irrelevant) ---------
    # "fonts.googleapis.com",
    # "fonts.gstatic.com",
    "*.typekit.net",
    "use.typekit.net",
    "use.fontawesome.com",

    # ---- Chrome Web Store / Chrome update / CRX downloads ----------------
    # These can burn hundreds of MB per new browser profile.
    "clients2.google.com",
    "clients3.google.com",
    "clients4.google.com",
    "clients5.google.com",
    "clients6.google.com",
    "update.googleapis.com",
    "*.gvt1.com",
    "*.gvt2.com",
    "*.gstatic.com",
    "redirector.gvt1.com",

    # ---- Safe Browsing / telemetry / misc Google service URLs ------------
    "safebrowsing.googleapis.com",
    "*.safebrowsing.google.com",
    "incoming.telemetry.mozilla.org",
    "*.events.data.microsoft.com",
    "*.vortex.data.microsoft.com",

    # ---- Captcha SOLVER APIs (NOT the captcha widgets themselves) --------
    # These are the 3rd-party AI services that solve captchas for you.
    # The captcha *widget* (reCAPTCHA / hCaptcha / etc.) stays on the
    # proxy so the token is issued from the correct geo.
    "*.nocaptchaai.com",
    "*.capsolver.com",
    "*.2captcha.com",
    "*.anti-captcha.com",
    "*.anticaptcha.com",
    "*.capmonster.cloud",
    "*.deathbycaptcha.com",

    # ---- Misc video embeds / preview thumbnails --------------------------
    "*.ytimg.com",
    "i.ytimg.com",
    "*.vimeocdn.com",
    
    
    # ---- Brave telemetry & updates ──
    "*rewards.brave.com*",
    "*ads.brave.com*",
    "*brave-core-ext.s3.brave.com*",
    "*componentupdater.brave.com*",
    "*dict.brave.com*",
    "*go-updater.brave.com*",
    "*redirector.brave.com*",
    "*star-randsrv.bsg.brave.com*",
    "*usage-ping.brave.com*",
    "*collector.bsg.brave.com*",
    "*variations.brave.com*",
    "*p3a.brave.com*",
    "*p2a.brave.com*",
    "*laptop-updates.brave.com*",
    "*updates.bravesoftware.com*",
    "*static.brave.com*",
    "*cdn.brave.com*",
    "*cr.brave.com*",
    "*safebrowsing.brave.com*",
    "*tor.bravesoftware.com*",
    "*brave-today-cdn.brave.com*",
    "*pcdn.brave.com*",
    "*feed.brave.com*",
    "*images.pcdn.brave.com*",
]

# Fallback hard-block list:
# these are generally non-essential for core signup/login flows and can be
# blocked entirely if proxy bypass is not honored by the browser/proxy stack.
SAFE_HARD_BLOCKLIST: List[str] = [
    "*.google-analytics.com",
    "*.analytics.google.com",
    "*.googletagmanager.com",
    "*.googletagservices.com",
    "*.doubleclick.net",
    "*.googlesyndication.com",
    "*.googleadservices.com",
    "*.adnxs.com",
    "*.criteo.com",
    "*.criteo.net",
    "*.taboola.com",
    "*.outbrain.com",
    "*.rubiconproject.com",
    "*.pubmatic.com",
    "*.openx.net",
    "*.adsrvr.org",
    "*.adform.net",
    "*.smartadserver.com",
    "*.scorecardresearch.com",
    "*.quantserve.com",
    "*.moatads.com",
    "*.adsafeprotected.com",
    "*.serving-sys.com",
    "*.casalemedia.com",
    "*.bidswitch.net",
    "*.yieldmo.com",
    "*.zemanta.com",
    "*.hotjar.com",
    "*.hotjar.io",
    "*.mixpanel.com",
    "*.segment.com",
    "*.segment.io",
    "*.amplitude.com",
    "*.fullstory.com",
    "*.clarity.ms",
    "*.intercom.io",
    "*.intercomcdn.com",
    "*.drift.com",
    "*.appsflyer.com",
    "*.branch.io",
    "*.kissmetrics.com",
    "*.optimizely.com",
    "*.heap.io",
    "*.heapanalytics.com",
    "*.matomo.cloud",
    "*.chartbeat.com",
    "*.chartbeat.net",
    "*.mouseflow.com",
    "*.smartlook.com",
    "*.crazyegg.com",
    "*.luckyorange.com",
    "*.mparticle.com",
    "*.sentry.io",
    "*.ingest.sentry.io",
    "*.bugsnag.com",
    "*.rollbar.com",
    "*.datadoghq.com",
    "*.datadoghq.eu",
    "*.newrelic.com",
    "*.nr-data.net",
    "*.logrocket.com",
    "*.logrocket.io",
    "*.raygun.io",
    "*.rewards.brave.com",
    "*.ads.brave.com",
    "*.componentupdater.brave.com",
    "*.go-updater.brave.com",
    "*.usage-ping.brave.com",
    "*.collector.bsg.brave.com",
    "*.variations.brave.com",
    "*.p3a.brave.com",
    "*.p2a.brave.com",
    "*.laptop-updates.brave.com",
    "*.updates.bravesoftware.com",
    "*.brave-today-cdn.brave.com",
]

# Dedicated full Brave services hard-block.
# These broad patterns are meant for browser.block_urls(...), not proxy bypass.
BRAVE_SERVICE_HARD_BLOCKLIST: List[str] = [
    "*.brave.com",
    "*.bravesoftware.com",
    "*.bsg.brave.com",
    "*.pcdn.brave.com",
]


def _canonicalize_pattern(pattern: str) -> str:
    """
    Convert loose wildcard/domain input to Chromium bypass host style.

    Examples:
    - *ads.brave.com*  -> *.ads.brave.com
    - ads.brave.com*   -> ads.brave.com
    - https://foo.com/a -> foo.com
    """
    p = str(pattern).strip().lower()
    if not p:
        return ""

    # Keep only host-ish part if a URL-like value was provided.
    if "://" in p:
        p = p.split("://", 1)[1]
    p = p.split("/", 1)[0].split("?", 1)[0].split("#", 1)[0]

    # Convert common "contains-style" wildcard to domain wildcard.
    if p.startswith("*") and p.endswith("*") and "." in p:
        core = p.strip("*").lstrip(".")
        return f"*.{core}" if core else ""

    # Convert leading "*" to host wildcard format.
    if p.startswith("*") and not p.startswith("*."):
        core = p.lstrip("*").lstrip(".")
        p = f"*.{core}" if core else ""

    # Trailing wildcard is not useful for host matching.
    p = p.rstrip("*")
    return p


def _normalize(patterns: Iterable[str]) -> List[str]:
    """Trim whitespace, drop empties, de-duplicate while preserving order."""
    seen: set = set()
    out: List[str] = []
    for p in patterns:
        if p is None:
            continue
        p = _canonicalize_pattern(p)
        if not p:
            continue
        if p in seen:
            continue
        seen.add(p)
        out.append(p)
    return out


def build_proxy_bypass_list(
    extra: Optional[Iterable[str]] = None,
    exclude: Optional[Iterable[str]] = None,
    replace: Optional[Iterable[str]] = None,
) -> List[str]:
    """
    Return the final list of bypass host patterns.

    Parameters
    ----------
    extra : extra host patterns to add on top of the default list.
    exclude : patterns to remove from the default list (e.g. if a given
              site actually needs `fonts.gstatic.com` proxied).
    replace : if provided, ignore the default list entirely and use only
              these patterns (plus `extra`, minus `exclude`).
    """
    base = list(replace) if replace is not None else list(BANDWIDTH_BLOCKLIST)
    if extra:
        base.extend(extra)
    if exclude:
        excluded = {_canonicalize_pattern(p) for p in exclude}
        base = [p for p in base if p not in excluded]
    return _normalize(base)


def build_proxy_bypass_argument(
    extra: Optional[Iterable[str]] = None,
    exclude: Optional[Iterable[str]] = None,
    replace: Optional[Iterable[str]] = None,
) -> str:
    """Return the single `--proxy-bypass-list=...` Chrome flag string."""
    patterns = build_proxy_bypass_list(extra=extra, exclude=exclude, replace=replace)
    return "--proxy-bypass-list=" + ";".join(patterns)


def get_bypass_args(
    extra: Optional[Iterable[str]] = None,
    exclude: Optional[Iterable[str]] = None,
    replace: Optional[Iterable[str]] = None,
) -> List[str]:
    """
    Ready-to-use list for Botasaurus `add_arguments=`.

    Example
    -------
        from domain_filter import get_bypass_args

        browser_kwargs['add_arguments'] = get_bypass_args()
    """
    return [build_proxy_bypass_argument(extra=extra, exclude=exclude, replace=replace)]


def get_safe_block_urls(
    extra: Optional[Iterable[str]] = None,
    exclude: Optional[Iterable[str]] = None,
    include_brave_full: bool = True,
) -> List[str]:
    """
    Return URL wildcard patterns for browser.block_urls(...).

    Uses a conservative list of non-essential telemetry/ads domains.
    """
    base = list(SAFE_HARD_BLOCKLIST)
    if include_brave_full:
        base.extend(BRAVE_SERVICE_HARD_BLOCKLIST)
    if extra:
        base.extend(extra)
    if exclude:
        excluded = {_canonicalize_pattern(p) for p in exclude}
        base = [p for p in base if _canonicalize_pattern(p) not in excluded]

    normalized = _normalize(base)
    # browser.block_urls patterns are commonly used as *host* style.
    return [f"*{p.lstrip('*')}" if p.startswith("*.") else f"*{p}*" for p in normalized]


def get_brave_block_urls(
    extra: Optional[Iterable[str]] = None,
    exclude: Optional[Iterable[str]] = None,
) -> List[str]:
    """
    Return a full hard-block URL list for Brave background services only.
    """
    base = list(BRAVE_SERVICE_HARD_BLOCKLIST)
    if extra:
        base.extend(extra)
    if exclude:
        excluded = {_canonicalize_pattern(p) for p in exclude}
        base = [p for p in base if _canonicalize_pattern(p) not in excluded]
    normalized = _normalize(base)
    return [f"*{p.lstrip('*')}" if p.startswith("*.") else f"*{p}*" for p in normalized]


if __name__ == "__main__":
    patterns = build_proxy_bypass_list()
    print(f"Total bypass patterns: {len(patterns)}")
    print("-" * 60)
    for p in patterns:
        print(p)
    print("-" * 60)
    print("Chrome flag:")
    print(build_proxy_bypass_argument())
