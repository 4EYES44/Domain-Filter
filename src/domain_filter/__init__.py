"""Send background browser traffic over your own connection instead of a metered proxy."""

from .filters import get_brave_block_urls, get_bypass_args, get_safe_block_urls
from .lists import CAPTCHA_WIDGET_DOMAINS

__all__ = [
    "CAPTCHA_WIDGET_DOMAINS",
    "get_brave_block_urls",
    "get_bypass_args",
    "get_safe_block_urls",
]
