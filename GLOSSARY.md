# Domain Filter

Cuts the bandwidth a scraping browser spends on a metered paid proxy by sending non-essential hosts over the local connection instead. It exists because some proxy plans don't offer domain filtering themselves, and because browsers like Brave generate a lot of background traffic that would otherwise burn proxy GBs.

## Language

### Routing

**Proxy**:
The paid, metered proxy service a scraping browser sends the target site's traffic through.
_Avoid_: VPN

**Direct**:
Going out over the local ISP connection instead of through the Proxy.
_Avoid_: Local, unproxied

**Bypass**:
Sending a request Direct instead of through the Proxy. The request still happens and the response still arrives.
_Avoid_: Skip, whitelist, ignore

**Bypass list**:
The set of Domain entries whose requests are bypassed. This is the main mechanism of the project.
_Avoid_: Blocklist, whitelist, bandwidth blocklist

**Domain entry**:
One bare domain in a list (e.g. `doubleclick.net`). It stands for that domain and all of its subdomains.
_Avoid_: Pattern, wildcard, host pattern

**Block**:
Stopping a request from being sent at all. Distinct from Bypass: a blocked request never reaches any network.
_Avoid_: Bypass (when you mean this)

**Block list**:
An opt-in set of URL patterns that are blocked. Never applied implicitly.
_Avoid_: Hard blocklist, fallback list

### Traffic classes

**Target site**:
The website being scraped. Its traffic always stays on the Proxy.
_Avoid_: Main site, destination

**Background traffic**:
Requests the browser makes on its own, unrelated to any page being scraped: updates, telemetry, component downloads, safe-browsing checks. Brave's services are the main source and the original reason this project exists; ads, analytics and other third-party hosts are covered too.
_Avoid_: Junk traffic, noise

**Captcha widget**:
The captcha vendor's own scripts and frames (reCAPTCHA, hCaptcha, Cloudflare challenge, Arkose Labs). Whether it is bypassed is the user's choice per site, because some captchas compare the IP that loads the widget with the IP that submits the solve.
_Avoid_: Captcha traffic

**Captcha solver API**:
A third-party service that solves captchas on your behalf. Always bypassed, because it is not scored against the Proxy's IP.
_Avoid_: Captcha provider, captcha service
