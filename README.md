# Bangladesh Law Index

An open, searchable index of Bangladesh legislation, maintained by
**Saadman Sakib Sachcha** as part of [CASEBOOKS by Saadman](https://casebooksbd.com).

## বাংলাদেশ আইন সূচি

বাংলাদেশের আইন খুঁজে পাওয়া সহজ করার জন্য এই উন্মুক্ত সূচি। প্রতিটি আইনের
নাম, নম্বর, বছর, বিভাগ এবং সরকারি Laws of Bangladesh (BDLaws) ওয়েবসাইটে
সেই আইনের সরাসরি লিংক এখানে দেওয়া আছে।

এটা সাধারণ সচেতনতামূলক তথ্য। নির্দিষ্ট মামলার জন্য আইনজীবীর পরামর্শ নিন।

## What is in this repository

- `data/laws.json` — machine-readable index (961 verified entries)
- `data/laws.csv` — the same index as a spreadsheet-friendly CSV
- `index.html` — a lightweight search page (no build step, no dependencies)
- `scripts/validate.py` — checks the data for duplicates and broken fields

Each entry contains only public metadata:

| Field | Meaning |
|---|---|
| `title` | Official title as listed by BDLaws |
| `act_number` | Act/ordinance number where shown |
| `year` | Year of the legislation |
| `category` | Subject category, where assigned |
| `official_url` | Direct link to the law on bdlaws.minlaw.gov.bd |
| `status` | `repealed`, or `status_pending_verification` where the current legal status has not yet been individually confirmed |

## Important notes

- This repository contains **metadata and links only**. It does not reproduce
  the full text of any law. Always read the official text at the linked
  BDLaws page before relying on it.
- An entry marked `status_pending_verification` must not be assumed to be
  currently in force. Check the official page for repeal or amendment notices.
- The index is being expanded and verified in batches. Corrections are welcome.

## Use the search page

Open `index.html` through any static file server, for example:

```bash
python3 -m http.server 8000
```

Then visit `http://localhost:8000`.

## Validate the data

```bash
python3 scripts/validate.py
```

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Please include the official BDLaws
link for every correction or addition — unverified entries are not merged.

## Licence

The code in this repository is released under the MIT Licence (see
[LICENSE](LICENSE)). The index metadata is compiled from public listings;
the laws themselves belong to the Government of Bangladesh and are linked,
not copied.
