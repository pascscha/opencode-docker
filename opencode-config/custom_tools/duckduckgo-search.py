#!/usr/bin/env python3
import argparse
import logging
import sys
from ddgs import DDGS

logging.basicConfig(level=logging.ERROR)
logger = logging.getLogger(__name__)

BACKENDS = [
    "brave",
    "duckduckgo",
    "google",
    "grokipedia",
    "mojeek",
    "yandex",
    "yahoo",
    "wikipedia",
]


def search(query: str, num_results: int = 5, backend: str = "duckduckgo", timeout: float = 30.0) -> list[dict]:
    if backend == "all":
        return search_all_backends(query, num_results, timeout)
    return search_backend(query, num_results, backend, timeout)


def search_backend(query: str, num_results: int, backend: str, timeout: float = 30.0) -> list[dict]:
    results = []
    max_per_page = 10
    max_pages = 30
    page = 1
    no_new_results_pages = 0

    seen_urls = set()
    with DDGS(timeout=timeout) as ddgs:
        while len(results) < num_results:
            if page > max_pages:
                break

            try:
                page_results = list(
                    ddgs.text(
                        query, max_results=max_per_page, page=page, backend=backend
                    )
                )
            except Exception as e:
                logger.warning(f"[{backend}] Page {page} failed: {e}")
                break

            if not page_results:
                break

            new_count = 0
            for result in page_results:
                if len(results) >= num_results:
                    break
                url = result.get("href")
                if url and url not in seen_urls:
                    seen_urls.add(url)
                    new_count += 1
                    results.append(
                        {
                            "title": result.get("title"),
                            "href": url,
                            "body": result.get("body"),
                        }
                    )

            if new_count == 0:
                no_new_results_pages += 1
                if no_new_results_pages >= 3:
                    break
            else:
                no_new_results_pages = 0

            page += 1

    return results


def search_all_backends(query: str, num_results: int, timeout: float = 30.0) -> list[dict]:
    url_to_results = {}
    for backend in BACKENDS:
        try:
            backend_results = search_backend(query, num_results, backend, timeout)
            for result in backend_results:
                url = result["href"]
                if url in url_to_results:
                    existing = url_to_results[url]
                    if result["body"] and result["body"] != existing["body"]:
                        existing["body"] = (
                            existing["body"] + "\n\n" + result["body"]
                        )
                else:
                    url_to_results[url] = result
        except Exception as e:
            logger.warning(f"[{backend}] failed: {e}")

    results = list(url_to_results.values())
    return results[:num_results]


def main():
    parser = argparse.ArgumentParser(description="Search DuckDuckGo")
    parser.add_argument("query", help="Search query")
    parser.add_argument(
        "-n", "--num-results", type=int, default=100, help="Number of results"
    )
    parser.add_argument(
        "-b",
        "--backend",
        default="all",
        choices=BACKENDS + ["all"],
        help="Search backend (default: duckduckgo, or 'all' for all backends)",
    )
    parser.add_argument(
        "-t",
        "--timeout",
        type=float,
        default=30.0,
        help="Timeout in seconds for each search request (default: 30)",
    )
    args = parser.parse_args()

    try:
        results = search(args.query, args.num_results, args.backend, args.timeout)
    except Exception as e:
        print(f"Error: Search failed: {e}", file=sys.stderr)
        sys.exit(1)
    for r in results:
        print(f"[{r['href']}]({r['href']})")
        print()
        print(f"# {r['title']}")
        if r["body"]:
            print()
            print(r["body"])
        print()


if __name__ == "__main__":
    main()
