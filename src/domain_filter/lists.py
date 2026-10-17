"""Curated domain lists.

Every entry is a bare **Domain entry** (``doubleclick.net``) and stands for that
domain *and* all of its subdomains. The builders in ``filters`` expand each
entry into the exact patterns Chromium / CDP need.

``BYPASS_DOMAINS`` is the main list: hosts sent Direct instead of through the
Proxy. ``BLOCK_DOMAINS`` / ``BRAVE_BLOCK_DOMAINS`` are opt-in and narrower:
hosts whose requests are never sent at all (see docs/adr/0001).
"""

from __future__ import annotations

# Captcha widgets are NOT in BYPASS_DOMAINS: whether to send them Direct is a
# per-site choice (some captchas compare the IP that loads the widget with the
# IP that submits the answer). Opt in with ``get_bypass_args(extra=CAPTCHA_WIDGET_DOMAINS)``.
#
# Not covered: reCAPTCHA's main widget is served from www.google.com/recaptcha,
# and Chromium host rules cannot target a path. Bypassing it would mean
# bypassing all of google.com, so it is deliberately left out.
# NOTE: the hCaptcha / Cloudflare / Arkose hosts below are unverified.
CAPTCHA_WIDGET_DOMAINS: tuple[str, ...] = (
    "recaptcha.net",
    "hcaptcha.com",
    "challenges.cloudflare.com",
    "arkoselabs.com",
)

BYPASS_DOMAINS: tuple[str, ...] = (
    # ---- Google analytics / tag management --------------------------------
    "google-analytics.com",
    "analytics.google.com",
    "googletagmanager.com",
    "googletagservices.com",
    "stats.g.doubleclick.net",
    "region1.google-analytics.com",
    "region1.analytics.google.com",

    # ---- Google / DoubleClick ads ----------------------------------------
    "doubleclick.net",
    "googlesyndication.com",
    "googleadservices.com",
    "adservice.google.com",
    "pagead2.googlesyndication.com",

    # ---- Ad exchanges / ad networks --------------------------------------
    "adnxs.com",
    "criteo.com",
    "criteo.net",
    "taboola.com",
    "outbrain.com",
    "rubiconproject.com",
    "pubmatic.com",
    "openx.net",
    "adsrvr.org",
    "adform.net",
    "smartadserver.com",
    "scorecardresearch.com",
    "quantserve.com",
    "moatads.com",
    "adsafeprotected.com",
    "serving-sys.com",
    "casalemedia.com",
    "bidswitch.net",
    "yieldmo.com",
    "zemanta.com",

    # ---- Social pixels / widgets -----------------------------------------
    "connect.facebook.net",
    "facebook.net",
    "fbcdn.net",
    "platform.twitter.com",
    "syndication.twitter.com",
    "static.ads-twitter.com",
    "analytics.twitter.com",
    "px.ads.linkedin.com",
    "snap.licdn.com",
    "pinterest.com",
    "tiktokcdn.com",
    "analytics.tiktok.com",
    "business-api.tiktok.com",

    # ---- Product analytics / session replay / SaaS telemetry -------------
    "hotjar.com",
    "hotjar.io",
    "mixpanel.com",
    "segment.com",
    "segment.io",
    "amplitude.com",
    "fullstory.com",
    "clarity.ms",
    "intercom.io",
    "intercomcdn.com",
    "drift.com",
    "appsflyer.com",
    "branch.io",
    "kissmetrics.com",
    "optimizely.com",
    "heap.io",
    "heapanalytics.com",
    "matomo.cloud",
    "chartbeat.com",
    "chartbeat.net",
    "mouseflow.com",
    "smartlook.com",
    "crazyegg.com",
    "luckyorange.com",
    "mparticle.com",

    # ---- Error / APM reporting -------------------------------------------
    "sentry.io",
    "ingest.sentry.io",
    "bugsnag.com",
    "rollbar.com",
    "datadoghq.com",
    "datadoghq.eu",
    "newrelic.com",
    "nr-data.net",
    "logrocket.com",
    "logrocket.io",
    "raygun.io",

    # ---- Fonts / third-party static CDNs (heavy, geo-irrelevant) ---------
    # "fonts.googleapis.com",
    # "fonts.gstatic.com",
    "typekit.net",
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
    "gvt1.com",
    "gvt2.com",
    "gstatic.com",
    "redirector.gvt1.com",

    # ---- Safe Browsing / telemetry / misc Google service URLs ------------
    "safebrowsing.googleapis.com",
    "safebrowsing.google.com",
    "incoming.telemetry.mozilla.org",
    "events.data.microsoft.com",
    "vortex.data.microsoft.com",

    # ---- Captcha SOLVER APIs (NOT the captcha widgets themselves) --------
    # These are the 3rd-party AI services that solve captchas for you.
    # The captcha *widget* (reCAPTCHA / hCaptcha / etc.) stays on the
    # proxy so the token is issued from the correct geo.
    "nocaptchaai.com",
    "capsolver.com",
    "2captcha.com",
    "anti-captcha.com",
    "anticaptcha.com",
    "capmonster.cloud",
    "deathbycaptcha.com",

    # ---- Misc video embeds / preview thumbnails --------------------------
    "ytimg.com",
    "i.ytimg.com",
    "vimeocdn.com",

    # ---- Brave telemetry & updates ──
    "rewards.brave.com",
    "ads.brave.com",
    "brave-core-ext.s3.brave.com",
    "componentupdater.brave.com",
    "dict.brave.com",
    "go-updater.brave.com",
    "redirector.brave.com",
    "star-randsrv.bsg.brave.com",
    "usage-ping.brave.com",
    "collector.bsg.brave.com",
    "variations.brave.com",
    "p3a.brave.com",
    "p2a.brave.com",
    "laptop-updates.brave.com",
    "updates.bravesoftware.com",
    "static.brave.com",
    "cdn.brave.com",
    "cr.brave.com",
    "safebrowsing.brave.com",
    "tor.bravesoftware.com",
    "brave-today-cdn.brave.com",
    "pcdn.brave.com",
    "feed.brave.com",
    "images.pcdn.brave.com",
)

BLOCK_DOMAINS: tuple[str, ...] = (
    "google-analytics.com",
    "analytics.google.com",
    "googletagmanager.com",
    "googletagservices.com",
    "doubleclick.net",
    "googlesyndication.com",
    "googleadservices.com",
    "adnxs.com",
    "criteo.com",
    "criteo.net",
    "taboola.com",
    "outbrain.com",
    "rubiconproject.com",
    "pubmatic.com",
    "openx.net",
    "adsrvr.org",
    "adform.net",
    "smartadserver.com",
    "scorecardresearch.com",
    "quantserve.com",
    "moatads.com",
    "adsafeprotected.com",
    "serving-sys.com",
    "casalemedia.com",
    "bidswitch.net",
    "yieldmo.com",
    "zemanta.com",
    "hotjar.com",
    "hotjar.io",
    "mixpanel.com",
    "segment.com",
    "segment.io",
    "amplitude.com",
    "fullstory.com",
    "clarity.ms",
    "intercom.io",
    "intercomcdn.com",
    "drift.com",
    "appsflyer.com",
    "branch.io",
    "kissmetrics.com",
    "optimizely.com",
    "heap.io",
    "heapanalytics.com",
    "matomo.cloud",
    "chartbeat.com",
    "chartbeat.net",
    "mouseflow.com",
    "smartlook.com",
    "crazyegg.com",
    "luckyorange.com",
    "mparticle.com",
    "sentry.io",
    "ingest.sentry.io",
    "bugsnag.com",
    "rollbar.com",
    "datadoghq.com",
    "datadoghq.eu",
    "newrelic.com",
    "nr-data.net",
    "logrocket.com",
    "logrocket.io",
    "raygun.io",
    "rewards.brave.com",
    "ads.brave.com",
    "componentupdater.brave.com",
    "go-updater.brave.com",
    "usage-ping.brave.com",
    "collector.bsg.brave.com",
    "variations.brave.com",
    "p3a.brave.com",
    "p2a.brave.com",
    "laptop-updates.brave.com",
    "updates.bravesoftware.com",
    "brave-today-cdn.brave.com",
)

BRAVE_BLOCK_DOMAINS: tuple[str, ...] = (
    "brave.com",
    "bravesoftware.com",
    "bsg.brave.com",
    "pcdn.brave.com",
)
