# Web Scraping Dashboard PR

## Summary

This branch adds a dependency-free scraping dashboard to TaskFlow Daily. It includes backend scraping models, HTML parsing, JSON cache storage, dashboard analytics, a lightweight API server, a responsive frontend, integration tests, and safety checks for scrape targets.

## Backend Work

- `taskflow_daily.scraper_models` defines page, link, and crawl summary records.
- `taskflow_daily.web_scraper` extracts page titles, text, links, and keywords from HTML.
- `taskflow_daily.scraper_store` persists scraped pages as JSON for repeatable dashboard loads.
- `taskflow_daily.dashboard_analytics` builds domain, keyword, link, and content-quality reports.
- `taskflow_daily.dashboard_api` serves `/api/dashboard`, `/api/search`, and static assets.
- `taskflow_daily.scraper_runner` fetches seed URLs and stores crawl output.
- `taskflow_daily.scraper_security` rejects unsafe scrape targets by default.

## Frontend Work

- `taskflow_daily/static/index.html` lays out the dashboard metrics, charts, search, and link table.
- `taskflow_daily/static/dashboard.css` adds responsive dashboard styling.
- `taskflow_daily/static/dashboard.js` loads API data and renders keyword bars, domain lists, metrics, and search results.

## Verification

```bash
PYTHONPYCACHEPREFIX=/tmp/taskflow_dashboard_pycache python -m compileall taskflow_daily tests
python -m pytest tests/test_scraper_models.py tests/test_web_scraper.py tests/test_scraper_store.py tests/test_dashboard_analytics.py tests/test_dashboard_api.py tests/test_dashboard_cache.py tests/test_scraper_security.py tests/test_dashboard_integration.py tests/test_cli_dashboard.py
```

## Suggested Pull Request Title

Add web scraping dashboard with API, frontend, and tests

## Suggested Pull Request Body

This PR adds a small but complete web scraping dashboard. It keeps the implementation dependency-free, stores crawl output in local JSON, exposes dashboard/search endpoints, and renders a responsive frontend for reviewing scraped page quality, keywords, domains, and link health.
