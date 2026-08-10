#!/usr/bin/env python3
"""Validate the North London Dog Walking static site.

Checks: titles, meta descriptions, H1s, canonicals, JSON-LD, internal links,
word counts, and sitemap coverage. Run from the repo root:
    python3 scripts/validate_site.py
"""

import os
import re
import sys
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

PAGES = [
    "/", "/dog-walking-services-in-north-london/", "/dog-walking-in-north-london/",
    "/solo-dog-walks-in-north-london/", "/group-dog-walks-in-north-london/",
    "/puppy-visits-in-north-london/", "/dog-boarding-in-north-london/",
    "/overnight-pet-sitting-in-north-london/", "/cat-visits-in-north-london/",
    "/dog-taxi-in-north-london/", "/about-us/", "/projects/",
    "/hampstead-heath-morning-solo/", "/puppy-socialisation-in-highgate-woods/",
    "/group-walk-at-alexandra-park/", "/contacts/",
]

problems = []
warnings = []


def page_path(route):
    if route == "/":
        return os.path.join(ROOT, "index.html")
    return os.path.join(ROOT, route.strip("/"), "index.html")


def main():
    htmls = {}

    for route in PAGES:
        path = page_path(route)
        if not os.path.exists(path):
            problems.append(f"MISSING page: {route}")
            continue
        with open(path, encoding="utf-8") as f:
            htmls[route] = f.read()

    if not htmls:
        print("No pages found. Aborting.")
        sys.exit(1)

    for route, html in htmls.items():
        # Title
        m = re.search(r"<title>(.*?)</title>", html, re.S)
        if not m:
            problems.append(f"{route}: no <title>")
        else:
            t = m.group(1).strip()
            if len(t) > 70:
                warnings.append(f"{route}: title {len(t)} chars (over 70): {t[:60]}...")
            if "North London Dog Walking" not in t:
                problems.append(f"{route}: title missing brand: {t}")

        # Meta description
        m = re.search(r'<meta name="description" content="([^"]*)"', html)
        if not m:
            problems.append(f"{route}: no meta description")
        else:
            d = m.group(1)
            if len(d) > 165:
                warnings.append(f"{route}: meta description {len(d)} chars (over 165)")

        # Canonical
        m = re.search(r'<link rel="canonical" href="([^"]+)"', html)
        expected = "https://dogwalkingnorthlondon.co.uk" + route
        if not m:
            problems.append(f"{route}: no canonical")
        elif m.group(1) != expected:
            problems.append(f"{route}: canonical {m.group(1)} != {expected}")

        # Exactly one H1
        h1s = re.findall(r"<h1[^>]*>(.*?)</h1>", html, re.S)
        if len(h1s) != 1:
            problems.append(f"{route}: {len(h1s)} H1s found")
        else:
            h1 = re.sub(r"<[^>]+>", "", h1s[0]).strip()
            if len(h1) < 10:
                problems.append(f"{route}: H1 too short: {h1}")

        # Word count (rough: strip tags)
        text = re.sub(r"<script.*?</script>", " ", html, flags=re.S)
        text = re.sub(r"<style.*?</style>", " ", text, flags=re.S)
        text = re.sub(r"<[^>]+>", " ", text)
        words = len(re.findall(r"\b\w+\b", text))
        if route == "/" and words < 900:
            warnings.append(f"{route}: only {words} words (homepage should be substantial)")
        if route not in ("/",) and words < 300:
            warnings.append(f"{route}: only {words} words")

        # JSON-LD parses
        for ld in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S):
            try:
                import json
                json.loads(ld)
            except Exception as e:
                problems.append(f"{route}: JSON-LD parse error: {e}")

        # Internal links point at real pages / assets
        for href in re.findall(r'href="(/[^"]*)"', html):
            href = href.split("#")[0]
            if href == "/thanks.html":
                continue
            if href.startswith(("/css/", "/js/", "/assets/")):
                if not os.path.exists(os.path.join(ROOT, href.lstrip("/"))):
                    problems.append(f"{route}: broken asset link -> {href}")
                continue
            target = page_path(href)
            if not os.path.exists(target):
                problems.append(f"{route}: broken internal link -> {href}")

        # Em dashes (copy rule: never)
        if "—" in html:
            problems.append(f"{route}: contains em dash (—)")

        # Placeholder phone leaks
        for pat in [r"07700\s?900123", r"hello@dogwalkingnorthlondon\.co\.uk"]:
            if re.search(pat, html):
                warnings.append(f"{route}: still contains placeholder contact ({pat})")

    # Sitemap coverage
    try:
        tree = ET.parse(os.path.join(ROOT, "sitemap.xml"))
        ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
        sitemap_urls = {loc.text for loc in tree.findall(".//s:loc", ns) if loc.text}
        expected_urls = {"https://dogwalkingnorthlondon.co.uk" + r for r in PAGES}
        missing = expected_urls - sitemap_urls
        extra = sitemap_urls - expected_urls
        for u in sorted(missing):
            problems.append(f"sitemap missing: {u}")
        for u in sorted(extra):
            warnings.append(f"sitemap extra: {u}")
    except Exception as e:
        problems.append(f"sitemap.xml: {e}")

    # robots.txt
    robots = os.path.join(ROOT, "robots.txt")
    if not os.path.exists(robots):
        problems.append("robots.txt missing")
    else:
        with open(robots) as f:
            if "sitemap.xml" not in f.read().lower():
                problems.append("robots.txt missing Sitemap line")

    print(f"Checked {len(PAGES)} pages")
    if problems:
        print(f"\nPROBLEMS ({len(problems)}):")
        for p in problems:
            print("  [x]", p)
    else:
        print("\nNo problems found.")
    if warnings:
        print(f"\nWARNINGS ({len(warnings)}):")
        for w in warnings:
            print("  [!]", w)
    else:
        print("No warnings.")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
