"""Build Chromium proxy-bypass flags and CDP block patterns from Domain entries."""

from __future__ import annotations

from collections.abc import Iterable

from .lists import BLOCK_DOMAINS, BRAVE_BLOCK_DOMAINS, BYPASS_DOMAINS

_BYPASS_FLAG = "--proxy-bypass-list="


def _to_domain(entry: str) -> str:
    """Reduce loose input (URL, ``*.foo.com``, ``foo.com/path``) to a bare domain."""
    value = str(entry).strip().lower()
    if "://" in value:
        value = value.split("://", 1)[1]
    value = value.split("/", 1)[0].split("?", 1)[0].split("#", 1)[0]
    return value.strip("*").strip(".")


def _unique_domains(entries: Iterable[str]) -> list[str]:
    seen: set[str] = set()
    out: list[str] = []
    for entry in entries:
        domain = _to_domain(entry)
        if domain and domain not in seen:
            seen.add(domain)
            out.append(domain)
    return out


def _bypass_patterns(domains: Iterable[str]) -> list[str]:
    # Chromium's "*.foo.com" does not match plain "foo.com", so emit both.
    patterns: list[str] = []
    for domain in domains:
        patterns.append(domain)
        patterns.append(f"*.{domain}")
    return patterns


def _resolve_domains(
    default: Iterable[str],
    extra: Iterable[str] | None,
    exclude: Iterable[str] | None,
    replace: Iterable[str] | None = None,
) -> list[str]:
    """Apply replace -> extra -> exclude, in that order.

    ``exclude`` is deliberately lenient: dropping a domain that is not an exact
    entry is a silent no-op and never raises (see docs/adr/0001).
    """
    _reject_bare_string("replace", replace)
    _reject_bare_string("extra", extra)
    _reject_bare_string("exclude", exclude)
    domains = list(default if replace is None else replace)
    if extra:
        domains.extend(extra)
    excluded = {_to_domain(e) for e in exclude or ()}
    return [d for d in _unique_domains(domains) if d not in excluded]


def _reject_bare_string(name: str, value: Iterable[str] | None) -> None:
    # A str is an Iterable[str] of single characters: replace="foo.com" would
    # silently drop the whole default list and leave all traffic on the Proxy.
    if isinstance(value, str):
        raise TypeError(f"{name}= expects a list of domains, got the string {value!r}")


def get_bypass_args(
    extra: Iterable[str] | None = None,
    exclude: Iterable[str] | None = None,
    replace: Iterable[str] | None = None,
) -> list[str]:
    """Return ``["--proxy-bypass-list=..."]`` for Botasaurus ``add_arguments``.

    extra:   domains to send Direct on top of the default list.
    exclude: exact entries to remove, so that host uses the Proxy. A host that is
             not an exact entry is left alone (it stays Direct if a broader entry
             covers it) and this never raises.
    replace: use only these domains instead of the default list.

    Each is a list of domains; a bare string raises ``TypeError``.
    """
    domains = _resolve_domains(BYPASS_DOMAINS, extra, exclude, replace)
    return [_BYPASS_FLAG + ";".join(_bypass_patterns(domains))]


def _block_patterns(domains: Iterable[str]) -> list[str]:
    # One place to change if CDP's matching rules need a different shape.
    patterns: list[str] = []
    for domain in domains:
        patterns.append(f"*://{domain}/*")
        patterns.append(f"*://*.{domain}/*")
    return patterns


def get_safe_block_urls(
    extra: Iterable[str] | None = None,
    exclude: Iterable[str] | None = None,
    include_brave_full: bool = True,
) -> list[str]:
    """Return URL patterns for ``browser.block_urls(...)``. Opt-in; narrower than bypass.

    Requests to these hosts are never sent at all. Brave's own services
    (``brave.com`` and friends) are included unless ``include_brave_full=False``.
    """
    default = list(BLOCK_DOMAINS)
    if include_brave_full:
        default.extend(BRAVE_BLOCK_DOMAINS)
    return _block_patterns(_resolve_domains(default, extra, exclude))


def get_brave_block_urls(
    extra: Iterable[str] | None = None,
    exclude: Iterable[str] | None = None,
) -> list[str]:
    """Return URL patterns that block only Brave's background services."""
    return _block_patterns(_resolve_domains(BRAVE_BLOCK_DOMAINS, extra, exclude))
