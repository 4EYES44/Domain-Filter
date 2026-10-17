"""Seam: the public functions of ``domain_filter``, observed through the lists and
flag strings they return. No browser is launched."""

from __future__ import annotations

from domain_filter import CAPTCHA_WIDGET_DOMAINS, get_bypass_args

FLAG = "--proxy-bypass-list="


def bypass_hosts(args: list[str]) -> list[str]:
    assert len(args) == 1, "Botasaurus add_arguments expects exactly one flag here"
    assert args[0].startswith(FLAG)
    return args[0][len(FLAG):].split(";")


def test_returns_a_single_proxy_bypass_list_flag():
    args = get_bypass_args()

    assert isinstance(args, list)
    assert len(args) == 1
    assert args[0].startswith("--proxy-bypass-list=")


def test_result_can_be_extended_into_botasaurus_add_arguments():
    browser_kwargs = {"add_arguments": ["--start-maximized"]}

    browser_kwargs["add_arguments"].extend(get_bypass_args())

    assert browser_kwargs["add_arguments"][0] == "--start-maximized"
    assert browser_kwargs["add_arguments"][1].startswith(FLAG)


def test_brave_services_are_bypassed_in_bare_and_subdomain_form():
    hosts = bypass_hosts(get_bypass_args())

    assert "componentupdater.brave.com" in hosts
    assert "*.componentupdater.brave.com" in hosts
    assert "usage-ping.brave.com" in hosts


def test_a_domain_entry_covers_the_bare_domain_and_its_subdomains():
    # Chromium's "*.foo.com" does not match plain "foo.com", so both are emitted.
    hosts = bypass_hosts(get_bypass_args())

    assert "doubleclick.net" in hosts
    assert "*.doubleclick.net" in hosts


def test_patterns_are_not_duplicated():
    hosts = bypass_hosts(get_bypass_args())

    assert len(hosts) == len(set(hosts))


def test_output_is_deterministic():
    assert get_bypass_args() == get_bypass_args()


def test_captcha_solver_apis_are_bypassed_by_default():
    hosts = bypass_hosts(get_bypass_args())

    assert "2captcha.com" in hosts
    assert "capsolver.com" in hosts


def test_gstatic_stays_in_the_default_list():
    # Deliberate (owner's call): kept despite sharing a host with reCAPTCHA scripts.
    hosts = bypass_hosts(get_bypass_args())

    assert "gstatic.com" in hosts
    assert "*.gstatic.com" in hosts


def test_captcha_widgets_are_not_bypassed_by_default():
    hosts = bypass_hosts(get_bypass_args())

    for domain in CAPTCHA_WIDGET_DOMAINS:
        assert domain not in hosts
        assert f"*.{domain}" not in hosts


def test_broad_hosts_that_would_hijack_the_target_site_are_never_listed():
    hosts = bypass_hosts(get_bypass_args())

    for broad in ("google.com", "*.google.com", "*", "*.com", "cloudflare.com"):
        assert broad not in hosts
