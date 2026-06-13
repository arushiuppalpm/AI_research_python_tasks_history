from taskflow_daily.cli_dashboard import build_dashboard_parser


def test_dashboard_parser_accepts_scrape_command():
    args = build_dashboard_parser().parse_args(["scrape", "cache", "https://example.com", "--max-pages", "3"])
    assert args.command == "scrape"
    assert args.max_pages == 3
