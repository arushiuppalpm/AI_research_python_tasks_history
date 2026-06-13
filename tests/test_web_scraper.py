from taskflow_daily.web_scraper import extract_keywords, parse_html


def test_parse_html_extracts_title_text_and_links():
    page = parse_html("https://example.com", "<title>Demo</title><main>Hello dashboard</main><a href='/next'>Next</a>")
    assert page.title == "Demo"
    assert "Hello dashboard" in page.text
    assert page.links[0].url == "https://example.com/next"


def test_extract_keywords_counts_useful_terms():
    keywords = dict(extract_keywords("dashboard dashboard scraper and code"))
    assert keywords["dashboard"] == 2


def test_parse_html_ignores_script_and_style_text():
    html = """
    <html>
      <head><title>Clean Page</title><style>.hidden{display:none}</style></head>
      <body><script>var noisy = 'ignore me';</script><p>Visible dashboard text</p></body>
    </html>
    """
    page = parse_html("https://example.com", html)
    assert "Visible dashboard text" in page.text
    assert "ignore me" not in page.text


def test_parse_html_resolves_nested_relative_links():
    html = "<a href='../reports/today'>Today report</a>"
    page = parse_html("https://example.com/dashboard/index.html", html)
    assert page.links[0].url == "https://example.com/reports/today"
    assert page.links[0].text == "Today report"
