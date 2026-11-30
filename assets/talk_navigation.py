"""Use the talks index's site header on audience landing pages, never inside decks."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
START = "<!-- talk-site-navigation -->"
END = "<!-- /talk-site-navigation -->"
STYLES = """<!-- talk-navigation-styles -->
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&amp;family=Barlow+Condensed:wght@500;600;700&amp;display=swap">
<link rel="stylesheet" href="/assets/site-header.css">
"""


def with_navigation(page: str) -> str:
    if not re.search(r'href=["\']deck\.html(?:[?"\'])', page):
        raise ValueError("Expected a landing page with an audience deck link.")
    source = (ROOT / "index.html").read_text(encoding="utf-8")
    header = re.search(r'<header class="site-header">.*?</header>', source, re.S)
    sprite = re.search(r'<svg class="sprite".*?</svg>', source, re.S)
    main = re.search(r"<main\b[^>]*>", page)
    if not header or not sprite or not main:
        raise ValueError("The canonical header, icon sprite or landing-page main is missing.")
    before, content = page[:main.start()], page[main.start():]
    block = f"{START}\n{sprite[0]}\n{header[0]}\n{END}\n"
    prior = re.compile(re.escape(START) + r".*?" + re.escape(END) + r"\s*|<header\b.*?</header>\s*", re.S)
    if prior.search(before):
        before, count = prior.subn(lambda _: block, before)
        if count != 1:
            raise ValueError("Expected exactly one navigation header.")
    else:
        before += block
    page = before + content
    if "talk-navigation-styles" not in page:
        page = page.replace("<style>", STYLES + "<style>", 1)
        if "talk-navigation-styles" not in page:
            raise ValueError("The landing page's inline styles are missing.")
    def scope(style):
        rules = re.sub(
            r"(^|[{}])(\s*)(nav a:first-child|nav a|nav|a(?::focus-visible)?)(?=\s*\{)",
            r"\1\2:where(main, footer) \3", style[2], flags=re.M,
        )
        return style[1] + rules + style[3]

    return re.sub(r"(<style>)(.*?)(</style>)", scope, page, flags=re.S)


def main():
    for folder in sorted(ROOT.iterdir()):
        page = folder / "index.html"
        if not folder.is_dir() or not page.is_file():
            continue
        text = page.read_text(encoding="utf-8")
        if not re.search(r'href=["\']deck\.html(?:[?"\'])', text):
            continue
        result = with_navigation(text)
        if result != text:
            page.write_text(result, encoding="utf-8", newline="\n")
        print(f"Site navigation: {folder.name}")


if __name__ == "__main__":
    main()
