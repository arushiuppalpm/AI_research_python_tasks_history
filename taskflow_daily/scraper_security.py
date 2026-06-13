"""Safety checks for dashboard scraping targets."""

from ipaddress import ip_address, ip_network
from urllib.parse import urlparse


PRIVATE_RANGES = tuple(ip_network(network) for network in (
    "10.0.0.0/8",
    "172.16.0.0/12",
    "192.168.0.0/16",
    "127.0.0.0/8",
    "169.254.0.0/16",
    "::1/128",
    "fc00::/7",
    "fe80::/10",
))


def is_http_url(url: str) -> bool:
    parsed = urlparse(url)
    return parsed.scheme in {"http", "https"} and bool(parsed.netloc)


def is_private_host(host: str) -> bool:
    try:
        address = ip_address(host.strip("[]"))
    except ValueError:
        return False
    return any(address in network for network in PRIVATE_RANGES)


def validate_scrape_url(url: str, allow_private: bool = False) -> None:
    parsed = urlparse(url)
    if not is_http_url(url):
        raise ValueError("scrape URL must be an absolute http or https URL")
    if not allow_private and is_private_host(parsed.hostname or ""):
        raise ValueError("private network scrape targets are disabled by default")


def filter_safe_urls(urls: list[str], allow_private: bool = False) -> list[str]:
    safe: list[str] = []
    for url in urls:
        try:
            validate_scrape_url(url, allow_private=allow_private)
        except ValueError:
            continue
        safe.append(url)
    return safe
