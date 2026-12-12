<div align="center">

<img src="assets/hero-banner.png" alt="Bayt Al-Qaseed Open Arabic Poetry Dataset" width="100%" />

<h3>✦ Open Arabic Poetry Dataset for Developers, Web Apps & Arabic NLP / LLMs ✦</h3>

<p>
  <a href="README.md">النسخة العربية (Arabic README)</a> &nbsp;•&nbsp;
  <a href="https://github.com/Hzifa33/bayt-al-qaseed-dataset/releases/latest">Download Releases</a> &nbsp;•&nbsp;
  <a href="https://github.com/Hzifa33/bayt-al-qaseed">Bayt Al-Qaseed Android App</a> &nbsp;•&nbsp;
  <a href="docs/FORMATS.md">Format Guide</a> &nbsp;•&nbsp;
  <a href="docs/ENCODING.md">Encoding Spec</a>
</p>

</div>

---

## Overview

**Bayt Al-Qaseed Dataset (`Hzifa33/bayt-al-qaseed-dataset`)** is the official public developer-focused data repository extracted from the **[Bayt Al-Qaseed](https://github.com/Hzifa33/bayt-al-qaseed)** offline Arabic poetry encyclopedia.

It packages **5,626,336 verses**, **338,134 deduplicated poems**, and **17,244 poets** across **13 literary eras**, **47 prosodic meters**, **33 rhymes**, **10 themes**, and a **127-emotion Feelings Atlas** — automatically converted, verified, and published in **8+ developer-ready formats** via **GitHub Actions**.

## Available Formats (GitHub Releases)

| Format | Release Asset(s) | Ideal For |
|---|---|---|
| **Standard UTF-8 SQLite + FTS5** | `bayt-al-qaseed-plain.db.xz` | Web backends, desktop apps, SQL analytics, instant sub-5ms Arabic search (zero custom decoding) |
| **Compact Mobile SQLite (`arabic1b`)** | `bayt-al-qaseed-compact.db.xz` | Flutter / Android / iOS offline apps (~190 MB) |
| **NDJSON / JSONL** | `poems.jsonl.zst`, `poets.jsonl.gz`, `verses.jsonl.zst` | Streaming pipelines, Node.js, MongoDB, Elasticsearch, RAG & embeddings |
| **Era-Partitioned JSON** | `poems-by-era-json.tar.zst`, `poets.json.gz`, `taxonomies.json` | Loading individual eras (Jahili, Abbasi, Andalusi, etc.) in web apps |
| **Apache Parquet (Zstd)** | `poems.parquet`, `poets.parquet`, `verses.parquet` | DuckDB, Pandas, Polars, Spark, Hugging Face Datasets |
| **RFC-4180 CSV** | `poems.csv.zst`, `poets.csv.gz`, `verses.csv.zst`, `featured_verses.csv` | PostgreSQL `COPY`, MySQL `LOAD DATA`, R, Excel |
| **LLM Plain-Text Corpus** | `corpus-plain-text.txt.zst` | Arabic LLM pre-training, tokenizer training |
| **Checksums & Manifest** | `manifest.json`, `SHA256SUMS.txt` | Reproducible pipelines & cryptographic integrity checks |

## Quick Start

```bash
# Download Standard SQLite (UTF-8 + FTS5)
gh release download v1.0.0 -R Hzifa33/bayt-al-qaseed-dataset -p "bayt-al-qaseed-plain.db.xz" -D downloads/
xz -d downloads/bayt-al-qaseed-plain.db.xz

# Or run the zero-dependency sample API immediately (no download needed!)
node examples/node_poetry_api.mjs
```

```python
# Zero-dependency Python SDK (supports both Plain & Compact SQLite editions)
from sdk.python.bayt_qaseed import BaytQaseedDB

with BaytQaseedDB("downloads/bayt-al-qaseed-plain.db") as db:
    for hit in db.search("قفا نبك", limit=5):
        print(hit["poet_name"], "—", hit["title"])
```

```python
# Query 5.62M verses in <1s with DuckDB
import duckdb
duckdb.sql("SELECT era_name, COUNT(*) poems FROM 'downloads/poems.parquet' GROUP BY 1 ORDER BY 2 DESC").show()
```

## Included Developer Kits

- `sdk/python/bayt_qaseed.py` — Unified Python SDK (Plain + Compact SQLite, Arabic normalizer, JSONL reader)
- `sdk/javascript/bayt_qaseed.mjs` + `types.d.ts` — ESM Node.js + TypeScript SDK
- `sdk/dart/arabic_codec.dart` — Reference Dart `arabic1b` codec
- `schemas/` — SQLite, PostgreSQL, MySQL DDL + JSON Schemas
- `scripts/` — Streaming multi-format exporter, QA verifier, PostgreSQL & MongoDB 1-command loaders
- `data/taxonomies/` & `samples/` — Directly browsable JSON taxonomies and 100-poem multi-format samples

## License & Attribution

Code, scripts, schemas, and SDKs are licensed under the **[MIT License](LICENSE)**. See **[`DATA_NOTICE.md`](DATA_NOTICE.md)** for cultural heritage open-data guidance and BibTeX citation.
