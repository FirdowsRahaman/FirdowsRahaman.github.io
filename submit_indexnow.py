#!/usr/bin/env python3
"""Submit all site URLs to IndexNow (Bing, Yandex, Seznam, Naver)."""

import json
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

HOST = "firdowsrahaman.github.io"
KEY = "39f4dfb92e521760a84e889c101396c8"
KEY_LOCATION = f"https://{HOST}/{KEY}.txt"
INDEXNOW_ENDPOINT = "https://api.indexnow.org/indexnow"

def get_urls_from_sitemap():
    sitemap_path = Path(__file__).parent / "sitemap.xml"
    tree = ET.parse(sitemap_path)
    root = tree.getroot()
    # xml namespace
    ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    urls = [loc.text.strip() for loc in root.findall(".//sm:loc", ns)]
    return urls

def submit():
    urls = get_urls_from_sitemap()
    print(f"Found {len(urls)} URLs in sitemap.xml to submit to IndexNow:")
    for u in urls:
        print(f" - {u}")

    payload = {
        "host": HOST,
        "key": KEY,
        "keyLocation": KEY_LOCATION,
        "urlList": urls
    }

    req = urllib.request.Request(
        INDEXNOW_ENDPOINT,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json; charset=utf-8"},
        method="POST"
    )

    try:
        with urllib.request.urlopen(req) as resp:
            print(f"\nIndexNow response status: {resp.status} ({resp.reason})")
            if resp.status in (200, 202):
                print("Successfully submitted all URLs to IndexNow!")
    except urllib.error.HTTPError as e:
        print(f"\nHTTP Error {e.code}: {e.read().decode()}")
    except Exception as e:
        print(f"\nError submitting to IndexNow: {e}")

if __name__ == "__main__":
    submit()
