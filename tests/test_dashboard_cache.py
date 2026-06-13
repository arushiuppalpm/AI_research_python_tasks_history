from taskflow_daily.dashboard_cache import DashboardPayloadCache, cache_headers, compact_payload


def test_dashboard_payload_cache_reuses_value():
    cache = DashboardPayloadCache(ttl_seconds=30)
    calls = {"count": 0}
    def factory():
        calls["count"] += 1
        return {"value": calls["count"]}
    assert cache.get(factory) == {"value": 1}
    assert cache.get(factory) == {"value": 1}
    assert calls["count"] == 1


def test_compact_payload_limits_large_sections():
    payload = {"links": list(range(100)), "keywords": list(range(100)), "quality": {}}
    compacted = compact_payload(payload, link_limit=3, keyword_limit=4)
    assert compacted["links"] == [0, 1, 2]
    assert compacted["keywords"] == [0, 1, 2, 3]


def test_cache_headers_formats_private_cache_policy():
    assert cache_headers(15)["Cache-Control"] == "private, max-age=15"
