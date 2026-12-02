"""Build checks for mintyideas.com. Run automatically at the end of build.py.

1. Placeholder lint: fails the build if sample text, TODOs, or em dashes reach the live site.
2. Link check: fails the build if a page links to a local file that does not exist.

Both scan dist/site (the production build). If either finds a problem, the GitHub Actions
deploy stops and the live site keeps its last good version.
"""
import os, re, sys
from html.parser import HTMLParser
from urllib.parse import urlsplit

PLACEHOLDERS = [
    (re.compile(r"\[[A-Za-z][^\]\n<>]{2,}\]"), "bracketed sample text"),
    (re.compile(r"@yourbrand", re.I), "@yourbrand"),
    (re.compile(r"lorem ipsum", re.I), "lorem ipsum"),
    (re.compile(r"\bTODO\b"), "TODO"),
    (re.compile(r"\bTBD\b"), "TBD"),
    (re.compile(r"Add profile link", re.I), "Add profile link"),
    (re.compile("—"), "em dash"),
]
TEXT_ATTRS = {"alt", "title", "aria-label", "placeholder", "content", "value"}
LINK_ATTRS = {"href", "src", "poster"}


class PageScan(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.skip = 0          # inside <script> or <style>
        self.texts = []        # (line, text) visible to people
        self.links = []        # (line, url)

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style"):
            self.skip += 1
        line = self.getpos()[0]
        for k, v in attrs:
            if v is None:
                continue
            if k in TEXT_ATTRS:
                self.texts.append((line, v))
            if k in LINK_ATTRS:
                self.links.append((line, v))
            if k == "srcset":
                for part in v.split(","):
                    if part.strip():
                        self.links.append((line, part.strip().split()[0]))

    def handle_endtag(self, tag):
        if tag in ("script", "style") and self.skip:
            self.skip -= 1

    def handle_data(self, data):
        if not self.skip and data.strip():
            self.texts.append((self.getpos()[0], data))


def html_files(base):
    for root, _, files in os.walk(base):
        for f in files:
            if f.endswith(".html"):
                yield os.path.join(root, f)


def local_target(base, link, domain):
    """Return the file a local link should resolve to, or None for external links."""
    if link.startswith(domain):
        link = link[len(domain):] or "/"
    if not link.startswith("/") or link.startswith("//"):
        return None  # external, mailto:, tel:, #anchor, or relative (preview only)
    path = urlsplit(link).path
    target = os.path.join(base, path.lstrip("/"))
    if path.endswith("/"):
        return os.path.join(target, "index.html")
    if not os.path.splitext(path)[1]:
        # GitHub Pages serves /page from page/index.html or page.html
        if os.path.exists(target + ".html"):
            return target + ".html"
        return os.path.join(target, "index.html")
    return target


def run(base, domain):
    problems = []
    for path in sorted(html_files(base)):
        rel = os.path.relpath(path, base)
        scan = PageScan()
        with open(path, encoding="utf-8") as fh:
            scan.feed(fh.read())
        for line, text in scan.texts:
            for rx, label in PLACEHOLDERS:
                m = rx.search(text)
                if m:
                    problems.append(f"{rel}:{line}: {label}: {m.group(0)!r}")
        for line, link in scan.links:
            target = local_target(base, link, domain)
            if target and not os.path.exists(target):
                problems.append(f"{rel}:{line}: broken link: {link}")
    if problems:
        print("\nBuild checks failed. Fix these before the site can deploy:")
        for p in problems:
            print("  " + p)
        return False
    print("Build checks passed: no placeholders, no broken local links.")
    return True


if __name__ == "__main__":
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from content import DOMAIN
    base = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "dist", "site")
    sys.exit(0 if run(base, DOMAIN) else 1)
