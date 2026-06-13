#!/usr/bin/env python3
import argparse
import os
import subprocess
import sys
import tempfile
import urllib.parse
from requests import get
from markdownify import markdownify
from utils import truncate_urls_in_markdown


def fetch_page(url: str, verify_ssl: bool = True) -> dict:
    parsed = urllib.parse.urlparse(url)
    if "old.reddit.com" not in parsed.netloc and "reddit.com" in parsed.netloc:
        parsed = parsed._replace(netloc=parsed.netloc.replace("www.", "", 1))
        parsed = parsed._replace(
            netloc="old.reddit.com"
            if parsed.netloc == "reddit.com"
            else "old.reddit.com" + parsed.netloc[len("reddit.com") :]
        )
        url = urllib.parse.urlunparse(parsed)

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    }
    response = get(url, headers=headers, timeout=30, verify=verify_ssl)
    response.raise_for_status()

    content_type = response.headers.get("Content-Type", "")
    is_pdf = "application/pdf" in content_type or url.lower().endswith(".pdf")

    if is_pdf:
        with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as pdf_file:
            pdf_file.write(response.content)
            pdf_path = pdf_file.name

        try:
            result = subprocess.run(
                ["pdftotext", "-layout", pdf_path, "-"],
                capture_output=True,
                text=True,
                timeout=60,
            )
            text = result.stdout
        finally:
            os.unlink(pdf_path)
    else:
        text = response.text

    md = markdownify(text)
    md = truncate_urls_in_markdown(md)

    return {
        "url": url,
        "markdown": md,
        "status_code": response.status_code,
    }


def main():
    parser = argparse.ArgumentParser(description="Fetch and parse HTML page")
    parser.add_argument("url", help="URL to fetch")
    parser.add_argument(
        "--insecure", action="store_true", help="Disable SSL verification"
    )
    args = parser.parse_args()

    try:
        result = fetch_page(args.url, verify_ssl=not args.insecure)
    except Exception as e:
        print(f"Error: Failed to fetch page {args.url}: {e}", file=sys.stderr)
        sys.exit(1)
    print(f"[{result['url']}]({result['url']})")
    print()
    print(result["markdown"])


if __name__ == "__main__":
    main()
