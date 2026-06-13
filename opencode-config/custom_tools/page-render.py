#!/usr/bin/env python3
import argparse
import logging
import sys
from playwright.sync_api import sync_playwright
from markdownify import markdownify
from utils import truncate_urls_in_markdown

logging.basicConfig(level=logging.WARNING)
logger = logging.getLogger(__name__)


def fetch_page(url: str) -> dict:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        try:
            page.goto(url, timeout=30000, wait_until="networkidle")
        except Exception as e:
            logger.warning(f"networkidle timeout for {url}, falling back to load: {e}")
            page.goto(url, timeout=30000, wait_until="load")

        html = page.locator("body").inner_html()
        md = markdownify(html)
        md = truncate_urls_in_markdown(md)

        browser.close()

        return {
            "url": url,
            "markdown": md,
        }


def main():
    parser = argparse.ArgumentParser(description="Fetch and render JS-heavy page")
    parser.add_argument("url", help="URL to fetch")
    args = parser.parse_args()

    try:
        result = fetch_page(args.url)
    except Exception as e:
        print(f"Error: Failed to render page {args.url}: {e}", file=sys.stderr)
        sys.exit(1)
    print(f"[{result['url']}]({result['url']})")
    print()
    print(result["markdown"])


if __name__ == "__main__":
    main()
