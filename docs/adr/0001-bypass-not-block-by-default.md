---
status: accepted
---

# Bypass (Direct) is the default mechanism; Block is opt-in

The project saves Proxy GBs by sending Background traffic (mainly Brave's services) Direct via `--proxy-bypass-list`, rather than blocking it with `browser.block_urls`. Blocking would save the same Proxy bandwidth, but a blocked request never completes, so it can break pages or captcha flows in ways that are hard to trace. A bypassed request still succeeds, just over the ISP. Blocking stays available as an explicit, opt-in, separately curated list.

## Consequences

- `exclude=` is deliberately lenient: removing a host that isn't in the list is a silent no-op, and the host stays Direct. The user prefers that over raising an error.
- Chromium's bypass list only applies when the proxy is set with `--proxy-server` (as Botasaurus does). Proxies configured through a browser extension are not supported.
