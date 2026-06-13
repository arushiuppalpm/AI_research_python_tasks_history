"""Small stdlib API server for the scraping dashboard."""

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse
from .dashboard_analytics import dashboard_payload
from .dashboard_cache import DashboardPayloadCache, compact_payload
from .scraper_store import ScrapeStore


class DashboardAPI:
    """Load dashboard data and serve JSON responses."""

    def __init__(self, store: ScrapeStore, static_root: str | Path | None = None, cache_ttl: int = 15) -> None:
        self.store = store
        self.static_root = Path(static_root) if static_root else Path(__file__).parent / "static"
        self.cache = DashboardPayloadCache(ttl_seconds=cache_ttl)

    def _build_payload(self) -> dict[str, object]:
        pages = self.store.list_pages()
        data = dashboard_payload(pages)
        data["summary"] = self.store.load_summary()
        return compact_payload(data)

    def payload(self) -> dict[str, object]:
        return self.cache.get(self._build_payload)

    def search(self, term: str) -> list[dict[str, object]]:
        needle = term.lower().strip()
        rows: list[dict[str, object]] = []
        for page in self.store.list_pages():
            if needle and needle not in page.text.lower() and needle not in page.title.lower():
                continue
            rows.append({"url": page.url, "title": page.title, "words": page.word_count, "links": page.link_count})
        return rows

    def static_file(self, name: str) -> tuple[str, bytes]:
        safe_name = name.strip("/") or "index.html"
        path = (self.static_root / safe_name).resolve()
        if self.static_root.resolve() not in path.parents and path != self.static_root.resolve():
            raise FileNotFoundError(name)
        content_type = "text/html"
        if path.suffix == ".css":
            content_type = "text/css"
        elif path.suffix == ".js":
            content_type = "application/javascript"
        return content_type, path.read_bytes()


def make_handler(api: DashboardAPI):
    class Handler(BaseHTTPRequestHandler):
        def _send_json(self, payload: object, status: int = 200) -> None:
            body = json.dumps(payload, indent=2, sort_keys=True).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self) -> None:
            parsed = urlparse(self.path)
            if parsed.path == "/api/dashboard":
                self._send_json(api.payload())
                return
            if parsed.path == "/api/search":
                term = parse_qs(parsed.query).get("q", [""])[0]
                self._send_json({"results": api.search(term)})
                return
            try:
                content_type, body = api.static_file(parsed.path.lstrip("/") or "index.html")
            except FileNotFoundError:
                self._send_json({"error": "not found"}, status=404)
                return
            self.send_response(200)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

    return Handler


def serve_dashboard(store_path: str | Path, host: str = "127.0.0.1", port: int = 8008) -> ThreadingHTTPServer:
    api = DashboardAPI(ScrapeStore(store_path))
    server = ThreadingHTTPServer((host, port), make_handler(api))
    return server
