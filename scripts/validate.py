#!/usr/bin/env python3
"""Validate data/laws.json: required fields, official URLs, duplicates."""
import json
import pathlib
import sys

path = pathlib.Path(__file__).resolve().parent.parent / "data" / "laws.json"
laws = json.loads(path.read_text(encoding="utf-8"))

errors = []
seen_urls = set()
for i, law in enumerate(laws):
    if not law.get("title"):
        errors.append(f"entry {i}: missing title")
    url = law.get("official_url", "")
    if not url.startswith("https://bdlaws.minlaw.gov.bd/"):
        errors.append(f"entry {i} ({law.get('title')}): non-official URL {url!r}")
    if url in seen_urls:
        errors.append(f"entry {i} ({law.get('title')}): duplicate URL {url}")
    seen_urls.add(url)
    if law.get("status") not in ("repealed", "status_pending_verification"):
        errors.append(f"entry {i} ({law.get('title')}): bad status {law.get('status')!r}")

if errors:
    print("\n".join(errors))
    sys.exit(1)
print(f"OK: {len(laws)} entries, all with unique official BDLaws URLs.")
