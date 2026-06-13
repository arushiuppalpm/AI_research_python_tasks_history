"""Command helpers for scraping and serving the dashboard."""

import argparse
from .dashboard_api import serve_dashboard
from .scraper_runner import run_scrape


def build_dashboard_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="taskflow-dashboard")
    subcommands = parser.add_subparsers(dest="command", required=True)
    scrape = subcommands.add_parser("scrape")
    scrape.add_argument("store")
    scrape.add_argument("urls", nargs="+")
    scrape.add_argument("--max-pages", type=int, default=10)
    serve = subcommands.add_parser("serve")
    serve.add_argument("store")
    serve.add_argument("--host", default="127.0.0.1")
    serve.add_argument("--port", type=int, default=8008)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_dashboard_parser().parse_args(argv)
    if args.command == "scrape":
        pages = run_scrape(args.store, args.urls, max_pages=args.max_pages)
        print(f"scraped {len(pages)} pages")
        return 0
    if args.command == "serve":
        server = serve_dashboard(args.store, host=args.host, port=args.port)
        print(f"serving dashboard on http://{args.host}:{args.port}")
        server.serve_forever()
    return 1
