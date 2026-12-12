<div align="center">

<img src="assets/hero-banner.png" alt="Bayt Al-Qaseed — Open Arabic Poetry Dataset" width="100%" />

<h3>✦ Bayt Al-Qaseed Arabic Poetry Dataset for Developers and Researchers ✦</h3>

<p>
  <a href="README.md">العربية</a> &nbsp;•&nbsp;
  <a href="https://github.com/Hzifa33/bayt-al-qaseed-dataset/releases/tag/v1.0.0">Releases</a> &nbsp;•&nbsp;
  <a href="https://github.com/Hzifa33/bayt-al-qaseed">Bayt Al-Qaseed App</a> &nbsp;•&nbsp;
  <a href="docs/FORMATS.md">Formats</a> &nbsp;•&nbsp;
  <a href="docs/ENCODING.md">Encoding</a>
</p>

</div>

---

## Overview

This repository publishes the database of **[Bayt Al-Qaseed](https://github.com/Hzifa33/bayt-al-qaseed)** in standard, developer-ready formats for web applications, search engines, and Arabic NLP research.

The corpus contains **5,626,336 verses**, **338,134 poems**, and **17,244 poets** across **13 literary eras**, **47 meters**, **33 rhymes**, **10 themes**, and a **127-feeling atlas**. All release files are converted, verified, and published automatically via GitHub Actions.

Lightweight reference tables (`data/taxonomies/`) and a 100-poem sample (`samples/`) are committed directly to the repository for immediate inspection.

## Release Formats (`v1.0.0`)

Click any format card below to download directly, or browse all 19 verified files on the [v1.0.0 Release Page](https://github.com/Hzifa33/bayt-al-qaseed-dataset/releases/tag/v1.0.0):

<div align="center">

<p>
  <a href="https://github.com/Hzifa33/bayt-al-qaseed-dataset/releases/download/v1.0.0/bayt-al-qaseed-plain.db.xz"><img src="assets/cards/en/fmt-sqlite.png" width="260" height="124" alt="SQLite (UTF-8) — 189 MB" /></a>
  <a href="https://github.com/Hzifa33/bayt-al-qaseed-dataset/releases/download/v1.0.0/poems.jsonl.zst"><img src="assets/cards/en/fmt-jsonl.png" width="260" height="124" alt="JSONL — 167 MB" /></a>
  <a href="https://github.com/Hzifa33/bayt-al-qaseed-dataset/releases/download/v1.0.0/poems.parquet"><img src="assets/cards/en/fmt-parquet.png" width="260" height="124" alt="Apache Parquet — 162 MB" /></a>
  <a href="https://github.com/Hzifa33/bayt-al-qaseed-dataset/releases/download/v1.0.0/poems-by-era-json.tar.zst"><img src="assets/cards/en/fmt-json.png" width="260" height="124" alt="JSON by Era — 162 MB" /></a>
  <a href="https://github.com/Hzifa33/bayt-al-qaseed-dataset/releases/download/v1.0.0/poems.csv.zst"><img src="assets/cards/en/fmt-csv.png" width="260" height="124" alt="CSV & SQL — 153 MB" /></a>
  <a href="https://github.com/Hzifa33/bayt-al-qaseed-dataset/releases/download/v1.0.0/corpus-plain-text.txt.zst"><img src="assets/cards/en/fmt-text.png" width="260" height="124" alt="Plain Text — 149 MB" /></a>
</p>

</div>

<details>
<summary><b>View all 19 release assets</b></summary>

- **SQLite:** [`bayt-al-qaseed-plain.db.xz`](https://github.com/Hzifa33/bayt-al-qaseed-dataset/releases/download/v1.0.0/bayt-al-qaseed-plain.db.xz) (`189 MB`) · [`bayt-al-qaseed-compact.db.xz`](https://github.com/Hzifa33/bayt-al-qaseed-dataset/releases/download/v1.0.0/bayt-al-qaseed-compact.db.xz) (`181 MB`)
- **JSONL:** [`poems.jsonl.zst`](https://github.com/Hzifa33/bayt-al-qaseed-dataset/releases/download/v1.0.0/poems.jsonl.zst) (`167 MB`) · [`verses.jsonl.zst`](https://github.com/Hzifa33/bayt-al-qaseed-dataset/releases/download/v1.0.0/verses.jsonl.zst) (`175 MB`) · [`poets.jsonl.gz`](https://github.com/Hzifa33/bayt-al-qaseed-dataset/releases/download/v1.0.0/poets.jsonl.gz) (`7.5 MB`)
- **JSON:** [`poems-by-era-json.tar.zst`](https://github.com/Hzifa33/bayt-al-qaseed-dataset/releases/download/v1.0.0/poems-by-era-json.tar.zst) (`162 MB`) · [`poets.json.gz`](https://github.com/Hzifa33/bayt-al-qaseed-dataset/releases/download/v1.0.0/poets.json.gz) (`7.5 MB`) · [`taxonomies.json`](https://github.com/Hzifa33/bayt-al-qaseed-dataset/releases/download/v1.0.0/taxonomies.json) · [`featured_verses.json`](https://github.com/Hzifa33/bayt-al-qaseed-dataset/releases/download/v1.0.0/featured_verses.json)
- **Parquet:** [`poems.parquet`](https://github.com/Hzifa33/bayt-al-qaseed-dataset/releases/download/v1.0.0/poems.parquet) (`162 MB`) · [`verses.parquet`](https://github.com/Hzifa33/bayt-al-qaseed-dataset/releases/download/v1.0.0/verses.parquet) (`165 MB`) · [`poets.parquet`](https://github.com/Hzifa33/bayt-al-qaseed-dataset/releases/download/v1.0.0/poets.parquet) (`6.5 MB`)
- **CSV:** [`poems.csv.zst`](https://github.com/Hzifa33/bayt-al-qaseed-dataset/releases/download/v1.0.0/poems.csv.zst) (`153 MB`) · [`verses.csv.zst`](https://github.com/Hzifa33/bayt-al-qaseed-dataset/releases/download/v1.0.0/verses.csv.zst) (`161 MB`) · [`poets.csv.gz`](https://github.com/Hzifa33/bayt-al-qaseed-dataset/releases/download/v1.0.0/poets.csv.gz) (`7.2 MB`) · [`featured_verses.csv`](https://github.com/Hzifa33/bayt-al-qaseed-dataset/releases/download/v1.0.0/featured_verses.csv)
- **Plain Text & Metadata:** [`corpus-plain-text.txt.zst`](https://github.com/Hzifa33/bayt-al-qaseed-dataset/releases/download/v1.0.0/corpus-plain-text.txt.zst) (`149 MB`) · [`manifest.json`](https://github.com/Hzifa33/bayt-al-qaseed-dataset/releases/download/v1.0.0/manifest.json) · [`SHA256SUMS.txt`](https://github.com/Hzifa33/bayt-al-qaseed-dataset/releases/download/v1.0.0/SHA256SUMS.txt)

</details>

## Quick Start

```bash
gh release download v1.0.0 -R Hzifa33/bayt-al-qaseed-dataset -p "bayt-al-qaseed-plain.db.xz" -D downloads/
xz -d downloads/bayt-al-qaseed-plain.db.xz
```

```python
from sdk.python.bayt_qaseed import BaytQaseedDB

with BaytQaseedDB("downloads/bayt-al-qaseed-plain.db") as db:
    for hit in db.search("قفا نبك", limit=5):
        print(hit["poet_name"], "—", hit["title"])
```

```python
import duckdb
duckdb.sql("SELECT era_name, COUNT(*) poems FROM 'downloads/poems.parquet' GROUP BY 1 ORDER BY 2 DESC").show()
```

## Repository Contents

- `sdk/` — Zero-dependency readers for Python, JavaScript/TypeScript, and Dart.
- `schemas/` — DDL schemas for SQLite, PostgreSQL, MySQL, and JSON Schema definitions.
- `scripts/` — Multi-format export pipeline, integrity verifier, and PostgreSQL/MongoDB loaders.
- `examples/` — Ready-to-run DuckDB, Hugging Face, Node.js API, and SQL examples.
- `data/taxonomies/` & `samples/` — Complete taxonomy JSONs and sample slices.

## License

Code, schemas, and SDKs are licensed under the **[MIT License](LICENSE)**. See **[`DATA_NOTICE.md`](DATA_NOTICE.md)** for corpus attribution and citation details.
