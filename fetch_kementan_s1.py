"""
Politely fetch all S-1 (including D-IV/S-1) CPNS 2026 formations from the official
Ministry of Agriculture portal (https://casn.pertanian.go.id/2026/formasi?jenjang=S1)
via its standard Inertia.js pagination endpoint, respecting X-RateLimit-Limit.
"""

from __future__ import annotations

import json
import time
import urllib.error
import urllib.request
from pathlib import Path

OUT_FILE = Path(__file__).resolve().parent / "kementan_2026_s1.json"
INERTIA_VERSION = "6061856fb4c3d763ad65dad1e6bb0c17"


def fetch_page(page: int) -> dict:
    url = f"https://casn.pertanian.go.id/2026/formasi?jenjang=S1&page={page}"
    req = urllib.request.Request(
        url,
        headers={
            "X-Inertia": "true",
            "X-Inertia-Version": INERTIA_VERSION,
            "Accept": "application/json, text/plain, */*",
        },
    )
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            if e.code == 429 and attempt < 3:
                wait = 4 * (attempt + 1)
                print(f"  Page {page}: HTTP 429, waiting {wait}s...")
                time.sleep(wait)
                continue
            raise


def main() -> None:
    first = fetch_page(1)
    props = first["props"]
    meta = props["hasil"]["meta"]
    total_pages = int(meta["jumlahHalaman"])
    total_items = int(meta["total"])
    print(f"Kementan 2026 S1: {total_items} formations across {total_pages} pages")

    all_items = list(props["hasil"]["data"])
    seen_ids = {item["id"] for item in all_items}

    for page in range(2, total_pages + 1):
        time.sleep(0.8)
        payload = fetch_page(page)
        page_items = payload["props"]["hasil"]["data"]
        for item in page_items:
            if item["id"] not in seen_ids:
                seen_ids.add(item["id"])
                all_items.append(item)
        if page % 5 == 0 or page == total_pages:
            print(f"  Fetched page {page}/{total_pages} (collected {len(all_items)} items)")

    bundle = {
        "source": "https://casn.pertanian.go.id/2026/formasi?jenjang=S1",
        "periode": props.get("periode"),
        "ringkasan": props["hasil"].get("ringkasan"),
        "rincian": props["hasil"].get("rincian"),
        "total_fetched": len(all_items),
        "data": all_items,
    }
    OUT_FILE.write_text(json.dumps(bundle, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Saved {len(all_items)} Kementan S1 formations to {OUT_FILE}")


if __name__ == "__main__":
    main()
