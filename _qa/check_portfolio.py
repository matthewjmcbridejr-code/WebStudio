#!/usr/bin/env python3
"""Verify that the portfolio indexes every live demo route in this repo."""

from html.parser import HTMLParser
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parent.parent
PORTFOLIO = ROOT / "portfolio" / "index.html"
SKIP = {"portfolio", "assets", "_qa", ".git", ".vercel"}


class PortfolioParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.card_depth = 0
        self.card_hrefs: list[str] = []
        self.filters: set[str] = set()
        self.categories: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        data = dict(attrs)
        classes = set((data.get("class") or "").split())
        if tag == "li" and "card" in classes:
            self.card_depth += 1
            category = data.get("data-cat")
            if category:
                self.categories.append(category)
        elif tag == "a" and self.card_depth:
            href = data.get("href")
            if href and href.startswith("/") and href.endswith("/"):
                self.card_hrefs.append(href)
        elif tag == "button" and "chip" in classes:
            value = data.get("data-filter")
            if value:
                self.filters.add(value)

    def handle_endtag(self, tag: str) -> None:
        if tag == "li" and self.card_depth:
            self.card_depth -= 1


def main() -> int:
    expected = {
        f"/{path.parent.name}/"
        for path in ROOT.glob("*/index.html")
        if path.parent.name not in SKIP
    }

    parser = PortfolioParser()
    parser.feed(PORTFOLIO.read_text(encoding="utf-8"))
    actual = set(parser.card_hrefs)

    errors: list[str] = []
    missing = sorted(expected - actual)
    extra = sorted(actual - expected)
    duplicates = sorted({href for href in parser.card_hrefs if parser.card_hrefs.count(href) > 1})
    uncategorized = sorted(set(parser.categories) - parser.filters)

    if missing:
        errors.append("missing portfolio routes: " + ", ".join(missing))
    if extra:
        errors.append("portfolio links without route folders: " + ", ".join(extra))
    if duplicates:
        errors.append("duplicate portfolio links: " + ", ".join(duplicates))
    if uncategorized:
        errors.append("categories without filter chips: " + ", ".join(uncategorized))

    if errors:
        for error in errors:
            print(f"FAIL {error}")
        return 1

    print(
        f"ok portfolio covers {len(expected)} route folders "
        f"with {len(set(parser.categories))} filter categories"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
