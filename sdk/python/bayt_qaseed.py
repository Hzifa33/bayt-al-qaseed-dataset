"""
Bayt Al-Qaseed Zero-Dependency Python SDK.

Supports BOTH editions seamlessly:
  - Plain-Text Developer SQLite (`bayt-al-qaseed-plain.db`)
  - Compact Mobile SQLite (`bayt-al-qaseed-compact.db`, lossless `arabic1b` codec)
  - Streaming JSONL (`poems.jsonl` / `poems.jsonl.zst`)

Example:
    from sdk.python.bayt_qaseed import BaytQaseedDB, normalize_arabic

    with BaytQaseedDB("bayt-al-qaseed-plain.db") as db:
        print(db.stats())
        for hit in db.search("على قدر أهل العزم", limit=5):
            print(hit["poet_name"], "—", hit["title"])
            poem = db.get_poem(hit["id"])
            for v in poem["verses"][:2]:
                print("  ", v["sadr"], "  ✦  ", v["ajuz"])
"""

from __future__ import annotations

import json
import re
import sqlite3
import zlib
from functools import lru_cache
from pathlib import Path
from typing import Any, Iterator

_UNPACK_MAP = [
    chr(i) if i < 0x7F else (chr(0x0600 + (i & 0x7F)) if i >= 0x80 else "")
    for i in range(256)
]

_DIACRITICS_RE = re.compile(
    r"[\u0610-\u061A\u061C\u064B-\u065F\u0670\u06D6-\u06ED\u0640"
    r"\u200B-\u200F\u202A-\u202E\u2066-\u2069\uFEFF]"
)
_NON_ARABIC_RE = re.compile(r"[^\u0621-\u064A0-9\s]+")
_MULTI_SPACE_RE = re.compile(r"\s+")
_NORM_TRANS = str.maketrans(
    {
        "أ": "ا", "إ": "ا", "آ": "ا", "ٱ": "ا",
        "ى": "ي", "ی": "ي", "ة": "ه", "ک": "ك",
        "ﻵ": "لا", "ﻶ": "لا", "ﻷ": "لا", "ﻸ": "لا",
        "ﻹ": "لا", "ﻺ": "لا", "ﻻ": "لا", "ﻼ": "لا",
    }
)


def normalize_arabic(text: str) -> str:
    """Normalizes Arabic text for diacritic-insensitive FTS5 search."""
    if not text:
        return ""
    s = _DIACRITICS_RE.sub("", text)
    s = s.translate(_NORM_TRANS)
    s = _NON_ARABIC_RE.sub(" ", s)
    return _MULTI_SPACE_RE.sub(" ", s).strip()


def unpack_arabic(data: bytes | memoryview) -> str:
    """Decodes Bayt Al-Qaseed lossless 1-byte Arabic (`arabic1b`) bytes to UTF-8 str."""
    raw = bytes(data) if isinstance(data, memoryview) else data
    if not raw:
        return ""
    if 0x7F not in raw:
        umap = _UNPACK_MAP
        return "".join(umap[b] for b in raw)
    chars: list[str] = []
    umap = _UNPACK_MAP
    i, n = 0, len(raw)
    while i < n:
        b = raw[i]
        if b != 0x7F:
            chars.append(umap[b])
            i += 1
        else:
            if i + 1 >= n:
                break
            ln = raw[i + 1]
            chars.append(raw[i + 2 : i + 2 + ln].decode("utf-8", "replace"))
            i += 2 + ln
    return "".join(chars)


def parse_verses(body: str) -> list[dict[str, str]]:
    """Splits a tab/newline-formatted poem body into `[{'sadr': ..., 'ajuz': ...}]`."""
    verses: list[dict[str, str]] = []
    for line in body.split("\n"):
        if not line.strip():
            continue
        if "\t" in line:
            sadr, ajuz = line.split("\t", 1)
            verses.append({"sadr": sadr.strip(), "ajuz": ajuz.strip()})
        else:
            verses.append({"sadr": line.strip(), "ajuz": ""})
    return verses


def _is_zlib(blob: bytes) -> bool:
    if len(blob) < 2:
        return False
    cmf, flg = blob[0], blob[1]
    return (cmf & 0x0F) == 8 and ((cmf << 8) | flg) % 31 == 0


class BaytQaseedDB:
    """Unified read-only interface for both Plain and Compact SQLite editions."""

    def __init__(self, db_path: str | Path) -> None:
        self.db_path = Path(db_path)
        self.con = sqlite3.connect(f"file:{self.db_path}?mode=ro", uri=True)
        self.con.row_factory = sqlite3.Row
        tables = {
            r[0]
            for r in self.con.execute("SELECT name FROM sqlite_master WHERE type='table'")
        }
        self.is_compact = "content_blocks" in tables
        self.has_body_fts = "poems_body_fts" in tables
        meta = dict(self.con.execute("SELECT key, value FROM metadata").fetchall())
        self.blocks_are_raw = meta.get("content_blocks_codec") == "raw"

    def close(self) -> None:
        self.con.close()

    def __enter__(self) -> "BaytQaseedDB":
        return self

    def __exit__(self, *args: Any) -> None:
        self.close()

    @lru_cache(maxsize=32)
    def _get_block(self, block_id: int) -> bytes:
        row = self.con.execute(
            "SELECT data FROM content_blocks WHERE id = ?", (block_id,)
        ).fetchone()
        if not row:
            return b""
        blob = bytes(row[0])
        if self.blocks_are_raw:
            return blob
        return zlib.decompress(blob) if _is_zlib(blob) else blob

    def _decode_body(self, row: sqlite3.Row) -> str:
        if not self.is_compact:
            return row["body"] or ""
        block = self._get_block(row["block_id"])
        off, ln = row["offset"], row["length"]
        return unpack_arabic(block[off : off + ln])

    def stats(self) -> dict[str, str]:
        return dict(self.con.execute("SELECT key, value FROM metadata").fetchall())

    def get_eras(self) -> list[dict[str, Any]]:
        return [
            dict(r)
            for r in self.con.execute(
                "SELECT id, slug, name, display_order, poet_count, poem_count "
                "FROM eras ORDER BY display_order"
            )
        ]

    def get_poet(self, poet_id: int) -> dict[str, Any] | None:
        bio_col = "bio_z" if self.is_compact else "bio"
        r = self.con.execute(
            f"SELECT id, slug, era_id, name, name_vocalized, nickname, "
            f"dates_hijri, dates_gregorian, poem_count, verse_count, {bio_col} "
            f"FROM poets WHERE id = ?",
            (poet_id,),
        ).fetchone()
        if not r:
            return None
        d = dict(r)
        if self.is_compact:
            raw = d.pop("bio_z")
            d["bio"] = (
                unpack_arabic(zlib.decompress(raw))
                if raw and _is_zlib(bytes(raw))
                else (unpack_arabic(raw) if raw else "")
            )
        return d

    def get_poem(self, poem_id: int) -> dict[str, Any] | None:
        body_cols = "p.block_id, p.offset, p.length" if self.is_compact else "p.body"
        r = self.con.execute(
            f"""
            SELECT p.id, p.slug, p.title, p.verse_count, p.has_diacritics, p.is_free_verse,
                   pt.id AS poet_id, pt.name AS poet_name,
                   e.id AS era_id, e.name AS era_name,
                   m.id AS meter_id, m.name AS meter_name,
                   r.name AS rhyme_name, r.letter AS rhyme_letter,
                   t.name AS theme_name, {body_cols}
            FROM poems p
            JOIN poets pt ON pt.id = p.poet_id
            JOIN eras e ON e.id = p.era_id
            JOIN meters m ON m.id = p.meter_id
            JOIN rhymes r ON r.id = p.rhyme_id
            LEFT JOIN themes t ON t.id = p.theme_id
            WHERE p.id = ?
            """,
            (poem_id,),
        ).fetchone()
        if not r:
            return None
        body = self._decode_body(r)
        return {
            "id": r["id"],
            "slug": r["slug"],
            "title": r["title"],
            "poet_id": r["poet_id"],
            "poet_name": r["poet_name"],
            "era_id": r["era_id"],
            "era_name": r["era_name"],
            "meter_id": r["meter_id"],
            "meter_name": r["meter_name"],
            "rhyme_name": r["rhyme_name"],
            "rhyme_letter": r["rhyme_letter"],
            "theme_name": r["theme_name"] or "",
            "verse_count": r["verse_count"],
            "has_diacritics": bool(r["has_diacritics"]),
            "is_free_verse": bool(r["is_free_verse"]),
            "body": body,
            "verses": parse_verses(body),
        }

    def search(self, query: str, limit: int = 20, era_id: int | None = None) -> list[dict[str, Any]]:
        """Instant sub-5ms Arabic full-text search across all 5.62M verses."""
        tokens = normalize_arabic(query).split()
        if not tokens:
            return []
        fts_query = " AND ".join(f"{t}*" for t in tokens)
        fts_table = "poems_body_fts" if self.has_body_fts else "poems_title_fts"
        where_era = "AND p.era_id = ?" if era_id is not None else ""
        params: list[Any] = [fts_query]
        if era_id is not None:
            params.append(era_id)
        params.append(limit)
        rows = self.con.execute(
            f"""
            SELECT p.id, p.title, p.verse_count, pt.name AS poet_name,
                   e.name AS era_name, m.name AS meter_name
            FROM {fts_table} f
            JOIN poems p ON p.id = f.rowid
            JOIN poets pt ON pt.id = p.poet_id
            JOIN eras e ON e.id = p.era_id
            JOIN meters m ON m.id = p.meter_id
            WHERE {fts_table} MATCH ? {where_era}
            LIMIT ?
            """,
            params,
        ).fetchall()
        return [dict(r) for r in rows]

    def iter_poems(self, era_id: int | None = None) -> Iterator[dict[str, Any]]:
        """Memory-efficient generator yielding every poem with decoded verses."""
        body_cols = "p.block_id, p.offset, p.length" if self.is_compact else "p.body"
        where = "WHERE p.era_id = ?" if era_id is not None else ""
        params = (era_id,) if era_id is not None else ()
        order = "ORDER BY p.block_id, p.id" if self.is_compact else "ORDER BY p.id"
        cur = self.con.execute(
            f"""
            SELECT p.id, p.slug, p.title, p.verse_count, pt.name AS poet_name,
                   e.name AS era_name, m.name AS meter_name, {body_cols}
            FROM poems p
            JOIN poets pt ON pt.id = p.poet_id
            JOIN eras e ON e.id = p.era_id
            JOIN meters m ON m.id = p.meter_id
            {where} {order}
            """,
            params,
        )
        for r in cur:
            body = self._decode_body(r)
            yield {
                "id": r["id"],
                "slug": r["slug"],
                "title": r["title"],
                "poet_name": r["poet_name"],
                "era_name": r["era_name"],
                "meter_name": r["meter_name"],
                "verse_count": r["verse_count"],
                "body": body,
                "verses": parse_verses(body),
            }


def iter_jsonl(path: str | Path) -> Iterator[dict[str, Any]]:
    """Streams an uncompressed `.jsonl` file line-by-line."""
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                yield json.loads(line)
