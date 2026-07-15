#!/usr/bin/env python3
"""QA gate for demo.usemarius.com pages.

Scans every */index.html under demo/ for:
- banned placeholder / pitch / generic-AI language on customer pages
- exactly one <h1>
- required meta (viewport, title, lang)
- at least one tel: link and one data-cta attribute
- no Unsplash/stock hotlinks
- local asset references (href/src starting with /) that resolve on disk

Exit code 0 = pass, 1 = failures found.
"""
import re
import sys
from pathlib import Path

DEMO = Path(__file__).resolve().parent.parent

BANNED = [
    "replace with your real",
    "conversion target",
    "placeholder",
    "lorem ipsum",
    "your real average",
    "sample numbers",
    "this can route to",
    "example average value",
    "where quality meets",
    "elevate your experience",
    "your journey starts here",
    "crafted with passion",
    "premium solutions tailored",
    "images.unsplash.com",
]

SKIP_DIRS = {"assets", "_qa", ".vercel", ".git"}


def check_page(path: Path) -> list[str]:
    errs = []
    html = path.read_text(encoding="utf-8", errors="replace")
    # input placeholder="" attributes are legitimate; don't let them trip the ban
    low = re.sub(r'placeholder=["\'][^"\']*["\']', "", html).lower()

    for phrase in BANNED:
        if phrase in low:
            errs.append(f"banned phrase: {phrase!r}")

    h1s = len(re.findall(r"<h1[\s>]", low))
    if h1s != 1:
        errs.append(f"expected exactly one <h1>, found {h1s}")

    if "<meta name=\"viewport\"" not in low and "<meta name='viewport'" not in low:
        errs.append("missing viewport meta")
    if not re.search(r"<html[^>]*\blang=", low):
        errs.append("missing lang attribute on <html>")
    if not re.search(r"<title>[^<]+</title>", low):
        errs.append("missing <title>")

    if "tel:" not in low:
        errs.append("no tel: link")
    if "data-cta" not in low:
        errs.append("no data-cta attributes")

    # local absolute references must resolve on disk
    for ref in re.findall(r"(?:href|src)=[\"'](/[^\"'#?]+)[\"']", html):
        target = DEMO / ref.lstrip("/")
        if target.is_dir():
            target = target / "index.html"
        if not target.exists():
            errs.append(f"broken local reference: {ref}")

    return errs


def main() -> int:
    pages = sorted(DEMO.glob("*/index.html")) + [DEMO / "index.html"]
    pages = [p for p in pages if p.parent.name not in SKIP_DIRS]
    failed = 0
    for page in pages:
        errs = check_page(page)
        rel = page.relative_to(DEMO)
        if errs:
            failed += 1
            print(f"FAIL {rel}")
            for e in errs:
                print(f"     - {e}")
        else:
            print(f"ok   {rel}")
    print(f"\n{len(pages) - failed}/{len(pages)} pages clean")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
