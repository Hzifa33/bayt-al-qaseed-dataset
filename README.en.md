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

| Format | Files | Size | Best For |
|---|---|---:|---|
| **SQLite (UTF-8 + FTS5)** | `bayt-al-qaseed-plain.db.xz` | `189 MB` | Apps, servers, and full-text Arabic search |
| **SQLite (Compact)** | `bayt-al-qaseed-compact.db.xz` | `181 MB` | Mobile and storage-constrained environments |
| **JSONL** | `poems.jsonl.zst`, `verses.jsonl.zst`, `poets.jsonl.gz` | `167` / `175` / `7.5 MB` | Streaming, Node.js, MongoDB, indexing |
| **JSON** | `poems-by-era-json.tar.zst`, `poets.json.gz`, `taxonomies.json` | `162` / `7.5 MB` | Web apps and loading individual eras |
| **Apache Parquet** | `poems.parquet`, `verses.parquet`, `poets.parquet` | `162` / `165` / `6.5 MB` | DuckDB, Pandas, Polars, Hugging Face Datasets |
| **CSV** | `poems.csv.zst`, `verses.csv.zst`, `poets.csv.gz` | `153` / `161` / `7.2 MB` | PostgreSQL `COPY`, MySQL, analytics |
| **Plain Text** | `corpus-plain-text.txt.zst` | `149 MB` | Arabic NLP and language model training |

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
