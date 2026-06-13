import re


def truncate_urls_in_markdown(md: str, max_url_length: int = 200) -> str:
    def truncate_url(match):
        full_match = match.group(0)
        bracket_part = match.group(1)
        alt_text = match.group(2)
        url = match.group(3)

        if len(url) > max_url_length:
            truncated = url[: max_url_length - 3] + "..."
            truncated += f" [URL truncated from {len(url)} chars]"
            return f"{bracket_part}({truncated})"
        return full_match

    pattern = r"(!?\[([^\]]*)\])\(([^)]+)\)"
    return re.sub(pattern, truncate_url, md)
