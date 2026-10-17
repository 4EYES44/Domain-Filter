"""Seam: ``get_bypass_args`` options (extra / exclude / replace)."""

from __future__ import annotations

from domain_filter import CAPTCHA_WIDGET_DOMAINS, get_bypass_args

FLAG = "--proxy-bypass-list="


def hosts(**kwargs) -> list[str]:
    (flag,) = get_bypass_args(**kwargs)
    assert flag.startswith(FLAG)
    return flag[len(FLAG):].split(";")


def test_extra_adds_a_domain_in_bare_and_subdomain_form():
    result = hosts(extra=["tradingview.com"])

    assert "tradingview.com" in result
    assert "*.tradingview.com" in result


def test_extra_accepts_loose_input_like_urls_and_wildcards():
    result = hosts(extra=["https://tradingview.com/chart?x=1", "*.example.org"])

    assert "tradingview.com" in result
    assert "example.org" in result
    assert "*.example.org" in result
    assert not any("://" in h or "/" in h for h in result)


def test_extra_can_opt_in_to_bypassing_captcha_widgets():
    result = hosts(extra=CAPTCHA_WIDGET_DOMAINS)

    assert "hcaptcha.com" in result
    assert "*.hcaptcha.com" in result
    assert "challenges.cloudflare.com" in result


def test_extra_does_not_duplicate_an_existing_entry():
    result = hosts(extra=["doubleclick.net", "*.doubleclick.net"])

    assert result.count("doubleclick.net") == 1
    assert result.count("*.doubleclick.net") == 1


def test_exclude_removes_both_forms_of_an_entry():
    result = hosts(exclude=["doubleclick.net"])

    assert "doubleclick.net" not in result
    assert "*.doubleclick.net" not in result
    assert "googlesyndication.com" in result  # neighbours untouched


def test_exclude_accepts_the_wildcard_spelling():
    result = hosts(exclude=["*.doubleclick.net"])

    assert "doubleclick.net" not in result
    assert "*.doubleclick.net" not in result


def test_exclude_of_a_subdomain_under_a_broader_entry_is_a_silent_noop():
    # Chromium cannot carve a hole in "*.gstatic.com". The host stays Direct,
    # which is the owner's intent (see ADR-0001), so this must not raise.
    result = hosts(exclude=["fonts.gstatic.com"])

    assert "gstatic.com" in result
    assert "*.gstatic.com" in result


def test_exclude_of_an_unknown_host_changes_nothing_and_does_not_raise():
    assert hosts(exclude=["not-in-the-list.example"]) == hosts()


def test_exclude_also_removes_hosts_added_through_extra():
    result = hosts(extra=["tradingview.com"], exclude=["tradingview.com"])

    assert "tradingview.com" not in result
    assert "*.tradingview.com" not in result


def test_replace_ignores_the_default_list():
    result = hosts(replace=["only-this.example"])

    assert result == ["only-this.example", "*.only-this.example"]


def test_replace_still_honours_extra_and_exclude():
    result = hosts(
        replace=["a.example", "b.example"],
        extra=["c.example"],
        exclude=["a.example"],
    )

    assert result == [
        "b.example",
        "*.b.example",
        "c.example",
        "*.c.example",
    ]


def test_empty_replace_yields_an_empty_flag_value():
    assert get_bypass_args(replace=[]) == [FLAG]


def test_a_bare_string_instead_of_a_list_is_rejected_not_iterated_by_character():
    # replace="only-this.com" would otherwise drop the whole default list and send
    # all the background traffic through the metered proxy, silently.
    import pytest

    for option in ("extra", "exclude", "replace"):
        with pytest.raises(TypeError, match=option):
            get_bypass_args(**{option: "only-this.com"})
