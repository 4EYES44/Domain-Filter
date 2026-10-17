# Domain-Filter

Many proxy providers don't offer domain filtering in their plans, or don't do it well. `domain-filter` gives you that on your side, in a simple way, with no provider support needed.

Save GBs on a metered proxy. Chromium-based browsers (Brave especially) make a lot of background requests — updates, telemetry, ads, analytics — and every byte goes through your paid proxy. `domain-filter` builds the Chromium flag that sends those hosts over **your own connection** instead, while the site you are scraping still uses the proxy.

Made for [Botasaurus](https://github.com/omkarcloud/botasaurus). Plain Selenium is untested and not supported.

## Install

```bash
pip install git+https://github.com/4EYES44/Domain-Filter
```

Python 3.12+, no dependencies.

## Use

```python
from domain_filter import get_bypass_args, get_safe_block_urls

bypass_args = get_bypass_args()
browser_kwargs["add_arguments"].extend(bypass_args)
```

Customise per call:

```python
get_bypass_args(extra=["tradingview.com"])      # also send this Direct
get_bypass_args(exclude=["doubleclick.net"])    # drop it from the list
get_bypass_args(replace=["only-this.com"])      # ignore the default list
```

Preview the generated flag:

```bash
domain-filter
```

## Bypass vs block

- **Bypass** (default, `get_bypass_args`): the request still happens and the response still arrives, just over your ISP instead of the proxy.
- **Block** (opt-in, `get_safe_block_urls`): the request is never sent. Pass it to the browser yourself:

  ```python
  driver.block_urls(get_safe_block_urls())
  ```

  `get_brave_block_urls()` blocks only Brave's own services. Blocking can break pages, which is why bypass is the default ([ADR-0001](docs/adr/0001-bypass-not-block-by-default.md)).

## Things to know

- Lists hold bare domains. `doubleclick.net` covers the domain **and** its subdomains (Chromium's `*.foo.com` alone would miss plain `foo.com`, so both forms are emitted).
- `exclude` never raises. If you exclude a host that is not an exact entry (say `fonts.gstatic.com` while the list has `gstatic.com`), nothing changes and that host stays Direct. Chromium cannot carve a hole in a wildcard.
- Captcha **solver APIs** (2captcha, capsolver, …) are bypassed. Captcha **widgets** are not, because some captchas compare the IP that loads the widget with the IP that submits the answer. To send them Direct anyway: `get_bypass_args(extra=CAPTCHA_WIDGET_DOMAINS)`. The hCaptcha / Cloudflare / Arkose hosts in that list are unverified.
- The default list includes `gstatic.com`, which also serves reCAPTCHA's scripts. Remove it with `exclude=["gstatic.com"]` if a site's captcha misbehaves.
- `--proxy-bypass-list` only applies when the proxy is set with `--proxy-server`, as Botasaurus does. Proxies configured through a browser extension ignore it.
- The block patterns (`*://domain/*`) are passed straight to the browser's `Network.setBlockedURLs`. Their matching has not been tested against a live browser.

## Development

```bash
uv run pytest
```
