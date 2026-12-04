#!/usr/bin/env python3
"""Regenerate sitemap.xml with true per-file lastmod dates from Git / working tree."""

from __future__ import annotations

import datetime as dt
import subprocess
from pathlib import Path

BASE_URL = "https://firdowsrahaman.github.io"
ROOT = Path(__file__).resolve().parent


def _dirty_paths() -> set[str]:
    out = subprocess.check_output(["git", "status", "--porcelain"], cwd=ROOT, text=True)
    dirty: set[str] = set()
    for line in out.splitlines():
        if not line.strip():
            continue
        rel = line[3:].strip().split(" -> ")[-1].strip('"')
        dirty.add(rel)
    return dirty


def _lastmod_for(rel_path: str, dirty: set[str], today: str) -> str:
    if rel_path in dirty:
        return today
    res = subprocess.run(
        ["git", "log", "-1", "--format=%cs", "--", rel_path],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    date_str = res.stdout.strip()
    if date_str:
        return date_str
    mtime = (ROOT / rel_path).stat().st_mtime
    return dt.datetime.fromtimestamp(mtime, tz=dt.UTC).strftime("%Y-%m-%d")


def _url_for(rel_path: str) -> str:
    if rel_path == "index.html":
        return f"{BASE_URL}/"
    if rel_path.endswith("/index.html"):
        return f"{BASE_URL}/{rel_path[:-len('index.html')]}"
    return f"{BASE_URL}/{rel_path}"


def _priority_for(rel_path: str) -> str:
    if rel_path == "index.html":
        return "1.0"
    if rel_path.startswith("solutions/"):
        return "0.9"
    if rel_path == "guides/index.html":
        return "0.7"
    return "0.8"


def main() -> None:
    dirty = _dirty_paths()
    today = dt.datetime.now(dt.UTC).strftime("%Y-%m-%d")

    candidates: list[str] = ["index.html"]
    for folder in ("solutions", "guides", "case-studies"):
        folder_path = ROOT / folder
        if not folder_path.exists():
            continue
        for p in sorted(folder_path.glob("*.html")):
            candidates.append(f"{folder}/{p.name}")

    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for rel in candidates:
        loc = _url_for(rel)
        lastmod = _lastmod_for(rel, dirty, today)
        prio = _priority_for(rel)
        lines.extend(
            [
                "  <url>",
                f"    <loc>{loc}</loc>",
                f"    <lastmod>{lastmod}</lastmod>",
                "    <changefreq>monthly</changefreq>",
                f"    <priority>{prio}</priority>",
                "  </url>",
            ]
        )
    lines.append("</urlset>")
    (ROOT / "sitemap.xml").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote sitemap.xml with {len(candidates)} URLs.")


if __name__ == "__main__":
    main()
