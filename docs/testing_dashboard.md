# Dashboard Verification Notes

The scraping dashboard tests cover model serialization, HTML parsing, local cache storage, analytics aggregation, API search, and end-to-end JSON payload generation.

Recommended local checks:

```bash
PYTHONPYCACHEPREFIX=/tmp/taskflow_pycache python -m compileall taskflow_daily tests
python -m pytest tests/test_scraper_models.py tests/test_web_scraper.py tests/test_scraper_store.py tests/test_dashboard_analytics.py tests/test_dashboard_api.py tests/test_dashboard_integration.py tests/test_cli_dashboard.py
```

The integration suite intentionally uses small in-memory sample pages instead of live network calls so it remains deterministic and fast.
