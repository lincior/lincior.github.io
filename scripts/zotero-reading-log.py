"""Pull the public part of a Zotero library into _data/reading-log.json.

Only items tagged "public" are published, with their child notes.
Everything else in the library stays private.

Environment variables:
  ZOTERO_USER_ID   numeric user ID (zotero.org/settings/keys, "Your user ID")
  ZOTERO_API_KEY   read-only API key

Usage: python scripts/zotero-reading-log.py [output path]
Uses the standard library only.
"""
import html
import json
import os
import re
import sys
import urllib.parse
import urllib.request
from html.parser import HTMLParser

API = "https://api.zotero.org"
TAG = "public"
OUT = sys.argv[1] if len(sys.argv) > 1 else "_data/reading-log.json"

# Item types that are attachments or notes, not things you read.
SKIP_TYPES = {"attachment", "note", "annotation"}


def get(path, params=None):
    """GET every page of a Zotero API list endpoint and return all results."""
    params = dict(params or {}, format="json", limit=100)
    headers = {"Zotero-API-Version": "3", "Zotero-API-Key": os.environ["ZOTERO_API_KEY"]}
    results, start = [], 0
    while True:
        params["start"] = start
        url = f"{API}{path}?{urllib.parse.urlencode(params)}"
        with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=60) as r:
            page = json.load(r)
            total = int(r.headers.get("Total-Results", len(page)))
        results.extend(page)
        start += len(page)
        if not page or start >= total:
            return results


class _Text(HTMLParser):
    """Turn a Zotero note (HTML) into plain paragraphs. No markup is kept, so nothing unsafe reaches the page."""

    BLOCKS = {"p", "div", "br", "li", "h1", "h2", "h3", "h4", "h5", "h6", "blockquote", "tr"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []

    def handle_starttag(self, tag, attrs):
        if tag in self.BLOCKS:
            self.parts.append("\n")
        if tag == "li":
            self.parts.append("• ")

    def handle_endtag(self, tag):
        if tag in self.BLOCKS:
            self.parts.append("\n")

    def handle_data(self, data):
        self.parts.append(data)

    def paragraphs(self):
        text = "".join(self.parts)
        lines = (re.sub(r"[ \t\u00a0]+", " ", l).strip() for l in text.split("\n"))
        return [l for l in lines if l]


def note_text(note_html):
    p = _Text()
    p.feed(note_html or "")
    return p.paragraphs()


def arxiv_id(d):
    for field in (d.get("archiveID", ""), d.get("url", ""), d.get("extra", ""), d.get("DOI", "")):
        m = re.search(r"(?:arxiv[:./]|abs/|pdf/)\s*(\d{4}\.\d{4,5})", field, re.I)
        if m:
            return m.group(1)
    return None


def author(c):
    if c.get("name"):
        return c["name"]
    return " ".join(x for x in (c.get("firstName"), c.get("lastName")) if x)


def entry(item, notes):
    d = item["data"]
    aid = arxiv_id(d)
    url = d.get("url") or (f"https://doi.org/{d['DOI']}" if d.get("DOI") else None)
    if aid and not url:
        url = f"https://arxiv.org/abs/{aid}"
    year = re.search(r"\d{4}", d.get("date", "") or "")
    # Manual and automatic tags (e.g. arXiv subject categories), except the selection tag.
    tags = sorted({t["tag"] for t in d.get("tags", []) if t["tag"] != TAG}, key=str.lower)
    return {
        "key": d["key"],
        "title": html.unescape(d.get("title", "")).strip(),
        "authors": [author(c) for c in d.get("creators", []) if c.get("creatorType", "author") == "author"],
        "year": year.group(0) if year else None,
        "venue": d.get("publicationTitle") or d.get("proceedingsTitle") or d.get("conferenceName")
        or d.get("repository") or d.get("publisher") or ("arXiv" if aid else None),
        "type": d.get("itemType"),
        "url": url,
        "arxiv": aid,
        "abstract": (d.get("abstractNote") or "").strip() or None,
        "tags": tags,
        "notes": notes,
        "added": d.get("dateAdded"),
    }


def main():
    user = os.environ.get("ZOTERO_USER_ID", "").strip()
    if not user:
        print("ZOTERO_USER_ID is not set: nothing to sync.")
        return
    lib = f"/users/{user}"
    items = get(f"{lib}/items/top", {"tag": TAG})
    print(f"Tag {TAG!r}: {len(items)} items")

    entries = []
    for item in items:
        if item["data"].get("itemType") in SKIP_TYPES:
            continue
        notes = []
        if item.get("meta", {}).get("numChildren"):
            for child in get(f"{lib}/items/{item['key']}/children"):
                if child["data"].get("itemType") == "note":
                    notes.extend(note_text(child["data"].get("note")))
        entries.append(entry(item, notes))

    entries.sort(key=lambda e: e["added"] or "", reverse=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(entries, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(f"Wrote {len(entries)} entries to {OUT}")


if __name__ == "__main__":
    main()
