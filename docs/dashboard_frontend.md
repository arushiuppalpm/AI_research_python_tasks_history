# Scraping Dashboard Frontend

The dashboard frontend is served by `taskflow_daily.dashboard_api` and reads JSON from two endpoints:

- `/api/dashboard` for aggregate crawl metrics, domain counts, keyword bars, and link audit rows.
- `/api/search?q=term` for lightweight search over cached page titles and body text.

The UI is dependency-free so it can run from the Python standard library API server. It includes responsive metric cards, keyword bars, a domain list, link audit table, and search results.

## Frontend sections

1. Metric cards for pages, links, domains, and average words.
2. Keyword bars for the top content terms.
3. Domain distribution pills for crawl coverage.
4. Link audit table for internal/external link health.
5. Search results that are rendered without a page refresh.
